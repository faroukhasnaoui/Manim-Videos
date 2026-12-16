#!/usr/bin/env python3
"""Render the channel artwork in common/branding_scenes.py into branding/ (run: make branding)."""
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "branding"
JOBS = [  # (scene, width, height, transparent, file name, extra environment)
    ("YouTubeBanner", 2048, 1152, False, "youtube_banner_2048x1152.png", {}),
    ("SocialBanner", 1584, 396, False, "linkedin_banner_1584x396.png", {"BANNER": "linkedin"}),
    ("SocialBanner", 1500, 500, False, "x_header_1500x500.png", {"BANNER": "x"}),
    ("SocialBanner", 1640, 624, False, "facebook_cover_1640x624.png", {"BANNER": "facebook"}),
    ("Logo", 800, 800, False, "logo_800x800.png", {}),
    ("Logo", 512, 512, False, "favicon_512x512.png", {}),
    ("Watermark", 600, 600, True, "youtube_watermark_600x600.png", {}),
]

OUT.mkdir(exist_ok=True)
env = dict(os.environ, PYTHONPATH=os.pathsep.join(filter(None, [str(ROOT / "common"),
                                                                 os.environ.get("PYTHONPATH")])))
for scene, w, h, transparent, name, extra in JOBS:
    with tempfile.TemporaryDirectory() as tmp:
        cmd = ["manim", "render", "-s", "-r", f"{w},{h}", "--media_dir", tmp, "--disable_caching",
               "-v", "WARNING", str(ROOT / "common" / "branding_scenes.py"), scene]
        if transparent:
            cmd.insert(3, "-t")
        r = subprocess.run(cmd, env={**env, **extra}, capture_output=True, text=True)
        pngs = list(Path(tmp).rglob("*.png"))
        if r.returncode or not pngs:
            sys.exit(f"{scene} failed:\n{r.stderr[-2000:]}")
        shutil.copy(pngs[0], OUT / name)
        print(f"  branding/{name}")
