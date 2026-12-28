# Manim-Videos - episode workflow.   Run `make` (or `make help`) to see everything.
#
# Common variables (all optional):
#   SERIES=leetcode   series: folder name or alias from its series.toml (leetcode, engmath).
#                Default: default_series in channel.toml
#   EP=01        episode (1, 01, ep01 or folder name). Default: the newest of that series
#   S=0          scene(s): number, class name, or a list like 0,2,5
#   Q=l          quality: l=480p15  m=720p30  h=1080p60  p=1440p60  k=2160p60
#   SPEED=1.2    voice speed-up when cleaning recordings (1 = original speed)
#   FALLBACK=silent   voice for lines not recorded yet: silent | gtts | error
#   OPEN=1       play the result when done        FORCE=1  re-clean every recording
#   TRIM=1       trim silence at both ends         KEEP_BREATHS=1  don't reduce breaths
#   ENGINE=auto  denoiser: auto | deepfilter | rnnoise | fft | none
#   PROFILE=auto noise profile: learn your room noise from common/roomtone.mp3 and remove it
#                (like Audacity Noise Reduction) | 0 = off | path to another file
#   REDUCE=12    dB removed by the noise profile      SENSITIVITY=1.5  higher removes more
#   VOICE=me     voice of the video: me (recordings) | ai (ElevenLabs) | mix (mine, else ai)
#                Default: `default` in the [voice] block of series.toml, else me
#   YES=1        don't ask before spending credits or replacing a video made with another voice
#   MODEL=eleven_v4     ElevenLabs model for make tts and for VOICE=ai|mix
#                Default: `tts_model` in the [voice] block of series.toml
#   LINES=s1_01,s1_05   make tts: only these lines      DRY=1  make tts: only show the plan
#   DRAFT=1      video/shorts/thumbs/posts in quick 480p, unrecorded lines as silence
#   ROOMTONE=0     quiet bed under the voice (off): auto = common/roomtone.mp3 | brown | file
#   ROOMTONE_DB=auto  its level: matched to your cleaned voice, or a number like -50

PY       ?= python3
STUDIO   := $(PY) tools/studio.py
SERIES   ?=
EP       ?=
# which episode: passed to every episode command
WHICH     = $(EP) --series "$(SERIES)"
S        ?=
Q        ?= l
SPEED    ?= 1.2
ENGINE   ?= auto
PROFILE  ?= auto
REDUCE   ?= 12
SENSITIVITY ?= 1.5
FALLBACK ?= silent
OPEN     ?=
FORCE    ?=
TRIM     ?=
KEEP_BREATHS ?=
DRAFT    ?=
VOICE    ?=
DRY      ?=
YES      ?=
# terminals set a LINES variable too, so only `make tts LINES=...` counts
TTS_LINES = $(if $(filter command,$(origin LINES)),$(LINES))
# the same for MODEL: a variable of the terminal must never choose what costs credits
MODEL_ARG = $(if $(filter command,$(origin MODEL)),$(if $(MODEL),--model "$(MODEL)"))
# one video of an episode that holds several ([[videos]] in episode.toml): V=1.1
VIDEO_ARG = $(if $(filter command,$(origin V)),$(if $(V),--video "$(V)"))
ROOMTONE    ?= 0
ROOMTONE_DB ?= auto
export ROOMTONE ROOMTONE_DB

# quality + voice rule for the publishing targets (video, main, shorts, thumbs, posts)
PUB_Q  = $(if $(DRAFT),l,$(if $(filter l,$(Q)),h,$(Q)))
PUB_FB = $(if $(DRAFT),silent,error)
PUBLISH = $(STUDIO) publish $(WHICH) -q $(PUB_Q) --fallback $(PUB_FB) $(VOICE_ARG) $(YES_ARG) $(VIDEO_ARG)
VOICE_ARG = $(if $(VOICE),--voice "$(VOICE)") $(MODEL_ARG)
YES_ARG   = $(if $(YES),--yes)

VOICE_FLAGS  = --speed $(SPEED) --engine $(ENGINE) $(if $(FORCE),--force) \
               --profile $(PROFILE) --reduce $(REDUCE) --sensitivity $(SENSITIVITY) \
               $(if $(TRIM),--trim) $(if $(KEEP_BREATHS),--keep-breaths)
