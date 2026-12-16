#!/usr/bin/env python3
"""
clean_voice.py - batch clean-up for voice recordings (open-source "Enhance Speech").

For every input file (default: all .mp3 in a folder) it:
  1. converts to 48 kHz mono
  2. removes noise with an AI denoiser (DeepFilterNet or RNNoise; ffmpeg FFT as fallback)
  3. enhances the voice: low-cut, de-mud, presence boost, de-esser, gentle compression
  4. (optional) trims silence at the start and end
  5. speeds the voice up (default 1.2x, pitch unchanged; --speed 1 to keep it as is)
  6. normalises loudness (EBU R128, two-pass) so every file is equally loud
  7. turns breathing sounds down (default 20 dB; --keep-breaths to skip)
  8. writes a 16-bit 48 kHz mono WAV with the name you choose

Requirements: Python 3.8+ and ffmpeg on PATH. Nothing else.
Optional (best quality): DeepFilterNet's `deep-filter` program on PATH
  https://github.com/Rikorose/DeepFilterNet/releases  (Linux/macOS/Windows builds)

Examples
  # all mp3 files in raw/, names taken in alphabetical (= recording time) order
  python clean_voice.py raw/ -o voice/ep01/_clean --names scene0 scene1 scene2 scene3 scene4 scene5

  # same, numbered automatically: scene0.wav, scene1.wav, ...
  python clean_voice.py raw/ -o voice/ep01/_clean --prefix scene --start 0

  # keep the original names, trim silence, show what would happen first
  python clean_voice.py raw/ -o clean/ --trim --dry-run

  # normal speed (no speed-up), or a bit faster than the default
  python clean_voice.py raw/ -o clean/ --speed 1
  python clean_voice.py raw/ -o clean/ --speed 1.3
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.request
from pathlib import Path

CACHE = Path.home() / ".cache" / "clean_voice"
RNNOISE_URL = ("https://raw.githubusercontent.com/GregorR/rnnoise-models/master/"
               "somnolent-hogwash-2018-09-01/sh.rnnn")
SR = 48000


# ----------------------------------------------------------------- helpers
def run(cmd, capture=False):
    r = subprocess.run(cmd, stdout=subprocess.PIPE if capture else subprocess.DEVNULL,
                       stderr=subprocess.PIPE, text=True)
    if r.returncode != 0:
        sys.exit(f"\nCommand failed:\n  {' '.join(map(str, cmd))}\n{r.stderr[-1500:]}")
    return r


def ffmpeg(*args):
    return run(["ffmpeg", "-hide_banner", "-nostdin", "-y", *map(str, args)])


def duration(path):
    r = run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
             "-of", "csv=p=0", str(path)], capture=True)
    return float(r.stdout.strip() or 0)


def find_deepfilter(explicit=None):
    candidates = [explicit] if explicit else []
    candidates += [shutil.which("deep-filter"), shutil.which("deepFilter"),
                   str(CACHE / "deep-filter")]
    for c in candidates:
        if c and Path(c).exists() and os.access(c, os.X_OK):
            return c
    return None


def rnnoise_model(explicit=None):
    if explicit:
        return Path(explicit)
    model = CACHE / "sh.rnnn"
    if not model.exists():
        CACHE.mkdir(parents=True, exist_ok=True)
        print(f"Downloading RNNoise model -> {model}")
        try:
            urllib.request.urlretrieve(RNNOISE_URL, model)
        except Exception as e:  # offline, blocked, ...
            print(f"  could not download it ({e})")
            return None
    return model


def ff_path(p):
    """Path as an ffmpeg filter argument (escape ':' and '\\', e.g. Windows drives)."""
    return str(p).replace("\\", "/").replace(":", "\\:")


# ----------------------------------------------------------------- stages
def denoise(src, dst, engine, args, workdir):
    """src: 48 kHz mono 16-bit WAV. Writes denoised WAV to dst."""
    if engine == "none":
        shutil.copy(src, dst)
    elif engine == "deepfilter":
        out_dir = workdir / "df_out"
        out_dir.mkdir(exist_ok=True)
        cmd = [args.deepfilter_bin, "-o", str(out_dir), str(src)]
        run(cmd)
        produced = sorted(out_dir.glob("*.wav"), key=lambda p: p.stat().st_mtime)
        if not produced:
            sys.exit("deep-filter ran but produced no WAV file")
        shutil.move(str(produced[-1]), dst)
    elif engine == "rnnoise":
        mix = max(0.0, min(1.0, args.strength))
        ffmpeg("-i", src, "-af", f"arnndn=m={ff_path(args.rnnoise_model)}:mix={mix}",
               "-ar", SR, "-ac", 1, "-c:a", "pcm_s16le", dst)
    elif engine == "fft":
        nr = 6 + 18 * max(0.0, min(1.0, args.strength))     # 6..24 dB of reduction
        ffmpeg("-i", src, "-af", f"afftdn=nr={nr:.0f}:nf=-45:tn=1",
               "-ar", SR, "-ac", 1, "-c:a", "pcm_s16le", dst)


def tempo_filters(speed):
    """atempo keeps the pitch (no chipmunk voice). Older ffmpeg builds accept only
    0.5..2.0 per filter, so larger changes are split into several steps."""
    out = []
    while speed > 2.0:
        out.append("atempo=2.0")
        speed /= 2.0
    while speed < 0.5:
        out.append("atempo=0.5")
        speed /= 0.5
    if abs(speed - 1.0) > 1e-6:
        out.append(f"atempo={speed:.4f}")
    return out


def enhance_chain(args):
    f = tempo_filters(args.speed)                      # speed-up first (pitch unchanged)
    f += ["highpass=f=80"]                             # rumble, handling noise
    if not args.no_eq:
        f += ["equalizer=f=250:t=q:w=1.0:g=-2.5",      # less boxy/muddy (small rooms, phones)
              "equalizer=f=3500:t=q:w=1.2:g=2",        # presence / clarity
              "deesser=i=0.4:m=0.5:f=0.5",             # soften harsh "s" sounds
              "acompressor=threshold=-24dB:ratio=2.5:attack=8:release=120"]
    return f


def normalise(src, dst, chain, args):
    """Two-pass EBU R128 loudness normalisation (the accurate way)."""
    target = f"I={args.lufs}:TP={args.true_peak}:LRA=11"
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostdin", "-i", str(src), "-af",
                        ",".join(chain + [f"loudnorm={target}:print_format=json"]),
                        "-f", "null", "-"], stderr=subprocess.PIPE, text=True)
    m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", r.stderr, re.S)
    if r.returncode != 0 or not m:
        sys.exit(f"Loudness analysis failed for {src}\n{r.stderr[-1500:]}")
    s = json.loads(m.group(0))
    second = (f"loudnorm={target}:measured_I={s['input_i']}:measured_TP={s['input_tp']}:"
              f"measured_LRA={s['input_lra']}:measured_thresh={s['input_thresh']}:"
              f"offset={s['target_offset']}:linear=true")
    ffmpeg("-i", src, "-af", ",".join(chain + [second]),
           "-ar", SR, "-ac", 1, "-c:a", "pcm_s16le", dst)
    return float(s["input_i"])


def trim_silence(path, args):
    """Trim silence at both ends. Runs AFTER normalisation, so speech is always at
    the same level and one threshold works for quiet and loud recordings alike."""
    sil = (f"silenceremove=start_periods=1:start_threshold={args.trim_db}dB:"
           f"start_silence={args.trim_pad}:detection=rms:window=0.05")
    tmp = path.with_suffix(".trim.wav")
    ffmpeg("-i", path, "-af", ",".join([sil, "areverse", sil, "areverse"]),
           "-ar", SR, "-ac", 1, "-c:a", "pcm_s16le", tmp)
    tmp.replace(path)


# ----------------------------------------------------------------- breaths
def reduce_breaths(path, args):
    """Find breaths and turn them down (default 20 dB) with smooth fades.

    A breath is: unvoiced (no pitch), noise-like, quieter than speech, mid-range
    spectrum and 0.15-1 s long. That separates it from "s/sh/f" sounds, which are
    short, higher-pitched and sit inside words. Returns the number of breaths found."""
    import numpy as np
    import wave
    with wave.open(str(path)) as w:
        x = np.frombuffer(w.readframes(w.getnframes()), dtype="<i2").astype(np.float64) / 32768

    # analysis at 16 kHz: 30 ms windows every 10 ms
    a = x[::3]
    sr, win, hop, nfft = SR // 3, 480, 160, 1024
    n = max(0, (len(a) - win) // hop + 1)
    if n < 10:
        return 0
    freqs = np.fft.rfftfreq(nfft, 1 / sr)
    band = (freqs > 300) & (freqs < 7000)
    window = np.hanning(win)
    level, centroid, flat, voiced = (np.empty(n) for _ in range(4))
    for c0 in range(0, n, 4000):                                   # in chunks (memory)
        idx = np.arange(c0, min(n, c0 + 4000))
        fr = a[idx[:, None] * hop + np.arange(win)]
        level[idx] = 10 * np.log10(np.mean(fr * fr, axis=1) + 1e-12)
        spec = np.fft.rfft(fr * window, nfft)
        P = np.abs(spec) ** 2 + 1e-12
        centroid[idx] = (P[:, band] * freqs[band]).sum(1) / P[:, band].sum(1)
        flat[idx] = np.exp(np.log(P[:, band]).mean(1)) / P[:, band].mean(1)
        ac = np.fft.irfft(np.abs(np.fft.rfft(fr, nfft)) ** 2, nfft)
        voiced[idx] = ac[:, 40:200].max(1) / (ac[:, 0] + 1e-12)   # pitch 80-400 Hz

    floor = np.percentile(level, 10)
    speech = np.median(level[voiced > 0.5]) if (voiced > 0.5).any() else np.percentile(level, 90)
    cand = ((voiced < 0.35) & (flat > 0.05) & (centroid > 400) & (centroid < 3800) &
            (level > floor + 4) & (level < speech - args.breath_gap))

    # group into runs (bridge 20 ms gaps), keep 0.15-1.0 s, no voiced frame inside
    gain = np.ones(n)
    found, i = 0, 0
    while i < n:
        if not cand[i]:
            i += 1
            continue
        j = i
        while j + 1 < n and (cand[j + 1] or (j + 3 < n and cand[j + 2:j + 4].any())):
            j += 1
        dur = (j - i + 1) * hop / sr
        if 0.15 <= dur <= 1.0 and not (voiced[i:j + 1] > 0.5).any():
            gain[i:j + 1] = 10 ** (-args.breath_db / 20)
            found += 1
        i = j + 1
    if not found:
        return 0

    # smooth the gain (20 ms fades) and apply at full sample rate
    k = np.hanning(5)
    g = np.convolve(np.pad(gain, 2, mode="edge"), k / k.sum(), "valid")
    t = (np.arange(n) * hop + win / 2) * 3
    g = np.interp(np.arange(len(x)), t, g, left=1, right=1)
    y = (np.clip(x * g, -1, 1) * 32767).astype("<i2")
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(y.tobytes())
    return found


def soft_edges(path, fade_in=0.010, fade_out=0.030):
    """Fade the very start and end of a clip to exact zero (10 ms in, 30 ms out, raised
    cosine). Without it, a clip that starts or stops mid-wave jumps to/from the video's
    silence and you hear a small "tick" at every cut. Too short to hear as a fade."""
    import numpy as np
    import wave
    with wave.open(str(path)) as w:
        rate, ch = w.getframerate(), w.getnchannels()
        x = np.frombuffer(w.readframes(w.getnframes()), dtype="<i2").astype(np.float64)
    n_in, n_out = int(fade_in * rate) * ch, int(fade_out * rate) * ch
    if len(x) > n_in + n_out:
        x[:n_in] *= 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, n_in))
        x[-n_out:] *= 0.5 + 0.5 * np.cos(np.linspace(0, np.pi, n_out))
    with wave.open(str(path), "wb") as w:
        w.setnchannels(ch)
        w.setsampwidth(2)
        w.setframerate(rate)
        w.writeframes(np.round(x).astype("<i2").tobytes())


def measure_lufs(path):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostdin", "-i", str(path), "-af",
                        "loudnorm=print_format=json", "-f", "null", "-"],
                       stderr=subprocess.PIPE, text=True)
    m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", r.stderr, re.S)
    return float(json.loads(m.group(0))["input_i"]) if m else float("nan")


# ----------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("inputs", nargs="*", default=["."],
                    help="folder(s) and/or files (default: current folder)")
    ap.add_argument("-o", "--out", default="clean", help="output folder (default: clean/)")
    ap.add_argument("--ext", default="mp3",
                    help="extensions to pick up from folders, comma-separated (default: mp3)")
    naming = ap.add_mutually_exclusive_group()
    naming.add_argument("--names", nargs="+",
                        help="output names, matched to the inputs in alphabetical order")
    naming.add_argument("--prefix", help="number the outputs: <prefix><n>.wav")
    ap.add_argument("--start", type=int, default=1, help="first number for --prefix (default 1)")
    ap.add_argument("--engine", default="auto",
                    choices=["auto", "deepfilter", "rnnoise", "fft", "none"],
                    help="noise remover (auto = best available)")
    ap.add_argument("--strength", type=float, default=1.0,
                    help="denoise strength 0..1 for rnnoise/fft (default 1.0)")
    ap.add_argument("--noise-profile", metavar="FILE",
                    help="recording of your silent room: learn the noise from it and reduce it "
                         "in every file first (like Audacity's Noise Reduction)")
    ap.add_argument("--reduce", type=float, default=12.0,
                    help="dB of reduction for --noise-profile (default 12)")
    ap.add_argument("--sensitivity", type=float, default=1.5,
                    help="--noise-profile: higher removes more, may eat quiet sounds (default 1.5)")
    ap.add_argument("--deepfilter-bin", help="path to the deep-filter program")
    ap.add_argument("--rnnoise-model", help="path to an .rnnn model (default: auto-download)")
    ap.add_argument("--speed", type=float, default=1.2,
                    help="playback speed, pitch unchanged (default 1.2; 1 = original speed)")
    ap.add_argument("--lufs", type=float, default=-16.0, help="loudness target (default -16)")
    ap.add_argument("--true-peak", type=float, default=-1.5, help="peak ceiling dBTP (default -1.5)")
    ap.add_argument("--no-eq", action="store_true", help="skip EQ, de-esser and compressor")
    ap.add_argument("--trim", action="store_true", help="trim silence at start and end")
    ap.add_argument("--trim-pad", type=float, default=0.25,
                    help="silence to keep at each end when trimming, seconds (default 0.25)")
    ap.add_argument("--trim-db", type=float, default=-42,
                    help="below this level counts as silence when trimming, dB (default -42)")
    ap.add_argument("--keep-breaths", action="store_true",
                    help="don't reduce breathing sounds")
    ap.add_argument("--breath-db", type=float, default=20,
                    help="how much to turn breaths down, dB (default 20; 60 = remove)")
    ap.add_argument("--breath-gap", type=float, default=10,
                    help="breaths are at least this much quieter than speech, dB (default 10)")
    ap.add_argument("--dry-run", action="store_true", help="only show the name mapping")
    args = ap.parse_args()

    for tool in ("ffmpeg", "ffprobe"):
        if not shutil.which(tool):
            sys.exit(f"{tool} not found. Install ffmpeg first (Ubuntu: sudo apt install ffmpeg).")

    # ---- collect inputs (alphabetical = recording order for phone file names)
    exts = {"." + e.strip().lower().lstrip(".") for e in args.ext.split(",")}
    files = []
    for item in args.inputs:
        p = Path(item)
        if p.is_dir():
            files += sorted(f for f in p.iterdir() if f.suffix.lower() in exts)
        elif p.is_file():
            files.append(p)
        else:
            sys.exit(f"Not found: {item}")
    if not files:
        sys.exit(f"No {', '.join(sorted(exts))} files found in {args.inputs}")

    # ---- output names
    if args.names:
        if len(args.names) != len(files):
            listing = "\n".join(f"  {i + 1:2d}. {f.name}" for i, f in enumerate(files))
            sys.exit(f"{len(files)} input files but {len(args.names)} names given:\n{listing}")
        names = args.names
    elif args.prefix is not None:
        names = [f"{args.prefix}{args.start + i}" for i in range(len(files))]
    else:
        names = [f.stem for f in files]
    names = [n[:-4] if n.lower().endswith(".wav") else n for n in names]
    if len(set(names)) != len(names):
        sys.exit("Output names must be unique.")

    # ---- engine
    engine = args.engine
    args.deepfilter_bin = find_deepfilter(args.deepfilter_bin)
    if engine in ("auto", "rnnoise") and not args.deepfilter_bin or engine == "rnnoise":
        args.rnnoise_model = rnnoise_model(args.rnnoise_model)
    if engine == "auto":
        engine = ("deepfilter" if args.deepfilter_bin else
                  "rnnoise" if args.rnnoise_model else "fft")
    if engine == "deepfilter" and not args.deepfilter_bin:
        sys.exit("deep-filter not found. Put it on PATH or pass --deepfilter-bin.")
    if engine == "rnnoise" and not args.rnnoise_model:
        sys.exit("No RNNoise model available. Pass --rnnoise-model or use --engine fft.")

    if args.speed <= 0:
        sys.exit("--speed must be greater than 0")
    out_dir = Path(args.out)
    print(f"Denoiser: {engine}   speed: {args.speed:g}x   loudness: {args.lufs} LUFS   "
          f"output: {out_dir}/\n")
    width = max(len(f.name) for f in files)
    for f, n in zip(files, names):
        print(f"  {f.name:<{width}}  ->  {n}.wav")
    if args.dry_run:
        return
    out_dir.mkdir(parents=True, exist_ok=True)
    print()

    profile = None
    if args.noise_profile:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import noise_profile
        try:
            profile = noise_profile.learn(noise_profile.decode(args.noise_profile))
        except Exception as e:
            sys.exit(f"Could not learn the noise from {args.noise_profile}: {e}")
        print(f"Noise profile: {args.noise_profile}  (reduce {args.reduce:g} dB, "
              f"sensitivity {args.sensitivity:g})\n")

    chain = enhance_chain(args)
    for i, (src, name) in enumerate(zip(files, names), 1):
        dst = out_dir / f"{name}.wav"
        print(f"[{i}/{len(files)}] {src.name} ... ", end="", flush=True)
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            decoded, clean = tmp / "decoded.wav", tmp / "denoised.wav"
            ffmpeg("-i", src, "-vn", "-ar", SR, "-ac", 1, "-c:a", "pcm_s16le", decoded)
            if profile is not None:          # step 1: remove the profiled room noise
                profiled = tmp / "profiled.wav"
                noise_profile.write_wav(profiled, noise_profile.reduce(
                    noise_profile.decode(decoded), profile, args.reduce, args.sensitivity))
                decoded = profiled
            denoise(decoded, clean, engine, args, tmp)   # step 2: the denoiser
            before = normalise(clean, dst, chain, args)
        breaths = 0 if args.keep_breaths else reduce_breaths(dst, args)
        if args.trim:
            trim_silence(dst, args)
        soft_edges(dst)                  # no click where the clip starts/stops
        after = measure_lufs(dst)
        b = f"   {breaths} breath(s) reduced" if breaths else ""
        print(f"{duration(dst):6.1f} s   {before:6.1f} -> {after:5.1f} LUFS{b}   {dst}")

    print(f"\nDone: {len(files)} file(s) in {out_dir}/")

if __name__ == "__main__":
    main()
