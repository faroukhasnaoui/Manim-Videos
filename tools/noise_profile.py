"""Noise reduction from a noise profile - the same idea as Audacity's "Noise Reduction".

1. Learn the noise: take a recording of your silent room (common/roomtone.mp3) and measure,
   for every frequency, how loud the noise is and how much it wobbles.
2. Reduce it: in each recording, any frequency that is not clearly louder than that noise
   level is turned down by REDUCE dB (default 12). Your voice is much louder than the room at
   the frequencies it uses, so it passes untouched; the hiss/hum underneath is lowered.

Smoothing over neighbouring frequencies and over time (like Audacity's "frequency smoothing"
and attack/release) avoids the watery "musical noise" artefacts.

Use from the command line to try it on one file:
    python3 tools/noise_profile.py common/roomtone.mp3 record/take.mp3 out.wav --reduce 12
"""
import argparse
import subprocess
import sys
from pathlib import Path

RATE = 48000
N_FFT = 2048        # ~43 ms window: fine frequency detail for steady noise
HOP = 512           # 75 % overlap


def decode(path, rate=RATE):
    """Any audio file -> mono float32 numpy array at `rate`."""
    import numpy as np
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ac", "1", "-ar", str(rate),
                          "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).astype(np.float64)


def write_wav(path, x, rate=RATE):
    import numpy as np
    import wave
    pcm = (np.clip(x, -1.0, 1.0) * 32767).astype("<i2")
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(rate)
        w.writeframes(pcm.tobytes())


def _stft(x):
    from scipy.signal import stft
    return stft(x, fs=RATE, nperseg=N_FFT, noverlap=N_FFT - HOP, window="hann",
                boundary="even", padded=True)[2]


def learn(noise):
    """Noise profile: per-frequency mean and spread of the level in dB."""
    import numpy as np
    if len(noise) < RATE // 2:
        raise ValueError("the room tone is shorter than 0.5 s; record about 10 s of silence")
    # skip the first/last 0.2 s (clicks from starting/stopping the recorder)
    cut = int(0.2 * RATE)
    if len(noise) > 4 * cut:
        noise = noise[cut:-cut]
    db = 20 * np.log10(np.abs(_stft(noise)) + 1e-10)
    return db.mean(axis=1), db.std(axis=1)


def reduce(x, profile, reduce_db=12.0, sensitivity=1.5, freq_smooth=1, time_smooth=3):
    """Lower everything that looks like the profiled noise by reduce_db.

    sensitivity: how many standard deviations above the noise mean a bin must be to count as
                 signal (higher = removes more, may eat quiet voice parts).
    """
    import numpy as np
    from scipy.ndimage import maximum_filter, minimum_filter1d, uniform_filter
    from scipy.signal import istft

    mean_db, std_db = profile
    Z = _stft(x)
    db = 20 * np.log10(np.abs(Z) + 1e-10)
    thresh = (mean_db + sensitivity * std_db + 1.0)[:, None]

    # decide on the quietest of 5 neighbouring frames (~50 ms): a random noise spike lasts one frame,
    # real sound lasts longer (Audacity does the same), so spikes are not mistaken for voice
    db_min = minimum_filter1d(db, size=5, axis=1)
    # soft decision 0..1: 0 = noise, 1 = signal, 6 dB transition (no hard on/off clicks)
    signal = np.clip((db_min - thresh) / 6.0 + 0.5, 0.0, 1.0)
    # widen every "keep" region: +-freq_smooth bins (a voice harmonic is a narrow peak, its
    # edges must not be cut) and +-time_smooth frames (attack/release: word starts and ends)
    signal = maximum_filter(signal, size=(2 * freq_smooth + 1, 2 * time_smooth + 1))
    # then soften the edges of the mask a little (no harsh steps between bins/frames)
    signal = uniform_filter(signal, size=(3, 3))

    floor = 10 ** (-abs(reduce_db) / 20)
    gain = floor + (1.0 - floor) * signal
    _, y = istft(Z * gain, fs=RATE, nperseg=N_FFT, noverlap=N_FFT - HOP, window="hann",
                 boundary=True)
    y = y[:len(x)]
    if len(y) < len(x):
        y = np.pad(y, (0, len(x) - len(y)))
    return y


def process_file(noise_path, src, dst, reduce_db=12.0, sensitivity=1.5, profile=None):
    profile = profile or learn(decode(noise_path))
    write_wav(dst, reduce(decode(src), profile, reduce_db, sensitivity))
    return profile


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("noise", help="room tone recording (your silent room)")
    ap.add_argument("inputs", nargs="+", help="recording(s) to clean")
    ap.add_argument("out", help="output .wav (one input) or folder (several)")
    ap.add_argument("--reduce", type=float, default=12.0, help="dB of reduction (default 12)")
    ap.add_argument("--sensitivity", type=float, default=1.5,
                    help="higher removes more noise (default 1.5)")
    args = ap.parse_args()
    profile = learn(decode(args.noise))
    out = Path(args.out)
    if len(args.inputs) > 1:
        out.mkdir(parents=True, exist_ok=True)
    for src in args.inputs:
        dst = out / (Path(src).stem + ".wav") if len(args.inputs) > 1 else out
        process_file(None, src, dst, args.reduce, args.sensitivity, profile)
        print(f"{src} -> {dst}")


if __name__ == "__main__":
    sys.exit(main())
