# Manim-Videos

Math videos for engineers and software developers, made with Manim and a recorded voice. Every
series has its own folder, and every episode has a folder inside it; one `Makefile` runs the whole
workflow, from phone recordings to the finished video.

```
Manim-Videos/
├── Makefile                 # all commands: run `make` to see them
├── channel.toml             # your name, handle, links, default series (used by every series)
├── requirements.txt
├── common/                  # shared by every episode
│   ├── style.py             #   channel colours + helpers (array_boxes, section_header)
│   ├── voice.py             #   RecordedVoice: plays voice/sX_YY.wav inside the scenes
│   ├── publish_scenes.py    #   thumbnails + short overlays, drawn with Manim
│   ├── branding_scenes.py   #   banners, logo, favicon, watermark
│   └── roomtone.mp3         #   recording of the silent room, used as noise profile
├── tools/
│   ├── studio.py            # the workflow (match recordings, clean, render, join)
│   ├── publish.py           # captions, shorts, thumbnails, posts
│   ├── clean_voice.py       # denoise, enhance, 1.2x speed, loudness, breath removal
│   ├── noise_profile.py     # noise reduction learned from roomtone.mp3
│   ├── roomtone.py          # optional quiet bed under the video (off by default)
│   └── branding.py          # renders the channel artwork
├── branding/                # generated artwork (make branding)
├── docs/                    # notes shared by all series
├── leetcode-the-weird-way/  # SERIES=leetcode (the default)
│   ├── series.toml          # series name, alias, hashtags, title pattern, post texts
│   ├── docs/                # research for upcoming episodes
│   └── Ep01-Two-Sum/
│       ├── episode.toml         # titles, chapters, thumbnail text, which parts become shorts
│       ├── scenes/              # scene0_hook.py ... scene5_outro.py   (you write these)
│       ├── record/              # raw phone recordings: 2026_12_02_15_32_08.mp3 ...
│       ├── voice/               # generated: s0_01.wav, s0_02.wav ...   (don't edit)
│       ├── recording_script.md  # generated: every line to record, in order, with [x] = done
│       ├── media/               # generated: manim renders + caches (make clean deletes it)
│       └── output/              # everything to publish (see output/PUBLISH.md)
│           ├── video/           #   YouTube video + .srt subtitles
│           ├── shorts/          #   1080x1920 shorts with captions, title and handle
│           ├── thumbnails/      #   1280x720, 1080x1920, 1080x1080, 1080x1350
│           └── posts/           #   youtube.md tiktok.md instagram.md facebook.md linkedin.md x.md
└── engineering-mathematics/ # SERIES=engmath
    ├── series.toml
    └── GUIDE.md             # audience, notation, teaching style, book references
```

## Series

```bash
make list                              # every series and its episodes
make preview SERIES=engmath EP=01      # an episode of a given series
make video EP=04                       # no SERIES: default_series from channel.toml (leetcode)
```

`SERIES` is the folder name or the `alias` in its `series.toml`. Episode numbers restart in each
series. To add a series, create a top-level folder with a `series.toml` (copy an existing one).

## The usual workflow

```bash
make script EP=01      # 1. recording_script.md tells you what to say, in order
                       # 2. record on the phone, copy the files into the episode's record/ folder
make plan EP=01        # 3. check which file goes to which line (changes nothing)
make video EP=01       # 4. everything: video, subtitles, shorts, thumbnails, posts
```

Before step 4, `make video EP=01 DRAFT=1` builds the whole kit in 480p in a couple of minutes
(unrecorded lines are silent), to check shorts and thumbnails. `make shorts`, `make thumbs`,
`make posts` and `make captions` redo one part and reuse the main video if nothing changed.

## Shorts, thumbnails, posts

All set in `episode.toml`:

* `[[shorts]]`: one section per short, `from`/`to` are voice line ids (`s3_01` .. `s3_07`).
  The short is cut from the main video, placed in a 1080x1920 frame with the title on top,
  big burned-in captions (most people watch muted) and your handle at the bottom.
  `zoom = 1.1` crops the sides of the video so it fills more of the phone; keep it under ~1.2
  if your scenes use the full width. Keep shorts under 60 s (Reels cut at 90 s).
* `[thumbnail]`: title, subtitle, LaTeX formula, badge, and `frame` = the moment of the
  video used as screenshot (a line id or seconds).