RENDER_FLAGS = $(if $(S),-s $(S)) -q $(Q) --fallback $(FALLBACK) $(if $(OPEN),--open) \
               $(VOICE_ARG) $(YES_ARG) $(VIDEO_ARG)

.DEFAULT_GOAL := help
.PHONY: schedule reminders map tidy site help list check new script plan voice voice-auto tts status scene preview video main shorts thumbs \
        posts captions branding all clean

help:
	@echo ""
	@echo "  Manim-Videos"
	@echo ""
	@echo "  Choosing the episode (works with every command that takes EP=)"
	@echo "    SERIES=leetcode EP=04      series folder or alias (leetcode, engmath) + episode number"
	@echo "    without SERIES             default_series from channel.toml"
	@echo "    without EP                 the newest episode of that series"
	@echo ""
	@echo "  Everything at once"
	@echo "    make video EP=01           voice + main video 1080p60 + captions + shorts + thumbnails"
	@echo "                               + posts for every platform  ->  <series>/Ep01-.../output/PUBLISH.md"
	@echo "    make video EP=01 DRAFT=1   the same, quick 480p, missing lines as silence (to check)"
	@echo ""
	@echo "  Parts (they reuse the main video when nothing changed)"
	@echo "    make main EP=01            only the YouTube video (1080p60)"
	@echo "    make shorts EP=01          vertical 9:16 shorts from [[shorts]] in episode.toml"
	@echo "    make thumbs EP=01          thumbnails: YouTube 16:9, vertical, square, 4:5"
	@echo "    make posts EP=01           titles/descriptions/captions for every platform"
	@echo "    make captions EP=01        the .srt subtitle file for YouTube"
	@echo ""
	@echo "  Voice"
	@echo "    make script EP=01          write recording_script.md (what to record, in order)"
	@echo "    make plan EP=01            show which recording goes to which line (changes nothing)"
	@echo "    make voice EP=01           clean record/*.mp3 -> voice/s0_01.wav ... (only new/changed)"
	@echo "    make status EP=01          recorded / missing lines and their lengths"
	@echo ""
	@echo "  AI voice (ElevenLabs)"
	@echo "    make tts EP=01 DRY=1       show the lines and characters to generate (free, offline)"
	@echo "    make tts EP=01             generate new/changed lines -> voice-ai/ (costs credits, asks)"
	@echo "    make tts EP=01 S=1,2       only some scenes      LINES=s1_01,s1_05  only some lines"
	@echo "                               FORCE=1  do them again      YES=1  don't ask"
	@echo "    MODEL=eleven_multilingual_v2   another ElevenLabs model, for make tts and for videos"
	@echo "                               (default: tts_model in series.toml; one folder per model)"
	@echo "    VOICE=me|ai|mix            voice of video, main, scene, preview, shorts, thumbs, posts,"
	@echo "                               captions, status: recordings | ElevenLabs | mine, else ai"
	@echo "                               (default: [voice] in series.toml)"
	@echo ""
	@echo "  Scenes"
	@echo "    make scene EP=01 S=0       render scene 0 in 480p and play it"
	@echo "    make scene EP=01 S=2,3 Q=h render scenes 2 and 3 in 1080p60"
	@echo "    make scene SERIES=engmath EP=01 S=2   the same in another series"
	@echo "    make preview EP=01 V=1.1   one of the [[videos]] of episode.toml (also: make main, make map)"
	@echo "    make schedule EP=01 V=1.1  add it to the publishing calendar (publishing/PLAN.md)"
	@echo "    make reminders EP=01       calendar file (.ics) with the YouTube tasks of this topic"
	@echo "    make tidy EP=01            delete previews and tests, keep final videos and maps"
	@echo "    make preview EP=01         whole episode in 480p (missing lines are silent)"
	@echo ""
	@echo "  Other"
	@echo "    make list                  every series and episode, and how much is recorded"
	@echo "    make list SERIES=engmath   the same for one series"
	@echo "    make new SERIES=engmath N=01 NAME=First-Order-ODEs   create a new episode folder"
	@echo "    make branding              banner, logo, watermark, favicon in branding/"
	@echo "    make check                 check ffmpeg, manim, LaTeX, ... are installed"
	@echo "    make clean EP=01           delete renders/caches (keeps voice and output)"
	@echo ""
	@echo "  Options: Q=l|m|h|p|k  SPEED=1.2  FORCE=1  TRIM=1  KEEP_BREATHS=1  OPEN=1  DRAFT=1"
	@echo "           ROOMTONE=auto|0|brown  ROOMTONE_DB=auto|-50   (room tone: common/roomtone.mp3)"
	@echo "           FALLBACK=silent|gtts|error  ENGINE=auto|deepfilter|rnnoise|fft"
	@echo "           PROFILE=auto|0|file  REDUCE=12  SENSITIVITY=1.5   (noise profile: common/roomtone.mp3)"
	@echo ""

