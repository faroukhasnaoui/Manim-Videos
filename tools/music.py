"""Original background music, made from scratch with numpy: no samples, no loops, no other composer.

Farouk chose this style (marimba, D major) on 28 December 2026. A video asks for it in its [[videos]] block:
    music = "lesson"   quiet under the welcome sentence, then again after the last word (end screen).
                       Its shorts get a very quiet bed.
    music = "intro"    under the whole video (the introduction of a series). Its shorts stay without music.
No `music` line = no music, and the video is built exactly as before.
"""
import re
import subprocess
import tempfile
from pathlib import Path

RATE = 48000
VERSION = 1                       # raise it when the sound changes, so videos are mixed again
MODES = ("lesson", "intro")
# loudness in LUFS; the voice is at about -16
WELCOME, UNDER_VOICE, UNDER_SHORT, END = -33.0, -35.0, -36.0, -25.0
CHORDS = [(38, [57, 62, 64, 66]), (35, [57, 62, 66, 69]), (43, [57, 59, 62, 66]), (45, [57, 62, 64, 67])]
LEAD = [78, 76, 74, 73, 74, 71, 69, 71]
BAR = 2.6                         # seconds


def mode(video):
    m = (video or {}).get("music", "")
    if m and m not in MODES:
        raise SystemExit(f'music = "{m}" in episode.toml: use "lesson" or "intro"')
    return m


def key(video):
    """Added to the mix stamp of a video. Empty without music, so older videos stay up to date."""
    return f"|music:{mode(video)}:{VERSION}" if mode(video) else ""


# ============================================================================ sound
def _hz(note):
    return 440 * 2 ** ((note - 69) / 12)


def _time(dur):
    import numpy as np
    return np.arange(int(RATE * dur)) / RATE


def _marimba(note, dur, vel):
    import numpy as np
    t, f = _time(dur), _hz(note)
    y = np.sin(2 * np.pi * f * t) * np.exp(-4.2 * t) + 0.22 * np.sin(2 * np.pi * 3.93 * f * t) * np.exp(-13 * t)
    return 1.1 * vel * y * np.minimum(t / 0.004, 1) * np.minimum((dur - t) / 0.1, 1)


def _bass(note, dur, vel):
    """A soft piano-like note."""
    import numpy as np
    t, f = _time(dur), _hz(note)
    y = np.zeros(len(t))
    for n in range(1, 9):
        fn = f * n * np.sqrt(1 + 4e-4 * n * n)
        y += np.exp(-n * 0.75 - t * (0.55 + 0.42 * n) * (f / 260) ** 0.45) * np.sin(2 * np.pi * fn * t)
    return vel * y * np.minimum(t / 0.012, 1) * np.minimum((dur - t) / 0.25, 1)


def _bell(note, dur, vel):
    import numpy as np
    t, f = _time(dur), _hz(note)
    y = np.sin(2 * np.pi * f * t + 0.9 * np.exp(-5 * t) * np.sin(2 * np.pi * f * 3.5 * t)) * np.exp(-1.5 * t)
    y += 0.25 * np.sin(4 * np.pi * f * t) * np.exp(-2.6 * t)
    return 0.8 * vel * y * np.minimum(t / 0.006, 1) * np.minimum((dur - t) / 0.25, 1)


class _Piece:
    def __init__(self, dur):
        import numpy as np
        self.dur, self.rng = dur, np.random.default_rng(7)
        self.x = np.zeros((int(RATE * (dur + 6)), 2))

    def add(self, y, t, pan=0.0):
        import numpy as np
        i = int(t * RATE)
        y = y[:max(len(self.x) - i, 0)]
        self.x[i:i + len(y), 0] += y * np.sqrt((1 - pan) / 2)
        self.x[i:i + len(y), 1] += y * np.sqrt((1 + pan) / 2)

    def bar(self, chord, t0, bar=BAR):
        bass, notes = chord
        self.add(_bass(bass + 12, bar * 1.3, 0.35), t0)
        for i, s in enumerate((0, 2, 1, 3, 2, 0, 3, 1)):
            vel = (0.42 if i % 4 == 0 else 0.27) * self.rng.uniform(0.85, 1)
            self.add(_marimba(notes[s] + 12 * (i in (3, 6)), 1.4, vel),
                     t0 + bar * i / 8 + self.rng.uniform(0, 0.012), -0.4 + 0.27 * s)

    def finish(self, fade_in, fade_out, wet=0.35):
        import numpy as np
        from scipy.signal import butter, fftconvolve, sosfilt
        flt = lambda x, n, f, kind: sosfilt(butter(n, f, kind, fs=RATE, output="sos"), x, axis=0)
        t = _time(2.6)
        room = self.rng.standard_normal((len(t), 2)) * (np.exp(-t * 2.6) * np.minimum(t / 0.02, 1))[:, None]
        room = flt(room, 2, [180, 3800], "band")
        room /= np.sqrt((room ** 2).sum(0))
        x = self.x + wet * np.stack([fftconvolve(self.x[:, c], room[:, c])[:len(self.x)] for c in (0, 1)], 1)
        x = flt(flt(x, 2, 5200, "low"), 2, 70, "high")[:int(RATE * self.dur)]
        n = np.arange(len(x)) / RATE
        x *= (np.clip(n / fade_in, 0, 1) * np.clip((self.dur - n) / fade_out, 0, 1) ** 1.3)[:, None]
        return 0.7 * x / np.abs(x).max()


