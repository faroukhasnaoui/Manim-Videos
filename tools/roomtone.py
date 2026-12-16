"""Room tone: a quiet, constant background under the whole video.

Cleaned voice lines still carry a little room noise, while the gaps between lines are
digital silence, so the noise seems to switch on and off with your voice. A steady bed of
room tone at the same level hides that switching.

Settings (environment variables, set them on the make line):
    ROOMTONE=auto    use common/roomtone.mp3 if it exists, else nothing   (default)
    ROOMTONE=0       off
    ROOMTONE=brown   generated brown noise instead of a recording
    ROOMTONE=path    any audio file
    ROOMTONE_DB=auto match the quiet parts of your cleaned voice lines   (default)
    ROOMTONE_DB=-48  fixed loudness in dBFS (RMS); lower = quieter, e.g. -55
"""
import os
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_FILE = ROOT / "common" / "roomtone.mp3"
RATE = 48000
FALLBACK_DB = -50.0          # used when the voice lines give no usable measure
CLAMP = (-70.0, -38.0)       # never inaudible-pointless, never loud


def setting():
    """('file', Path) | ('brown', None) | None"""
    v = os.environ.get("ROOMTONE", "auto").strip()
    if v.lower() in ("0", "off", "no", "false", "none"):
        return None
    if v.lower() == "brown":
        return ("brown", None)
    path = DEFAULT_FILE if v.lower() in ("", "auto", "1", "on", "yes") else Path(v).expanduser()
    if not path.is_absolute():
        path = ROOT / path
    if path.exists():
        return ("file", path)
    if v.lower() not in ("", "auto"):
        print(f"Room tone: {path} not found, using none")
    return None


def _decode(path=None, seconds=None, inputs=None, af=None):
    """Mono float32 samples at RATE (from a file, or from raw ffmpeg input args)."""
    import numpy as np
    cmd = ["ffmpeg", "-v", "error", *(inputs or ["-i", str(path)])]
    if seconds:
        cmd += ["-t", str(seconds)]
    if af:
        cmd += ["-af", af]
    cmd += ["-ac", "1", "-ar", str(RATE), "-f", "f32le", "-"]
    raw = subprocess.run(cmd, capture_output=True).stdout
    return np.frombuffer(raw, dtype=np.float32)


def _rms_db(x):
    import numpy as np
    return 20 * np.log10(max(float(np.sqrt(np.mean(np.square(x, dtype=np.float64)))), 1e-9))


def voice_floor_db(voice_dir):
    """Loudness of the quiet moments inside the cleaned voice lines: the 10th percentile
    of 50 ms windows, ignoring true digital silence."""
    import numpy as np
    win = RATE // 20
    levels = []
    for wav in sorted(Path(voice_dir).glob("*.wav")):
        x = _decode(wav)
        n = len(x) // win
        if n < 4:
            continue
        frames = x[: n * win].reshape(n, win).astype(np.float64)
        rms = np.sqrt(np.mean(frames ** 2, axis=1))
        levels.extend(20 * np.log10(rms[rms > 1e-6]))
    if len(levels) < 20:
        return None
    return float(np.percentile(levels, 10))


def target_db(voice_dir):
    v = os.environ.get("ROOMTONE_DB", "auto").strip().lower()
    if v not in ("", "auto"):
        return float(v)
    floor = voice_floor_db(voice_dir)
    db = FALLBACK_DB if floor is None else floor
    return min(max(db, CLAMP[0]), CLAMP[1])


def key(voice_dir):
    """Describes the current setting, to know when the mix must be redone."""
    s = setting()
    if s is None:
        return "off"
    src = "brown" if s[0] == "brown" else f"{s[1]}:{s[1].stat().st_mtime_ns}"
    return f"{src}|{os.environ.get('ROOMTONE_DB', 'auto')}"


def apply(raw_video, out_video, voice_dir):
    """Copy raw_video to out_video, adding room tone under the audio if enabled.
    Returns a one-line description."""
    s = setting()
    if s is None:
        _run(["ffmpeg", "-v", "error", "-y", "-i", str(raw_video), "-c", "copy",
              "-movflags", "+faststart", str(out_video)])
        hint = "" if DEFAULT_FILE.exists() else " (add common/roomtone.mp3 to enable)"
        return "Room tone: off" + hint
    db = target_db(voice_dir)
    if s[0] == "brown":
        src = ["-f", "lavfi", "-i", f"anoisesrc=color=brown:sample_rate={RATE}:amplitude=0.5:seed=7"]
        name = "brown noise"
    else:
        src = ["-stream_loop", "-1", "-i", str(s[1])]
        name = s[1].name
    # measure the level after the same rumble filter used in the mix
    sample = _decode(inputs=src[2:] if s[0] == "file" else src, seconds=20, af="highpass=f=60")
    if len(sample) < RATE // 2:
        raise SystemExit(f"Room tone file is too short or unreadable: {s[1]}")
    measured = _rms_db(sample)
    gain = db - measured
    # mono room tone, rumble removed, set to the target level, faded in/out softly, mixed
    # under the voice without changing the voice level (normalize=0)
    graph = (f"[1:a]aformat=sample_rates={RATE}:channel_layouts=mono,highpass=f=60,"
             f"volume={gain:.2f}dB,afade=t=in:d=0.5[rt];"
             f"[0:a]aresample={RATE}[v];"
             f"[v][rt]amix=inputs=2:duration=first:normalize=0:dropout_transition=0[a]")
    _run(["ffmpeg", "-v", "error", "-y", "-i", str(raw_video), *src,
          "-filter_complex", graph, "-map", "0:v", "-map", "[a]", "-c:v", "copy",
          "-c:a", "aac", "-b:a", "192k", "-ar", str(RATE), "-shortest",
          "-movflags", "+faststart", str(out_video)])
    return f"Room tone: {name} at {db:.1f} dB"


def _run(cmd):
    r = subprocess.run(cmd)
    if r.returncode != 0:
        raise SystemExit("ffmpeg failed while adding room tone")
