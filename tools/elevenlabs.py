"""
elevenlabs.py - the only file that talks to ElevenLabs. Used by `make tts` (studio.py), never by
any other command, because every request costs credits.

The key comes from ELEVENLABS_API_KEY (environment, or .env in the project root). It is sent only
to API below, and never printed or saved.
"""
import argparse
import hashlib
import http.client
import json
import os
import re
import subprocess
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = "https://api.elevenlabs.io"
KEY_NAME = "ELEVENLABS_API_KEY"
FORMATS = ("mp3_44100_192", "mp3_44100_128")       # best first; the second works on every plan
OLD_MODEL = "eleven_multilingual_v2"               # used when nothing else is chosen
# What a model doesn't support is never sent. From the ElevenLabs docs, December 2026.
NO_SPEED = ("eleven_v4",)                          # v4: only stability and similarity_boost
NO_CONTEXT = ("eleven_v3",)                        # no previous_text / next_text
WAITS = (2, 5, 10, 20)                             # seconds between tries (429, 5xx, network)
TIMEOUT = 180
LUFS, TRUE_PEAK = -16.0, -1.5                      # same loudness as clean_voice.py
END_SILENCE = 0.25


class TTSError(Exception):
    """A problem the user has to solve; the message says how."""


class FormatRefused(Exception):
    """The plan doesn't allow this output format."""


# ============================================================================ settings and key
def model_name(config, wanted=None):
    """The model: from the command line (MODEL=), else tts_model in series.toml."""
    name = str(wanted or config.get("tts_model") or config.get("model") or OLD_MODEL).strip()
    if not re.fullmatch(r"eleven_[a-z0-9_]+", name):   # it is also a folder name
        raise TTSError(f'"{name}" is not a model name (example: MODEL=eleven_v4)')
    return name


def settings(config, model=None):
    """Checked voice settings from the [voice] block of a series.toml. Only what the model uses,
    so changing a setting it ignores never marks a paid line as out of date."""
    s = {"voice_id": str(config.get("voice_id", "")).strip(),
         "model": model_name(config, model)}
    if not re.fullmatch(r"[A-Za-z0-9]+", s["voice_id"]):
        raise TTSError('no valid voice_id in the [voice] block of series.toml')
    for name, default, low, high in (("stability", 0.5, 0, 1), ("similarity", 0.75, 0, 1),
                                     ("speed", 1.0, 0.7, 1.2)):
        v = config.get(name, default)
        if isinstance(v, bool) or not isinstance(v, (int, float)) or not low <= v <= high:
            raise TTSError(f"{name} in the [voice] block of series.toml must be a number "
                           f"from {low} to {high}")
        s[name] = float(v)
    if s["model"].startswith(NO_SPEED):
        del s["speed"]
    return s


def tempo(config):
    """Local speed-up of the finished audio (ffmpeg, pitch unchanged). It works with every model
    and is never sent, so it isn't in settings(): changing it costs nothing."""
    v = config.get("tempo", 1.0)
    if isinstance(v, bool) or not isinstance(v, (int, float)) or not 0.5 <= v <= 2:
        raise TTSError("tempo in the [voice] block of series.toml must be a number from 0.5 to 2")
    return float(v)


def line_hash(text, s):
    """Changes when the audio of a line would change."""
    return hashlib.sha256(json.dumps([text, s], sort_keys=True).encode()).hexdigest()[:16]


def load_key():
    """The API key, or "" when there is none."""
    key = os.environ.get(KEY_NAME, "").strip()
    env = ROOT / ".env"
    if not key and env.is_file():
        for line in env.read_text(encoding="utf-8").splitlines():
            m = re.match(rf"\s*(?:export\s+)?{KEY_NAME}\s*=(.*)", line)
            if m:
                key = m.group(1).strip().strip("\"'").strip()
    if key and not re.fullmatch(r"[\x21-\x7e]+", key):
        raise TTSError(f"{KEY_NAME} contains a space or an unusual character; copy it again")
    return key


# ============================================================================ request
class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):   # a redirect would carry the key elsewhere
        return None


_opener = urllib.request.build_opener(_NoRedirect)


def _error_info(raw):
    """(codes, message) from an ElevenLabs error body, whatever its shape."""
    try:
        detail = json.loads(raw)
    except ValueError:
        return "", ""
    if isinstance(detail, dict):
        detail = detail.get("detail", detail)
    if isinstance(detail, dict):
        codes = " ".join(str(detail.get(k, "")) for k in ("status", "code", "type"))
        return codes.lower(), str(detail.get("message", ""))
    return "", detail if isinstance(detail, str) else json.dumps(detail)


def _raise_for(status, raw, fmt, key):
    codes, msg = _error_info(raw)
    msg = msg.replace(key, "***")[:300]
    said = f' ElevenLabs said: "{msg}"' if msg else ""
    if fmt == FORMATS[0] and status in (400, 401, 402, 403, 422) and re.search(
            r"output.?format|mp3_44100_192|192\s*kbps|bitrate", f"{codes} {msg}", re.I):
        raise FormatRefused
    if status == 402 or re.search(r"quota|insufficient|payment_required|credits", codes):
        raise TTSError(f"no ElevenLabs credits left for this line.{said}")
    if "missing_permissions" in codes:
        raise TTSError(f"the API key isn't allowed to use text to speech.{said}")
    if "voice" in codes and "not_found" in codes or status == 404:
        raise TTSError(f"voice_id not found: check the [voice] block of series.toml.{said}")
    if status == 401 or "api_key" in codes:
        raise TTSError(f"ElevenLabs refused the API key: check {KEY_NAME} in .env.{said}")
    raise TTSError(f"ElevenLabs refused the request (HTTP {status}).{said}")