def bed(dur, fade_out=2.5):
    p = _Piece(dur)
    for k in range(int(dur / BAR) + 1):
        p.bar(CHORDS[k % 4], k * BAR)
    return p.finish(0.8, fade_out)


def welcome(dur):
    p = _Piece(dur)
    p.bar(CHORDS[0], 0, 3.0)
    p.bar(CHORDS[2], 3.0, 3.0)
    return p.finish(0.15, 3.0)


def ending(dur):
    """G, A, then D: it sounds finished. A long end screen gets more bars before them."""
    p, b = _Piece(dur), min(1.6, dur * 0.235)
    more = max(round((dur - 6.8) / b), 0)
    chords = [CHORDS[(k - more) % 4] for k in range(more)] + [CHORDS[2], CHORDS[3]]
    for k, chord in enumerate(chords):
        p.bar(chord, k * b, b)
    last = len(chords) * b
    for i, note in enumerate((38, 50, 57, 62, 66, 69, 74)):
        p.add(_marimba(note, 3.6, 0.42), last + 0.07 * i, -0.3 + 0.1 * i)
    p.add(_bell(78, 3.4, 0.16), last + 0.5, 0.3)
    return p.finish(0.05, min(1.8, dur / 3))


# ============================================================================ mixing
def _save(x, path, lufs):
    """Write a wav at the wanted loudness."""
    from scipy.io import wavfile
    wavfile.write(path, RATE, x.astype("float32"))
    log = subprocess.run(["ffmpeg", "-hide_banner", "-nostdin", "-i", str(path), "-af", "ebur128", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    x = x * 10 ** ((lufs - float(re.findall(r"I:\s+(-?[\d.]+) LUFS", log)[-1])) / 20)
    wavfile.write(path, RATE, x.astype("float32"))
    return path


def _voice(video):
    """(end of the welcome sentence, end of the last word, length of the video), in seconds."""
    import numpy as np
    raw = subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-i", str(video), "-vn", "-ac", "1", "-ar", "16000",
                          "-f", "f32le", "-"], capture_output=True).stdout
    x = np.frombuffer(raw, dtype=np.float32)
    step = 0.05
    n = int(16000 * step)
    loud = np.sqrt(np.mean(x[:len(x) // n * n].reshape(-1, n) ** 2, axis=1)) > 10 ** (-45 / 20)
    if not loud.any():
        raise SystemExit("music: this video has no voice yet")
    on = np.flatnonzero(loud)
    # the welcome ends at the first real pause (0.6 s) after 3 s
    gaps = [on[i] * step for i in range(len(on) - 1) if on[i] * step > 3 and (on[i + 1] - on[i]) * step > 0.6]
    total = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                  str(video)], capture_output=True, text=True).stdout)
    return (gaps[0] if gaps else 7.0), (on[-1] + 1) * step, total


def apply(video, how):
    """Add the music to a finished video (its picture is copied, not encoded again)."""
    first, last, total = _voice(video)
    with tempfile.TemporaryDirectory(dir=video.parent) as tmp:
        tmp, parts = Path(tmp), []
        if how == "intro":
            parts.append((_save(bed(last + 0.6, 1.4), tmp / "bed.wav", UNDER_VOICE), 0))
        else:
            parts.append((_save(welcome(min(max(first + 0.7, 5), 10)), tmp / "welcome.wav", WELCOME), 0))
        tail = min(total - last - 0.2, 20)
        if tail >= 3:
            parts.append((_save(ending(tail), tmp / "end.wav", END), last + 0.1))
        out = tmp / "mixed.mp4"
        graph = "".join(f"[{k}:a]adelay={int(at * 1000)}:all=1[m{k}];" for k, (_, at) in enumerate(parts, 1))
        graph += (f"[0:a]aresample={RATE},aformat=channel_layouts=stereo,apad,atrim=0:{total:.3f}[v];[v]"
                  + "".join(f"[m{k}]" for k in range(1, len(parts) + 1))
                  + f"amix=inputs={len(parts) + 1}:duration=first:normalize=0[a]")
        r = subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-y", "-i", str(video),
                            *[a for p, _ in parts for a in ("-i", str(p))], "-filter_complex", graph,
                            "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                            "-movflags", "+faststart", str(out)])
        if r.returncode != 0:
            raise SystemExit("ffmpeg failed while adding the music")
        out.replace(video)
    return f"Music: {how}, end music from {last + 0.1:.1f} s" if tail >= 3 else f"Music: {how}"


def short_bed(dur, path):
    return _save(bed(dur), path, UNDER_SHORT)