list:
	@$(STUDIO) list --series "$(SERIES)"

check:
	@$(STUDIO) check

new:
	@$(STUDIO) new "$(N)" "$(NAME)" --series "$(SERIES)"

script:
	@$(STUDIO) script $(WHICH)

plan:
	@$(STUDIO) plan $(WHICH)

voice:
	@$(STUDIO) voice $(WHICH) $(VOICE_FLAGS)

# what the commands below run first: like voice, but does nothing when the video's voice is ai
voice-auto:
	@$(STUDIO) voice $(WHICH) $(VOICE_FLAGS) $(VOICE_ARG) --auto

# the only command that calls ElevenLabs (costs credits)
tts:
	@$(STUDIO) tts $(WHICH) $(if $(S),-s $(S)) $(if $(TTS_LINES),--lines "$(TTS_LINES)") \
		$(if $(DRY),--dry) $(if $(FORCE),--force) $(YES_ARG) $(MODEL_ARG)

status:
	@$(STUDIO) status $(WHICH) $(VOICE_ARG)

# one or more scenes; plays the result unless OPEN=0
scene: voice-auto
	@$(STUDIO) scene $(WHICH) $(if $(S),-s $(S)) -q $(Q) --fallback $(FALLBACK) $(VOICE_ARG) \
		$(if $(filter 0,$(OPEN)),,--open)

# whole episode, quick quality, missing lines as silence
preview: voice-auto
	@$(STUDIO) render $(WHICH) $(RENDER_FLAGS)

# everything: main video + captions + shorts + thumbnails + posts (DRAFT=1 for a quick check)
video: voice-auto
	@$(PUBLISH) $(if $(OPEN),--open)

# only the main YouTube video
main: voice-auto
	@$(STUDIO) render $(WHICH) -q $(PUB_Q) --fallback $(PUB_FB) $(VOICE_ARG) $(YES_ARG) $(VIDEO_ARG) $(if $(OPEN),--open)

# add a video, its shorts and posts to publishing/PLAN.md, after the last planned video
# (START=2027-01-03 = not before this day)
reminders:
	@$(STUDIO) reminders $(WHICH)

schedule:
	@$(STUDIO) schedule $(WHICH) $(VIDEO_ARG) $(if $(START),--start "$(START)")

# delete drafts from output/ (previews, raw copies, voice tests); final videos and maps stay
tidy:
	@$(STUDIO) tidy $(WHICH)

# publish the committed site/ folder (students' maps) to GitHub Pages, branch gh-pages
site:
	git subtree push --prefix site origin gh-pages

# revision map of one video, as a PNG for the students: make map SERIES=engmath EP=01 V=1.1
map:
	@$(STUDIO) map $(WHICH) $(VIDEO_ARG) $(if $(OPEN),--open)

shorts: voice-auto
	@$(PUBLISH) --only shorts

thumbs: voice-auto
	@$(PUBLISH) --only thumbs

posts: voice-auto
	@$(PUBLISH) --only posts

captions: voice-auto
	@$(PUBLISH) --only captions

all: video

# channel artwork (YouTube banner) -> branding/
branding:
	@mkdir -p branding
	@$(PY) tools/branding.py

clean:
	@$(STUDIO) clean $(WHICH)