* `[episode]` + `[chapters]`: titles, summary, key points, links and hashtags. Chapters get
  their timestamps automatically from the scene lengths.
* After uploading to YouTube, set `youtube_url` in `[episode]` and run `make posts` again
  so every post links to the video.

While working on one scene:

```bash
make scene EP=01 S=2          # 480p preview of scene 2, plays when done
make scene EP=01 S=2,3 Q=h    # scenes 2 and 3 in 1080p60
make preview EP=01            # whole episode in 480p; unrecorded lines are silent
make status EP=01             # what's recorded, lengths per scene
```

`make scene`, `make preview` and `make video` always run `make voice` first, so new recordings
are cleaned automatically (only new or changed files; cleaned files are reused).

## How recordings are matched to lines

* The lines are every `self.voiceover(file="s0_01", text=...)` in `scenes/*.py`, in scene order.
  So the number of files needed comes from the scene code (125 for episode 1).
* Files in `record/` are sorted by name. Phone names are date + time, so this is recording
  order: 1st file → `s0_01`, 2nd → `s0_02`, ...  You can record a few lines at a time;
  the next files simply continue where the last ones stopped.
* **Re-take of one line later:** name the file after the line, e.g. `s1_05.mp3` or
  `retake_s1_05.m4a`. It replaces that line; the old take can stay in `record/`, and nothing
  after it shifts.
* **Re-record a whole scene:** put the files in `record/scene3/` (any folder name with the
  scene number). They go only to scene 3's lines, in order.
* **A bad take during a session:** delete it, or every following line shifts by one.
  `make plan` warns when a recording's length doesn't fit its text, which is how a shift shows up.
* When a line loses its recording, its old wav is moved to `voice/_old/` (never deleted).

## Options

| Variable | Default | Meaning |
|---|---|---|
| `SERIES` | `default_series` in `channel.toml` | series folder name or alias (`leetcode`, `engmath`) |
| `EP` | newest episode of the series | `1`, `01`, `ep01` or the folder name |
| `S` | all | scene number, class name, or a list `0,2,5` |
| `Q` | `l` (video: `h`) | `l` 480p15 · `m` 720p30 · `h` 1080p60 · `p` 1440p60 · `k` 4K |
| `SPEED` | `1.2` | voice speed-up, pitch unchanged (`1` = original). Changing it re-cleans everything |
| `FORCE=1` | | clean every recording again |
| `TRIM=1` | | trim silence at the start and end of each take |
| `KEEP_BREATHS=1` | | don't turn breaths down |
| `ENGINE` | `auto` | denoiser: `deepfilter` (best, if installed) · `rnnoise` · `fft` · `none` |
| `FALLBACK` | `silent` | voice for unrecorded lines in previews: `silent` · `gtts` · `error` |
| `DRAFT=1` | | `make video/shorts/thumbs/posts` in 480p with silent gaps (for checking) |
| `OPEN` | | `make scene` plays the result (`OPEN=0` to skip); `make video OPEN=1` plays it too |

## New episode

```bash
make new SERIES=engmath N=01 NAME=First-Order-ODEs
# creates engineering-mathematics/Ep01-First-Order-ODEs/ with a starter scene
```

Scenes start like this (style and voice come from `common/`; `make` sets the paths):

```python
from manim import *
from manim_voiceover import VoiceoverScene
from style import *
from voice import RecordedVoice

class Hook(VoiceoverScene):
    def construct(self):
        self.camera.background_color = BG
        self.set_speech_service(RecordedVoice())
        with self.voiceover(file="s0_01", text="...") as tracker:
            ...
```

Name scene files `sceneN_something.py`; the number sets the order. Line ids are `sN_MM`.

## What is in git

Scenes, `episode.toml`, `series.toml`, tools, the raw recordings in `record/` (they can't be recreated) and
`recording_script.md` (generated, but handy to read on GitHub while recording). Everything else
that is generated is ignored. After a fresh clone, rebuild it with:

```bash
make voice EP=03       # voice/*.wav
make video EP=03       # media/ and output/ (runs make voice too)
make branding          # branding/*.png
```

## Setup

```bash
sudo apt install ffmpeg texlive-latex-extra texlive-fonts-extra dvisvgm   # or texlive-full
pip install -r requirements.txt
make check
```

Running manim by hand also works: `cd leetcode-the-weird-way/Ep01-Two-Sum && PYTHONPATH=../../common manim -pql scenes/scene0_hook.py Hook`.
