# Manim-Videos - episode workflow.   Run `make` (or `make help`) to see everything.
#
# Common variables (all optional):
#   EP=01        episode (1, 01, ep01 or folder name). Default: the newest episode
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
#   DRAFT=1      video/shorts/thumbs/posts in quick 480p, unrecorded lines as silence
#   ROOMTONE=0     quiet bed under the voice (off): auto = common/roomtone.mp3 | brown | file
#   ROOMTONE_DB=auto  its level: matched to your cleaned voice, or a number like -50

PY       ?= python3
STUDIO   := $(PY) tools/studio.py
EP       ?=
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
ROOMTONE    ?= 0
ROOMTONE_DB ?= auto
export ROOMTONE ROOMTONE_DB

# quality + voice rule for the publishing targets (video, main, shorts, thumbs, posts)
PUB_Q  = $(if $(DRAFT),l,$(if $(filter l,$(Q)),h,$(Q)))
PUB_FB = $(if $(DRAFT),silent,error)
PUBLISH = $(STUDIO) publish $(EP) -q $(PUB_Q) --fallback $(PUB_FB)

VOICE_FLAGS  = --speed $(SPEED) --engine $(ENGINE) $(if $(FORCE),--force) \
               --profile $(PROFILE) --reduce $(REDUCE) --sensitivity $(SENSITIVITY) \
               $(if $(TRIM),--trim) $(if $(KEEP_BREATHS),--keep-breaths)
RENDER_FLAGS = $(if $(S),-s $(S)) -q $(Q) --fallback $(FALLBACK) $(if $(OPEN),--open)

.DEFAULT_GOAL := help
.PHONY: help list check new script plan voice status scene preview video main shorts thumbs \
        posts captions branding all clean

help:
	@echo ""
	@echo "  Manim-Videos                                    (EP= defaults to the newest episode)"
	@echo ""
	@echo "  Everything at once"
	@echo "    make video EP=01           voice + main video 1080p60 + captions + shorts + thumbnails"
	@echo "                               + posts for every platform  ->  Ep01-.../output/PUBLISH.md"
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
	@echo "  Scenes"
	@echo "    make scene EP=01 S=0       render scene 0 in 480p and play it"
	@echo "    make scene EP=01 S=2,3 Q=h render scenes 2 and 3 in 1080p60"
	@echo "    make preview EP=01         whole episode in 480p (missing lines are silent)"
	@echo ""
	@echo "  Other"
	@echo "    make list                  episodes and how much is recorded"
	@echo "    make new N=02 NAME=Valid-Parentheses   create a new episode folder"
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
	@$(STUDIO) list

check:
	@$(STUDIO) check

new:
	@$(STUDIO) new "$(N)" "$(NAME)"

script:
	@$(STUDIO) script $(EP)

plan:
	@$(STUDIO) plan $(EP)

voice:
	@$(STUDIO) voice $(EP) $(VOICE_FLAGS)

status:
	@$(STUDIO) status $(EP)

# one or more scenes; plays the result unless OPEN=0
scene: voice
	@$(STUDIO) scene $(EP) $(if $(S),-s $(S)) -q $(Q) --fallback $(FALLBACK) \
		$(if $(filter 0,$(OPEN)),,--open)

# whole episode, quick quality, missing lines as silence
preview: voice
	@$(STUDIO) render $(EP) $(RENDER_FLAGS)

# everything: main video + captions + shorts + thumbnails + posts (DRAFT=1 for a quick check)
video: voice
	@$(PUBLISH) $(if $(OPEN),--open)

# only the main YouTube video
main: voice
	@$(STUDIO) render $(EP) -q $(PUB_Q) --fallback $(PUB_FB) $(if $(OPEN),--open)

shorts: voice
	@$(PUBLISH) --only shorts

thumbs: voice
	@$(PUBLISH) --only thumbs

posts: voice
	@$(PUBLISH) --only posts

captions: voice
	@$(PUBLISH) --only captions

all: video

# channel artwork (YouTube banner) -> branding/
branding:
	@mkdir -p branding
	@$(PY) tools/branding.py

clean:
	@$(STUDIO) clean $(EP)
