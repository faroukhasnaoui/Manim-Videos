"""
Your own recorded voice for manim-voiceover.

Every `self.voiceover(file="s3_07", text="...")` call plays the cleaned recording
    <episode>/voice/s3_07.wav
and the animations inside the `with` block stretch to fit its exact length.

The folder comes from the VOICE_DIR environment variable (set by `make`), or
"voice" next to where manim runs. You normally never pass it yourself:
    self.set_speech_service(RecordedVoice())

If a recording doesn't exist yet, a stand-in is used so you can still preview:
    VOICE_FALLBACK=silent  (default with make) silence timed at ~2.5 words/second
    VOICE_FALLBACK=gtts    Google TTS, needs internet
    VOICE_FALLBACK=error   stop with an error (used for the final video)
"""
import os
import shutil
import subprocess
from pathlib import Path

from manim import logger
from manim_voiceover.services.base import SpeechService

AUDIO_EXTENSIONS = (".wav", ".mp3")   # what manim-voiceover can measure


class RecordedVoice(SpeechService):
    def __init__(self, folder=None, fallback=None, **kwargs):
        super().__init__(**kwargs)
        self.folder = Path(folder or os.environ.get("VOICE_DIR", "voice"))
        self.fallback = (fallback or os.environ.get("VOICE_FALLBACK", "silent")).lower()
        self._gtts = None

    def find_recording(self, file):
        for ext in AUDIO_EXTENSIONS:
            p = self.folder / f"{file}{ext}"
            if p.exists():
                return p
        return None

    def generate_from_text(self, text, cache_dir=None, path=None, file=None, **kwargs):
        cache_dir = Path(cache_dir or self.cache_dir)
        if file is None:
            raise ValueError(f'voiceover is missing file="...": "{text[:60]}"')

        recording = self.find_recording(file)
        if recording is not None:
            # copy into manim-voiceover's cache; the name includes size + modification
            # time, so a re-recorded take is picked up automatically
            st = recording.stat()
            stamp = f"{int(st.st_mtime)}_{st.st_size}"
            name = f"rec_{file}_{stamp}{recording.suffix}"
            if not (cache_dir / name).exists():
                shutil.copy2(recording, cache_dir / name)
            return {"input_text": text,
                    "input_data": {"input_text": text, "service": "recording",
                                   "file": file, "stamp": stamp},
                    "original_audio": name}

        # ---- no recording yet: stand-in voice -------------------------
        if self.fallback == "error":
            raise FileNotFoundError(
                f"Missing recording {self.folder / file}.wav  ->  \"{text}\"\n"
                f"Record it, then run: make voice")
        logger.warning(f"[voice] {file} not recorded yet, using {self.fallback}: {text[:50]}")
        if self.fallback == "silent":
            seconds = max(0.8, len(text.split()) / 2.5)
            name = f"silent_{file}_{seconds:.2f}.mp3"
            if not (cache_dir / name).exists():
                subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi",
                                "-i", "anullsrc=r=24000:cl=mono", "-t", f"{seconds:.2f}",
                                str(cache_dir / name)], check=True)
            return {"input_text": text,
                    "input_data": {"input_text": text, "service": "silent", "file": file},
                    "original_audio": name}

        if self._gtts is None:
            from manim_voiceover.services.gtts import GTTSService
            self._gtts = GTTSService(lang="en", tld="com", cache_dir=cache_dir)
        return self._gtts.generate_from_text(text, cache_dir=cache_dir)