def request_speech(text, s, key, fmt, previous="", following="", log=print):
    """The MP3 bytes of one line. Tries again on 429, 5xx and network problems."""
    body = {"text": text, "model_id": s["model"],
            "voice_settings": {"stability": s["stability"], "similarity_boost": s["similarity"]}}
    if "speed" in s:
        body["voice_settings"]["speed"] = s["speed"]
    if not s["model"].startswith(NO_CONTEXT):
        if previous:
            body["previous_text"] = previous
        if following:
            body["next_text"] = following
    req = urllib.request.Request(
        f"{API}/v1/text-to-speech/{s['voice_id']}?output_format={fmt}",
        data=json.dumps(body).encode(), method="POST",
        headers={"xi-api-key": key, "Content-Type": "application/json", "Accept": "audio/mpeg"})
    for wait in (*WAITS, None):
        after = None
        try:
            with _opener.open(req, timeout=TIMEOUT) as r:
                audio = r.read()
            if audio:
                return audio
            problem = "an empty answer"
        except urllib.error.HTTPError as e:
            raw = e.read()
            codes, _ = _error_info(raw)
            if (e.code != 429 and e.code < 500) or "quota" in codes:
                _raise_for(e.code, raw, fmt, key)
            problem = "too many requests (429)" if e.code == 429 else f"a server error ({e.code})"
            after = e.headers.get("Retry-After", "")
        except (OSError, http.client.HTTPException) as e:
            problem = f"a network problem ({type(getattr(e, 'reason', None) or e).__name__})"
        if wait is None:
            raise TTSError(f"ElevenLabs keeps answering with {problem}. Try again later.")
        if after and after.isdigit():
            wait = min(max(wait, int(after)), 60)
        log(f"    {problem}, trying again in {wait:g} s")
        time.sleep(wait)


# ============================================================================ files
def write_atomic(path, data):
    """Replace path only once the new content is complete."""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f".{path.name}.tmp")
    tmp.write_bytes(data)
    tmp.replace(path)


def save_mp3(path, audio):
    """Save the received MP3; an answer that isn't audio never replaces an existing file."""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f".{path.stem}.tmp.mp3")
    try:
        tmp.write_bytes(audio)
        r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                            "-of", "csv=p=0", str(tmp)], capture_output=True, text=True)
        if r.returncode != 0 or not re.match(r"\d", r.stdout) or float(r.stdout) <= 0:
            raise TTSError(f"ElevenLabs sent something that isn't audio for {path.stem}")
        tmp.replace(path)
    finally:
        tmp.unlink(missing_ok=True)


def leftover(path):
    """Where a leftover sound starts, in seconds, or None. Sometimes the voice finishes its sentence, then starts a new
    sound, and the file stops in the middle of it: silence, then a short burst that reaches the end of the file."""
    import wave
    import numpy as np
    with wave.open(str(path)) as w:
        rate = w.getframerate()
        x = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, w.getnchannels())[:, 0].astype(float)
    n = rate // 100                                                                # blocks of 10 ms
    rms = np.array([np.sqrt(np.mean(x[i:i + n] ** 2)) + 1e-3 for i in range(0, len(x) - n + 1, n)])
    db = 20 * np.log10(rms / rms.max())
    if len(db) < 40 or db[-1] < -40:                                               # it ends in silence: fine
        return None
    quiet = np.where(db[-25:] < -55)[0]
    if not len(quiet) or 24 - quiet[-1] > 15 or (db[-25:][max(0, quiet[-1] - 3):quiet[-1] + 1] > -55).any():
        return None
    return (len(db) - 24 + quiet[-1]) * n / rate


def make_wav(mp3, wav, speed=1.0):
    """MP3 -> 48 kHz mono WAV: same loudness as the cleaned recordings, short fades, 0.25 s of
    silence at the end, and the local speed-up (tempo). No denoiser, no EQ."""
    import clean_voice
    level = wav.with_name(f".{wav.stem}.level.wav")
    tmp = wav.with_name(f".{wav.stem}.tmp.wav")
    try:
        clean_voice.normalise(mp3, level, [],
                              argparse.Namespace(lufs=LUFS, true_peak=TRUE_PEAK))
        cut = leftover(level)
        fades = ((f"atrim=end={cut:.3f}," if cut else "") + (f"atempo={speed:.4f}," if speed != 1 else "") +
                 f"afade=t=in:d=0.01,areverse,afade=t=in:d=0.03,areverse,"
                 f"apad=pad_dur={END_SILENCE}")
        r = subprocess.run(["ffmpeg", "-hide_banner", "-nostdin", "-loglevel", "error", "-y",
                            "-i", str(level), "-af", fades, "-ar", "48000", "-ac", "1",
                            "-c:a", "pcm_s16le", str(tmp)], stderr=subprocess.PIPE, text=True)
        if r.returncode != 0:
            raise TTSError(f"ffmpeg could not convert {mp3.name}: {r.stderr[-500:]}")
        tmp.replace(wav)
    except SystemExit as e:                        # clean_voice stops this way
        raise TTSError(f"{mp3.name} could not be converted: {e}")
    finally:
        level.unlink(missing_ok=True)
        tmp.unlink(missing_ok=True)
