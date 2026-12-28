#!/usr/bin/env python3
"""
studio.py - one tool for the whole episode workflow. Normally you call it through `make`
(see `make help`), but it works on its own too:

    python3 tools/studio.py <command> [episode] [options]

Commands
    list                      every series and its episodes (or one, with --series)
    new <NN> <Name>           create a new episode folder (e.g. new 02 Valid-Parentheses)
    script  [EP]              write <episode>/recording_script.md from the scene code
    plan    [EP]              show which recording becomes which voice line (changes nothing)
    voice   [EP]              clean new/changed recordings -> <episode>/voice/sX_YY.wav
    status  [EP]              recorded / missing lines and their lengths
    tts     [EP]              generate lines with ElevenLabs -> <episode>/voice-ai/ (costs credits)
    scene   [EP] -s S         render one or more scenes (S = number, class name, or 0,2,5)
    render  [EP]              render every scene and join them into one video
    publish [EP]              main video + captions, shorts, thumbnails, posts (--only ...)
    check                     check that ffmpeg, manim, LaTeX, ... are installed
    clean   [EP]              delete rendered media of an episode (keeps voice, voice-ai, output)

--voice me|ai|mix chooses the voice of a video: recordings, ElevenLabs, or recordings where they
exist and ElevenLabs for the rest. Without it: `default` in the [voice] block of series.toml.

EP can be 1, 01, ep01 or the folder name; without it the newest episode of the series is used.
--series takes the folder name or alias of a series (a top-level folder with a series.toml);
without it, default_series from channel.toml is used.

How recordings are matched to voice lines (see `plan`):
  * Every self.voiceover(file="s0_01", text=...) in scenes/*.py is one line, in scene
    order. That list (also in recording_script.md) decides how many files are needed.
  * Files in <episode>/record/ are sorted by name (phone names = date + time) and
    given to the lines in order: 1st file -> s0_01, 2nd -> s0_02, ...
  * Optional sub-folders record/scene0/, record/scene3/, ... (any name with the scene
    number) are matched only to the lines of that scene - handy when you record a
    scene again.
  * A file whose name contains a line id (e.g. s1_05.mp3, retake_s1_05.m4a) always
    goes to that line, whatever its position. Use this for single re-takes.
"""
import argparse
import ast
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent          # Manim-Videos/
COMMON = ROOT / "common"
CLEAN_VOICE = Path(__file__).resolve().parent / "clean_voice.py"

AUDIO_IN = {".mp3", ".m4a", ".wav", ".ogg", ".opus", ".aac", ".flac", ".amr", ".3gp", ".webm"}
QUALITY = {"l": "480p15", "m": "720p30", "h": "1080p60", "p": "1440p60", "k": "2160p60"}
WORDS_PER_SECOND = 2.5          # normal speaking pace, used for sanity checks
LINE_ID = re.compile(r"(?:^|[^a-z0-9])(s\d+_\d+)(?![0-9])", re.I)


# ======================================================================= helpers
def natural_key(s):
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", str(s))]


def die(msg):
    sys.exit(f"\nError: {msg}")


def probe_duration(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                        "-of", "csv=p=0", str(path)], capture_output=True, text=True)
    try:
        return float(r.stdout.strip())
    except ValueError:
        return 0.0


def fmt_s(seconds):
    m, s = divmod(int(round(seconds)), 60)
    return f"{m}:{s:02d}"


# ======================================================================= series
def read_toml(path):
    try:
        return tomllib.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return {}
    except tomllib.TOMLDecodeError as e:
        die(f"{path.relative_to(ROOT)}: {e}")


class Series:
    """A top-level folder with a series.toml."""
    def __init__(self, path):
        self.path = Path(path)
        self.folder = self.path.name
        self.config = read_toml(self.path / "series.toml")
        self.name = self.config.get("name") or self.folder
        self.alias = self.config.get("alias") or self.folder

    def matches(self, ref):
        return ref.strip().lower() in (self.folder.lower(), self.alias.lower())

    def episodes(self):
        eps = [Episode(p, self) for p in self.path.iterdir()
               if p.is_dir() and re.match(r"ep\d+|\d+-", p.name, re.I) and (p / "scenes").is_dir()]
        return sorted(eps, key=lambda e: (e.number, e.name))


def all_series():
    return [Series(p.parent) for p in sorted(ROOT.glob("*/series.toml"))]


def default_series_ref():
    return str(read_toml(ROOT / "channel.toml").get("channel", {}).get("default_series", ""))


def resolve_series(ref=None):
    found = all_series()
    if not found:
        die(f"no series in {ROOT} (a series is a folder with a series.toml)")
    known = ", ".join(f"{s.alias} ({s.folder})" for s in found)
    wanted = ref or default_series_ref()
    if not wanted:
        die(f"no series given: use SERIES=..., or set default_series in channel.toml. Series: {known}")
    hits = [s for s in found if s.matches(wanted)]
    if not hits:
        where = "" if ref else " (default_series in channel.toml)"
        die(f'series "{wanted}"{where} not found. Series: {known}')
    if len(hits) > 1:
        die(f'"{wanted}" matches several series: {", ".join(s.folder for s in hits)}. '
            f"Give each series.toml its own alias")
    return hits[0]


def make_args(series, number):
    """The make arguments that select an episode, e.g. EP=04 or SERIES=engmath EP=01."""
    prefix = "" if series.matches(default_series_ref()) else f"SERIES={series.alias} "
    return f"{prefix}EP={number:02d}"


# ======================================================================= episodes
class Episode:
    def __init__(self, path, series=None):
        self.path = Path(path)
        self.series = series or Series(self.path.parent)
        self.name = self.path.name
        m = re.match(r"(?:ep)?(\d+)", self.name, re.I)      # Ep03-Perfect-Squares or 01-Arithmetic
        self.number = int(m.group(1)) if m else 0
        self.scenes_dir = self.path / "scenes"
        self.record_dir = self.path / "record"
        self.voice_dir = self.path / "voice"
        self.ai_dir = self.path / "voice-ai"
        self.media_dir = self.path / "media"
        self.output_dir = self.path / "output"
        self.manifest_path = self.voice_dir / ".manifest.json"
        self.make_args = make_args(self.series, self.number)
        self.prefix = self.name.split("-")[0]      # start of the names of the shorts
        self.video = {}                            # one [[videos]] entry, when V= is given

    # ---- scenes and their voice lines (the scene code is the source of truth)
    def scenes(self):
        """[(scene_number, file Path, [class names], [(line_id, text)])] in order."""
        out = []
        for f in sorted(self.scenes_dir.glob("scene*.py"), key=lambda p: natural_key(p.name)):
            m = re.match(r"scene(\d+)", f.stem)
            if not m:
                continue
            tree = ast.parse(f.read_text(encoding="utf-8"), filename=str(f))
            classes = [n.name for n in tree.body if isinstance(n, ast.ClassDef) and any(
                (getattr(b, "id", None) or getattr(b, "attr", "")).endswith("Scene")
                for b in n.bases)]
            lines = []
            for node in ast.walk(tree):
                if (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
                        and node.func.attr == "voiceover"):
                    kw = {k.arg: k.value for k in node.keywords}
                    fid = kw.get("file")
                    if isinstance(fid, ast.Constant) and isinstance(fid.value, str):
                        txt = kw.get("text")
                        txt = (" ".join(txt.value.split())
                               if isinstance(txt, ast.Constant) and isinstance(txt.value, str)
                               else "")
                        lines.append((node.lineno, fid.value, txt))
            lines = [(fid, t) for _, fid, t in sorted(lines)]
            if classes:
                out.append((int(m.group(1)), f, classes, lines))
        if not out:
            die(f"no scenes found in {self.scenes_dir} (files must be named sceneN_*.py)")
        return out

    def voice_lines(self):
        """Ordered [(line_id, text, scene_number)] for the whole episode."""
        seen, result = set(), []
        for num, f, _, lines in self.scenes():
            for fid, text in lines:
                if fid in seen:
                    die(f'line id "{fid}" is used twice (second time in {f.name})')
                seen.add(fid)
                result.append((fid, text, num))
        return result

    def manifest(self):
        try:
            return json.loads(self.manifest_path.read_text())
        except (OSError, ValueError):
            return {}


def resolve_episode(ref, series_ref=None):
    series = resolve_series(series_ref)
    eps = series.episodes()
    if not eps:
        die(f"no episodes in {series.name} ({series.folder}/) yet. Create one with:  "
            f"make new SERIES={series.alias} N=01 NAME=My-Topic")
    if not ref:
        return eps[-1]
    r = str(ref).strip().lower()
    for e in eps:
        if e.name.lower() == r:
            return e
    digits = re.sub(r"^ep", "", r)
    if digits.isdigit():
        for e in eps:
            if e.number == int(digits):
                return e
    die(f'episode "{ref}" not found in {series.name}. Episodes: {", ".join(e.name for e in eps)}')


def pick_episode(args):
    """The episode chosen on the command line; says which one it is."""
    ep = resolve_episode(args.ep, args.series)
    print(f"[{ep.series.name}] {ep.name}", flush=True)
    return ep


# ======================================================================= voice source
VOICE_NAMES = {"me": "recordings", "ai": "ElevenLabs", "mix": "recordings + ElevenLabs"}


def voice_mode(ep, wanted=None):
    """me, ai or mix: from the command line, else from the series, else me."""
    mode = str(wanted or ep.series.config.get("voice", {}).get("default") or "me").strip().lower()
    if mode not in VOICE_NAMES:
        die(f'unknown voice "{mode}" (use VOICE=me, VOICE=ai or VOICE=mix)')
    return mode


def ai_model(ep, wanted=None):
    """The ElevenLabs model: from the command line, else from the series."""
    import elevenlabs as el
    try:
        return el.model_name(ep.series.config.get("voice", {}), wanted)
    except el.TTSError as e:
        die(str(e))


def ai_folder(ep, model):
    """Each model has its own folder, so a new one never replaces older audio. The first model
    keeps voice-ai/ itself; the others use voice-ai/<model>/."""
    import elevenlabs as el
    return ep.ai_dir if model == el.OLD_MODEL else ep.ai_dir / model


def ai_manifest(folder):
    path = folder / ".manifest.json"
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return {}
    except ValueError:         # treating it as empty would pay for every line again
        die(f"{path.relative_to(ROOT)} is damaged. Repair it, or delete it to start over.")


class VoiceSource:
    """Which audio file each voice line uses, and the folder manim reads them from."""
    def __init__(self, ep, wanted=None, model=None):
        self.ep, self.mode = ep, voice_mode(ep, wanted)
        self.model = None if self.mode == "me" else ai_model(ep, model)
        ai_dir = ai_folder(ep, self.model) if self.model else None
        self.dir = {"me": ep.voice_dir, "ai": ai_dir}.get(self.mode, ep.media_dir / "voice-mix")
        folders = {"me": [ep.voice_dir], "ai": [ai_dir]}.get(self.mode, [ep.voice_dir, ai_dir])
        made = ai_manifest(ai_dir) if ai_dir else {}
        self.files, self.changed = {}, set()       # changed: AI audio of an older text
        for fid, text, _ in ep.voice_lines():
            wav = next((d / f"{fid}.wav" for d in folders if (d / f"{fid}.wav").exists()), None)
            if wav is None:
                continue
            self.files[fid] = wav
            entry = made.get(fid, {})
            if wav.parent == ai_dir and (entry.get("text") != text or not entry.get("wav")
                                         or entry.get("model") != self.model):
                self.changed.add(fid)

    def prepare(self):
        """Create the folder of links that VOICE=mix uses."""
        if self.mode == "mix":
            if self.dir.exists():
                shutil.rmtree(self.dir)
            self.dir.mkdir(parents=True)
            for fid, wav in self.files.items():
                (self.dir / f"{fid}.wav").symlink_to(wav.resolve())
        return self

    def key(self, scenes):
        """Identifies the audio of these scenes, whatever the dates of the files."""
        if self.mode == "me":
            return "me"        # dates are enough here, as before
        used = []
        for fid in (fid for _, _, _, lines in scenes for fid, _ in lines):
            if fid in self.files:
                st = self.files[fid].stat()
                used.append([fid, self.files[fid].parent.name, st.st_size, st.st_mtime_ns])
        return f"{self.mode}:{hashlib.sha1(json.dumps(used).encode()).hexdigest()[:16]}"


# A hidden .voice file next to each video and scene clip says which voice it was made with.
def voice_stamp(video):
    return video.with_name(f".{video.stem.lstrip('.')}.voice")


def made_with(video):
    """The voice key of a video. Videos older than VOICE= have no stamp: they use recordings."""
    try:
        return voice_stamp(video).read_text().strip()
    except FileNotFoundError:
        return "me"


# ======================================================================= matching
def recordings(ep):
    """(top_level_files, {scene_number: files}, other_folders) - all sorted by name."""
    if not ep.record_dir.is_dir():
        return [], {}, []
    top, by_scene, other = [], {}, []
    for p in sorted(ep.record_dir.iterdir(), key=lambda p: natural_key(p.name)):
        if p.is_file() and p.suffix.lower() in AUDIO_IN and p.stem.lower() != "roomtone":
            top.append(p)
        elif p.is_dir() and not p.name.startswith((".", "_")):
            m = re.search(r"(\d+)", p.name)
            files = sorted((f for f in p.iterdir() if f.is_file() and f.suffix.lower() in AUDIO_IN),
                           key=lambda f: natural_key(f.name))
            if m:
                by_scene.setdefault(int(m.group(1)), []).extend(files)
            elif files:
                other.append(p)
    return top, by_scene, other


def match(ep):
    """Return (mapping {line_id: Path}, warnings [str], lines)."""
    lines = ep.voice_lines()
    ids = [fid for fid, _, _ in lines]
    scene_of = {fid: n for fid, _, n in lines}
    top, by_scene, other = recordings(ep)
    warnings, mapping = [], {}

    for folder in other:
        warnings.append(f"record/{folder.name}/ ignored: its name has no scene number "
                        f"(use e.g. record/scene2/)")

    # 1) explicit names win (s1_05.mp3, retake_s1_05.m4a, ...)
    explicit, named = {}, set()
    pool = top + [f for n in sorted(by_scene) for f in by_scene[n]]
    for f in pool:
        m = LINE_ID.search(f.stem)
        if not m:
            continue
        named.add(f)                     # never part of the in-order sequence
        fid = m.group(1).lower()
        if fid not in scene_of:
            warnings.append(f"{f.relative_to(ep.record_dir)}: there is no line {fid} in the scenes")
            continue
        if fid in explicit:
            warnings.append(f"{fid}: several files are named for it, using the last one "
                            f"({f.name} instead of {explicit[fid].name})")
        explicit[fid] = f
    mapping.update(explicit)
    replaced = {}                        # fid -> old take that a named retake replaces

    def assign(targets, files, where):
        # In-order files keep their position: the take recorded for a line that has a
        # named retake is simply skipped, so nothing after it shifts.
        for fid, f in zip(targets, files):
            if fid in explicit:
                replaced[fid] = f
            else:
                mapping[fid] = f
        if len(files) > len(targets):
            extra = ", ".join(f.name for f in files[len(targets):])
            warnings.append(f"{where}: {len(files) - len(targets)} more recording(s) than "
                            f"lines; unused: {extra}")

    # 2) scene folders: in order, only to that scene's lines
    folder_filled = set()
    for n in sorted(by_scene):
        files = [f for f in by_scene[n] if f not in named]
        targets = [fid for fid in ids if scene_of[fid] == n]
        assign(targets, files, f"record/ folder for scene {n}")
        folder_filled.update(targets[:len(files)])

    # 3) top-level files: in order, to every line not filled by a scene folder
    files = [f for f in top if f not in named]
    targets = [fid for fid in ids if fid not in folder_filled]
    assign(targets, files, "record/")

    # 4) sanity check: a recording much longer/shorter than its text usually means the
    #    order slipped (a missing or extra take shifts every following line)
    texts = {fid: t for fid, t, _ in lines}
    for fid in ids:
        f = mapping.get(fid)
        if f is None or not texts[fid]:
            continue
        expected = max(0.8, len(texts[fid].split()) / WORDS_PER_SECOND)
        dur = probe_duration(f)
        if dur and not (0.38 <= dur / expected <= 2.8):
            warnings.append(f"{fid}: {f.name} is {dur:.1f} s but the text needs about "
                            f"{expected:.1f} s - wrong take or shifted order?  \"{texts[fid][:45]}\"")
    for fid, f in replaced.items():
        warnings.append(f"{fid}: old take {f.relative_to(ep.record_dir)} replaced by "
                        f"{mapping[fid].relative_to(ep.record_dir)} (ok)")
    return mapping, warnings, lines


# ======================================================================= commands
def cmd_list(args):
    default = default_series_ref()
    for s in [resolve_series(args.series)] if args.series else all_series():
        print(f"\n{s.name}  (SERIES={s.alias}{', default' if s.matches(default) else ''})  {s.folder}/")
        if s.config.get("tagline"):
            print(f"  {s.config['tagline']}")
        eps = s.episodes()
        for e in eps:
            sc = e.scenes()
            n_lines = sum(len(x[3]) for x in sc)
            n_done = sum(1 for fid, _, _ in e.voice_lines() if (e.voice_dir / f"{fid}.wav").exists())
            print(f"  {e.name:<32} {len(sc)} scenes, {n_done}/{n_lines} lines recorded")
        if not eps:
            print("  (no episodes yet)")


def cmd_new(args):
    series = resolve_series(args.series)
    num = int(re.sub(r"\D", "", args.number) or 0)
    if not num:
        die("give the episode number, e.g.  make new N=02 NAME=Valid-Parentheses")
    name = re.sub(r"[^A-Za-z0-9_-]+", "-", args.title).strip("-") or "Untitled"
    path = series.path / f"{series.config.get('folder_prefix', 'Ep')}{num:02d}-{name}"
    print(f"[{series.name}] {path.name}", flush=True)
    if path.exists():
        die(f"{path.relative_to(ROOT)} already exists")
    ep_args = make_args(series, num)
    for d in ("scenes", "record", "voice"):
        (path / d).mkdir(parents=True)
    (path / "scenes" / "scene0_hook.py").write_text(f'''"""
Episode {num} - {name.replace("-", " ")} | Scene 0: Hook

Render from the project root (Manim-Videos/):
    make scene {ep_args} S=0          # quick preview, 480p
    make scene {ep_args} S=0 Q=h      # final quality, 1080p60
"""
from manim import *
from manim_voiceover import VoiceoverScene

from style import *
from voice import RecordedVoice


class Hook(VoiceoverScene):
    def construct(self):
        self.camera.background_color = BG
        self.set_speech_service(RecordedVoice())

        title = Text("{name.replace("-", " ")}", font_size=72, weight=BOLD)
        with self.voiceover(file="s0_01", text="Welcome to a new episode.") as tracker:
            self.play(Write(title), run_time=tracker.duration)
''', encoding="utf-8")
    pretty = name.replace("-", " ")
    yt_title = series.config.get("youtube_title", "{title}").replace("{title}", pretty).replace("{n}", str(num))
    # JSON strings, numbers and lists are also valid TOML
    fields = "".join(f"{k:<13} = {json.dumps(v, ensure_ascii=False)}\n"
                     for k, v in series.config.get("episode_fields", {}).items())
    (path / "episode.toml").write_text(f'''# Titles, shorts, thumbnail and post texts for this episode (full example:
# leetcode-the-weird-way/Ep03-Perfect-Squares/episode.toml)

[episode]
title         = "{pretty}"
{fields}youtube_title = "{yt_title}"
hook          = ""
summary       = ""
key_points    = []
code_url      = ""
youtube_url   = ""
hashtags      = []
tags          = []

[chapters]
0 = "Intro"

[thumbnail]
title    = "{pretty.upper()}"
subtitle = ""
formula  = ""
badge    = ""
frame    = "s0_01"

[[shorts]]
name  = "hook"
title = "{pretty}"
from  = "s0_01"
to    = "s0_01"
''', encoding="utf-8")
    print(f"Created {path.relative_to(ROOT)}/  (scenes/, record/, voice/, episode.toml)")
    print(f"Next: write scenes in {path.relative_to(ROOT)}/scenes/, then  make script {ep_args}")


def cmd_script(args, ep=None, quiet=False):
    ep = ep or pick_episode(args)
    scenes = ep.scenes()
    total = sum(len(s[3]) for s in scenes)
    out = [f"# {ep.name.replace('-', ' ')} · Recording script", "",
           f"**{total} lines in total.** One line = one recording, in this order.",
           "Leave about 0.2 s of silence at the start and end of each take.",
           f"Put the files in `record/`, then run `make voice {ep.make_args}`.", ""]
    for num, f, classes, lines in scenes:
        title = f.stem.split("_", 1)[1].replace("_", " ").title() if "_" in f.stem else ""
        out += [f"## Scene {num} · {title}  ({len(lines)} lines)", ""]
        for fid, text in lines:
            done = "x" if (ep.voice_dir / f"{fid}.wav").exists() else " "
            out.append(f"- [{done}] **{fid}** — {text}")
        out.append("")
    target = ep.path / "recording_script.md"
    target.write_text("\n".join(out), encoding="utf-8")
    if not quiet:
        print(f"Wrote {target.relative_to(ROOT)} ({total} lines)")


def print_plan(ep, mapping, warnings, lines, show_all=False):
    current = None
    for fid, text, num in lines:
        src = mapping.get(fid)
        if src is None and not show_all:
            continue
        if num != current:
            current = num
            print(f"\n  Scene {num}")
        where = src.relative_to(ep.record_dir).as_posix() if src else "-- not recorded --"
        print(f"    {fid:<7} <- {where:<34} {text[:48]}")
    missing = [fid for fid, _, _ in lines if fid not in mapping]
    print(f"\n  {len(mapping)}/{len(lines)} lines have a recording"
          + (f", next to record: {missing[0]}" if missing else " - all recorded!"))
    for w in warnings:
        print(f"  ! {w}")


def cmd_plan(args):
    ep = pick_episode(args)
    mapping, warnings, lines = match(ep)
    print(f"{ep.name}: recordings -> voice lines")
    print_plan(ep, mapping, warnings, lines, show_all=args.all)


def noise_profile_file(args):
    """The room-tone recording used as a noise profile, or None.
    --profile auto (default): common/roomtone.* if it exists; 0/off: none; or a file path."""
    v = (getattr(args, "profile", None) or "auto").strip()
    if v.lower() in ("0", "off", "no", "none", "false"):
        return None
    if v.lower() in ("auto", "1", "on", "yes"):
        found = sorted(p for p in COMMON.glob("roomtone.*") if p.suffix.lower() in AUDIO_IN)
        return found[0] if found else None
    path = Path(v).expanduser()
    path = path if path.is_absolute() else ROOT / path
    if not path.exists():
        die(f"noise profile {path} not found")
    return path


def clean_settings(args):
    prof = noise_profile_file(args)
    s = {"speed": args.speed, "engine": args.engine, "trim": args.trim,
         "keep_breaths": args.keep_breaths, "lufs": args.lufs,
         "v": hashlib.sha1(CLEAN_VOICE.read_bytes()).hexdigest()[:10]}
    if prof:   # re-clean when the room tone file or the reduction settings change
        st = prof.stat()
        s["profile"] = [prof.name, st.st_size, int(st.st_mtime), args.reduce, args.sensitivity,
                        hashlib.sha1((Path(__file__).parent / "noise_profile.py")
                                     .read_bytes()).hexdigest()[:10]]
    return s, hashlib.sha1(json.dumps(s, sort_keys=True).encode()).hexdigest()[:12]


def cmd_voice(args, ep=None):
    ep = ep or pick_episode(args)
    if args.auto and voice_mode(ep, args.voice) == "ai":
        return                 # started by another command that doesn't use the recordings
    mapping, warnings, lines = match(ep)
    ep.voice_dir.mkdir(exist_ok=True)
    settings, settings_hash = clean_settings(args)
    manifest = ep.manifest()

    todo = []
    for fid, _, _ in lines:
        src = mapping.get(fid)
        if src is None:
            continue
        st = src.stat()
        entry = {"source": src.relative_to(ep.path).as_posix(), "size": st.st_size,
                 "mtime": int(st.st_mtime), "settings": settings_hash}
        if (args.force or manifest.get(fid) != entry
                or not (ep.voice_dir / f"{fid}.wav").exists()):
            todo.append((fid, src, entry))

    # lines that lost their recording (file deleted / order changed): move the old wav away
    stale = [fid for fid in manifest if fid not in mapping]
    for fid in stale:
        wav = ep.voice_dir / f"{fid}.wav"
        if wav.exists():
            old = ep.voice_dir / "_old"
            old.mkdir(exist_ok=True)
            wav.replace(old / f"{fid}_{time.strftime('%Y%m%d-%H%M%S')}.wav")
            print(f"  {fid}: no recording any more, old file moved to voice/_old/")
        manifest.pop(fid, None)

    if warnings:
        print("Check these:")
        for w in warnings:
            print(f"  ! {w}")
        print()
    if not todo:
        print(f"{ep.name}: voice is up to date ({len(mapping)}/{len(lines)} lines recorded).")
    else:
        prof = noise_profile_file(args)
        print(f"{ep.name}: cleaning {len(todo)} recording(s)  "
              f"(speed {args.speed:g}x, {args.engine} denoiser"
              f"{f', noise profile {prof.relative_to(ROOT)}' if prof else ''})\n")
        cmd = [sys.executable, str(CLEAN_VOICE), *[str(src) for _, src, _ in todo],
               "-o", str(ep.voice_dir), "--names", *[fid for fid, _, _ in todo],
               "--engine", args.engine, "--speed", str(args.speed), "--lufs", str(args.lufs)]
        if prof:
            cmd += ["--noise-profile", str(prof), "--reduce", str(args.reduce),
                    "--sensitivity", str(args.sensitivity)]
        if args.trim:
            cmd.append("--trim")
        if args.keep_breaths:
            cmd.append("--keep-breaths")
        if subprocess.run(cmd).returncode != 0:
            die("clean_voice.py failed (see above)")
        for fid, _, entry in todo:
            manifest[fid] = entry
    ep.manifest_path.write_text(json.dumps(manifest, indent=1, sort_keys=True))
    cmd_script(args, ep, quiet=True)
    missing = [fid for fid, _, _ in lines if fid not in mapping]
    if missing:
        print(f"\n{len(missing)} line(s) still to record, starting at {missing[0]} "
              f"(see {ep.path.relative_to(ROOT)}/recording_script.md)")


def cmd_status(args):
    ep = pick_episode(args)
    if voice_mode(ep, args.voice) != "me":
        return status_ai(ep, args.voice, args.model)
    mapping, warnings, _ = match(ep)
    manifest = ep.manifest()
    done = missing = 0
    total = 0.0
    for num, f, classes, lines in ep.scenes():
        print(f"\nScene {num} · {f.name} ({', '.join(classes)})")
        scene_s = 0.0
        for fid, text in lines:
            wav = ep.voice_dir / f"{fid}.wav"
            if wav.exists():
                d = probe_duration(wav)
                scene_s += d
                done += 1
                src = manifest.get(fid, {}).get("source", "?").split("/")[-1]
                stale = "" if fid in mapping and manifest.get(fid, {}).get("source") == \
                    mapping[fid].relative_to(ep.path).as_posix() else "  (run make voice)"
                print(f"  OK  {fid:<7} {d:5.1f} s  {src:<26} {text[:40]}{stale}")
            else:
                missing += 1
                pending = "  recorded, run make voice" if fid in mapping else ""
                print(f"  --  {fid:<7}   missing  {text[:50]}{pending}")
        total += scene_s
        print(f"  scene voice length: {fmt_s(scene_s)}")
    print(f"\n{done}/{done + missing} lines ready, {fmt_s(total)} of voice in total.")
    for w in warnings:
        print(f"  ! {w}")


def status_ai(ep, wanted, model=None):
    """make status with VOICE=ai or VOICE=mix"""
    src = VoiceSource(ep, wanted, model)
    print(f"Voice: {src.mode} ({VOICE_NAMES[src.mode]}), {src.model}")
    total, count = 0.0, 0
    for num, f, classes, lines in ep.scenes():
        print(f"\nScene {num} · {f.name} ({', '.join(classes)})")
        scene_s = 0.0
        for fid, text in lines:
            count += 1
            wav = src.files.get(fid)
            if wav is None:
                print(f"  --  {fid:<7}   missing  {text[:50]}")
                continue
            d = probe_duration(wav)
            scene_s += d
            note = "  (text changed, run make tts)" if fid in src.changed else ""
            print(f"  OK  {fid:<7} {d:5.1f} s  {'me' if wav.parent == ep.voice_dir else 'ai':<3} "
                  f"{text[:40]}{note}")
        total += scene_s
        print(f"  scene voice length: {fmt_s(scene_s)}")
    print(f"\n{len(src.files) - len(src.changed)}/{count} lines ready, {fmt_s(total)} of voice in total."
          + (f" {len(src.changed)} line(s) have a changed text." if src.changed else ""))


# ---------------------------------------------------------------- ElevenLabs
def short_list(ids, n=12):
    return ", ".join(ids[:n]) + (f" ... ({len(ids)} in total)" if len(ids) > n else "")


def confirm(question, args, why):
    """Ask yes or no. --yes (YES=1) answers yes; without a terminal it stops."""
    if args.yes:
        return
    if not sys.stdin.isatty():
        die(f"{why} needs your confirmation. Run it in a terminal, or add YES=1.")
    try:
        answer = input(f"{question} [y/N] ")
    except (EOFError, KeyboardInterrupt):
        answer = ""
    if answer.strip().lower() not in ("y", "yes"):
        sys.exit("Stopped, nothing was changed.")


def line_id(name):
    """s1_1 -> s1_01"""
    m = re.fullmatch(r"s(\d+)_(\d+)", name)
    return f"s{int(m.group(1))}_{int(m.group(2)):02d}" if m else name


def cmd_tts(args):
    """The only command that calls ElevenLabs."""
    import elevenlabs as el
    ep = pick_episode(args)
    lines = ep.voice_lines()
    ids = [fid for fid, _, _ in lines]
    texts = {fid: t for fid, t, _ in lines}
    chosen = {fid for _, _, _, ls in select_scenes(ep, args.scenes) for fid, _ in ls}
    if args.lines:
        wanted = {line_id(x.strip().lower()) for x in args.lines.split(",") if x.strip()}
        unknown = sorted(wanted - set(ids), key=natural_key)
        if unknown:
            die(f"there is no line {', '.join(unknown)} in the scenes")
        chosen &= wanted
    if not chosen:
        die("no line selected (S= and LINES= don't overlap)")
    try:
        s = el.settings(ep.series.config.get("voice", {}), args.model)
        tempo = el.tempo(ep.series.config.get("voice", {}))
    except el.TTSError as e:
        die(str(e))
    folder = ai_folder(ep, s["model"])
    manifest = ai_manifest(folder)
    wav = lambda fid: folder / f"{fid}.wav"
    mp3 = lambda fid: folder / "original" / f"{fid}.mp3"
    hashes = {fid: el.line_hash(texts[fid], s) for fid in ids}

    buy, convert = [], []      # convert: already paid for, only the wav is missing or has another tempo
    for fid in ids:
        if fid not in chosen:
            continue
        entry = manifest.get(fid, {})
        if args.force or entry.get("hash") != hashes[fid]:
            buy.append(fid)
        elif (not entry.get("wav") or not wav(fid).exists()
              or entry.get("tempo", 1.0) != tempo):
            (convert if mp3(fid).exists() else buy).append(fid)
    empty = [fid for fid in buy if not texts[fid]]
    if empty:
        die(f"no text to read in {short_list(empty)}")

    chars = lambda fids: sum(len(texts[f]) for f in fids)
    print(f"Voice {s['voice_id']}, {s['model']}, stability {s['stability']:g}, "
          f"similarity {s['similarity']:g}"
          + (f", speed {s['speed']:g}" if "speed" in s else " (this model has no speed setting)")
          + f", tempo {tempo:g}x (local, free)")
    print(f"Folder: {folder.relative_to(ROOT)}/")
    if args.dry:
        for fid in buy:
            print(f"  {fid:<7} {len(texts[fid]):>4} characters  {texts[fid][:60]}")
    print(f"{len(chosen)} line(s) selected, {len(chosen) - len(buy) - len(convert)} already done.")
    if convert:
        print(f"{len(convert)} line(s) only need the wav again (free): {short_list(convert)}")
    print(f"To generate: {len(buy)} line(s), {chars(buy)} characters.")
    replaced = [fid for fid in buy if mp3(fid).exists()]
    if replaced:
        print(f"  ! this replaces the audio of {len(replaced)} line(s) in that folder")
    if args.dry:
        print("DRY=1: nothing was sent.")
        return

    made, error = [], None
    try:
        if buy:
            key = el.load_key()
            if not key:
                raise el.TTSError(f"no API key. Put {el.KEY_NAME}=... in .env (see .env.example)")
            confirm(f"Send {len(buy)} line(s), {chars(buy)} characters, to ElevenLabs?", args,
                    "Spending ElevenLabs credits")

        def save(fid, **entry):
            manifest[fid] = {**manifest.get(fid, {}), **entry}
            el.write_atomic(folder / ".manifest.json",
                            json.dumps(manifest, indent=1, sort_keys=True, ensure_ascii=False).encode())

        for fid in convert:
            el.make_wav(mp3(fid), wav(fid), tempo)
            save(fid, wav=True, tempo=tempo)
        fmt = el.FORMATS[0]
        for n, fid in enumerate(buy, 1):
            print(f"  [{n}/{len(buy)}] {fid:<7} {texts[fid][:60]}", flush=True)
            i = ids.index(fid)
            around = {"previous": texts[ids[i - 1]] if i else "",
                      "following": texts[ids[i + 1]] if i + 1 < len(ids) else ""}
            try:
                audio = el.request_speech(texts[fid], s, key, fmt, **around)
            except el.FormatRefused:
                fmt = el.FORMATS[1]
                print(f"  ! your plan refuses {el.FORMATS[0]}, using {fmt} from here on")
                audio = el.request_speech(texts[fid], s, key, fmt, **around)
            # the paid MP3 is saved first; if converting fails, the next run only converts
            el.save_mp3(mp3(fid), audio)
            made.append(fid)
            save(fid, hash=hashes[fid], text=texts[fid], voice_id=s["voice_id"], model=s["model"],
                 settings={k: s[k] for k in ("stability", "similarity", "speed") if k in s},
                 format=fmt, wav=False)
            el.make_wav(mp3(fid), wav(fid), tempo)
            save(fid, wav=True, tempo=tempo)
    except el.TTSError as e:
        error = str(e)
    except KeyboardInterrupt:
        error = "stopped by you. The finished lines are saved."

    src = VoiceSource(ep, "ai", s["model"])
    missing = [fid for fid in ids if fid not in src.files]
    changed = [fid for fid in ids if fid in src.changed]
    print(f"\nGenerated: {len(made)} line(s), {chars(made)} characters.")
    print(f"Still missing in {ep.name}: "
          + (f"{len(missing)} line(s), {chars(missing)} characters: {short_list(missing)}"
             if missing else "none"))
    if changed:
        print(f"Changed text, to generate again: {short_list(changed)}")
    if error:
        die(error)


# ---------------------------------------------------------------- rendering
def select_scenes(ep, selector):
    scenes = ep.scenes()
    if not selector:
        return scenes
    picked = []
    for part in str(selector).split(","):
        part = part.strip()
        hit = [s for s in scenes if (part.isdigit() and s[0] == int(part))
               or part in s[2] or part == s[1].stem]
        if not hit:
            die(f'scene "{part}" not found. Scenes: '
                + ", ".join(f"{n}={c[0]}" for n, _, c, _ in scenes))
        picked += [s for s in hit if s not in picked]
    return picked


def render(ep, scenes, quality, fallback, src, open_player=False):
    env = dict(os.environ)
    env["PYTHONPATH"] = os.pathsep.join(filter(None, [str(COMMON), env.get("PYTHONPATH")]))
    env["VOICE_DIR"] = str(src.dir)
    env["VOICE_FALLBACK"] = fallback
    old = [fid for _, _, _, lines in scenes for fid, _ in lines if fid in src.changed]
    if old:
        print(f"  ! AI audio of an older text (run make tts): {short_list(old)}")
    clips = []
    for scene in scenes:
        num, f, classes, _ = scene
        for cls in classes:
            print(f"\n=== Scene {num}: {cls} ({f.name}) · {QUALITY[quality]} ===", flush=True)
            cmd = ["manim", "render", f"-q{quality}", "--media_dir", str(ep.media_dir),
                   str(f.relative_to(ep.path)), cls]
            if open_player:
                cmd.insert(2, "-p")
            clip = ep.media_dir / "videos" / f.stem / QUALITY[quality] / f"{cls}.mp4"
            clip.parent.mkdir(parents=True, exist_ok=True)
            voice_stamp(clip).write_text("unfinished")
            if subprocess.run(cmd, cwd=ep.path, env=env).returncode != 0:
                die(f"rendering {cls} failed (see above)")
            if not clip.exists():
                die(f"expected output not found: {clip}")
            voice_stamp(clip).write_text(src.key([scene]))
            clips.append(clip)
    return clips


def require_voice(ep, scenes, src):
    if src.mode != "me":
        ids = [fid for _, _, _, lines in scenes for fid, _ in lines]
        need = [fid for fid in ids if fid not in src.files]
        old = [fid for fid in ids if fid in src.changed]
        if need or old:
            why = [f"{len(need)} line(s) have no audio yet: {short_list(need)}"] if need else []
            why += [f"{len(old)} line(s) have a new text: {short_list(old)}"] if old else []
            die("\n".join(why) + f"\nGenerate them with: make tts {ep.make_args}"
                + ("   (or record them)" if src.mode == "mix" else "   (or use VOICE=me)"))
        return
    need = [fid for _, _, _, lines in scenes for fid, _ in lines
            if not (ep.voice_dir / f"{fid}.wav").exists()]
    if need:
        die(f"{len(need)} line(s) have no recording yet: {', '.join(need[:12])}"
            f"{' ...' if len(need) > 12 else ''}\n"
            f"Record them (or render a preview: make preview), then: make voice")


def cmd_scene(args):
    ep = pick_episode(args)
    if not args.scenes:
        die("which scene? e.g.  make scene S=0   (numbers, class names, or 0,2,5)")
    scenes = select_scenes(ep, args.scenes)
    src = VoiceSource(ep, args.voice, args.model).prepare()
    if args.fallback == "error":
        require_voice(ep, scenes, src)
    clips = render(ep, scenes, args.quality, args.fallback, src, open_player=args.open)
    print("\nDone:")
    for c in clips:
        print(f"  {c.relative_to(ROOT)}  ({fmt_s(probe_duration(c))})")


def pick_video(ep, number):
    """One [[videos]] entry of episode.toml: a folder can hold several YouTube videos."""
    import tomllib
    videos = tomllib.loads((ep.path / "episode.toml").read_text(encoding="utf-8")).get("videos", [])
    for v in videos:
        if v["number"] == str(number).strip():
            slug = re.sub(r"\W+", "-", v["title"]).strip("-")
            v["name"] = f"{ep.name.split('-', 1)[-1]}-{v['number']}-{slug}"      # Arithmetic-1.1-Integers
            # everything of this video goes to its own folder: output/1.1-Integers/
            ep.video, ep.output_dir = v, ep.path / "output" / f"{v['number']}-{slug}"
            ep.prefix = f"{ep.name.split('-', 1)[-1]}-{v['number']}"
            ep.make_args += f" V={v['number']}"
            return v
    die(f'video "{number}" not found in {ep.name}/episode.toml. Videos: '
        + (", ".join(v["number"] for v in videos) or "none"))


def main_video_path(ep, quality, final, name=None):
    return ep.output_dir / "video" / f"{name or ep.name}_{QUALITY[quality]}{'' if final else '_preview'}.mp4"


def up_to_date(target, ep, voice_dir=None):
    """True if target is newer than every scene, shared module and voice file. For one of the
    [[videos]], only its own scenes and lines count: working on the next video (or adding its map to
    a helper module) must not re-render an approved one. `make main V=` always renders again."""
    if not target.exists():
        return False
    voice_dir = voice_dir or ep.voice_dir
    if ep.video:
        own = select_scenes(ep, ep.video["scenes"])
        files = [f for _, f, _, _ in own]
        wavs = [p for _, _, _, ls in own for fid, _ in ls if (p := voice_dir / f"{fid}.wav").exists()]
    else:
        files, wavs = ep.scenes_dir.glob("*.py"), voice_dir.glob("*.wav")
    sources = [*files, *wavs,
               *(p for p in COMMON.glob("*.py") if p.name != "publish_scenes.py")]
    return all(p.stat().st_mtime <= target.stat().st_mtime for p in sources)


def build_main(ep, scenes, quality, fallback, args, partial=False, reuse=False, name=None):
    """Render the scenes, join them, add room tone. Returns (video path, scene clips).

    The joined scenes are kept as a hidden raw file next to the video, so changing only
    the room tone (common/roomtone.mp3, ROOMTONE, ROOMTONE_DB) remixes without re-rendering."""
    import music
    import roomtone
    src = VoiceSource(ep, args.voice, args.model).prepare()
    voice = src.key(scenes)
    final = fallback == "error" and not partial
    out = main_video_path(ep, quality, final, name)
    raw = out.with_name(f".{out.stem}.raw.mp4")
    stamp = out.with_name(f".{out.stem}.roomtone")
    clips = [ep.media_dir / "videos" / f.stem / QUALITY[quality] / f"{c}.mp4"
             for _, f, classes, _ in scenes for c in classes]
    key = roomtone.key(src.dir) + music.key(ep.video)
    # the clips must have the same voice too: captions and shorts take their timing from them
    clip_keys = [src.key([s]) for s in scenes for _ in s[2]]
    have_clips = all(c.exists() and made_with(c) == k for c, k in zip(clips, clip_keys))
    if reuse and have_clips and up_to_date(out, ep, src.dir) and made_with(out) == voice and stamp.exists() \
            and stamp.read_text() == key:
        print(f"Main video is up to date: {out.relative_to(ROOT)}")
        return out, clips
    reuse_raw = reuse and have_clips and up_to_date(raw, ep, src.dir) and made_with(raw) == voice
    if fallback == "error" and not reuse_raw:
        require_voice(ep, scenes, src)
    before = made_with(out).split(":")[0]
    if final and out.exists() and before in VOICE_NAMES and before != src.mode:
        print(f"\n{out.relative_to(ROOT)} was made with VOICE={before} ({VOICE_NAMES[before]}).\n"
              f"This will replace it with a VOICE={src.mode} video ({VOICE_NAMES[src.mode]}).")
        confirm("Replace it?", args, "Replacing a final video made with another voice")
    started = time.time()
    if reuse_raw:
        print("Scenes unchanged, only redoing the room tone and the music")
    else:
        if reuse and have_clips and all(up_to_date(c, ep, src.dir) for c in clips):
            print("Scenes unchanged, joining the clips that are already rendered")
        else:
            clips = render(ep, scenes, quality, fallback, src)
        out.parent.mkdir(parents=True, exist_ok=True)
        voice_stamp(raw).write_text("unfinished")
        lst = out.parent / ".concat.txt"
        lst.write_text("".join(f"file '{c.resolve().as_posix()}'\n" for c in clips))
        r = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "concat",
                            "-safe", "0", "-i", str(lst), "-c:v", "copy",
                            # audio re-encoded as one stream: copying AAC across the joins
                            # can leave a small tick at every scene boundary
                            "-c:a", "aac", "-b:a", "192k", str(raw)])
        lst.unlink()
        if r.returncode != 0:
            die("joining the scenes failed")
        voice_stamp(raw).write_text(voice)
    voice_stamp(out).write_text("unfinished")
    print(roomtone.apply(raw, out, src.dir))
    if music.mode(ep.video):
        print(music.apply(out, music.mode(ep.video)))
    stamp.write_text(key)
    voice_stamp(out).write_text(voice)
    print(f"\nVideo: {out.relative_to(ROOT)}  ({fmt_s(probe_duration(out))} long, "
          f"done in {fmt_s(time.time() - started)})")
    return out, clips


def open_file(path):
    opener = "xdg-open" if sys.platform.startswith("linux") else "open"
    if shutil.which(opener):
        subprocess.Popen([opener, str(path)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def cmd_render(args):
    ep = pick_episode(args)
    video = pick_video(ep, args.video) if args.video else {}
    scenes = select_scenes(ep, video.get("scenes") or args.scenes)
    out, _ = build_main(ep, scenes, args.quality, args.fallback, args,
                        partial=bool(args.scenes) and not video, name=video.get("name"))
    if args.open:
        open_file(out)


def cmd_tidy(args):
    """Delete drafts from output/: previews, raw copies and voice tests. Final videos, maps, shorts,
    thumbnails and posts stay."""
    ep = pick_episode(args)
    old = [p for p in ep.output_dir.rglob("*") if p.is_file() and (
        "_preview" in p.name or p.name.endswith((".raw.mp4", ".raw.voice")) or p.parent.name == "voice-test")]
    for p in sorted(old):
        print(f"  deleted {p.relative_to(ep.output_dir)}")
        p.unlink()
    if (ep.output_dir / "voice-test").is_dir() and not any((ep.output_dir / "voice-test").iterdir()):
        (ep.output_dir / "voice-test").rmdir()
    print(f"{len(old)} draft file(s) deleted.")


def cmd_map(args):
    """The students' revision map of one video, as a 3840x2160 PNG."""
    ep = pick_episode(args)
    pick_video(ep, args.video)
    out = make_map(ep)
    if args.open:
        open_file(out)


def make_map(ep):
    video = ep.video
    if not video.get("map"):
        die(f'video {video["number"]} has no map yet (map = "..." in episode.toml)')
    env = dict(os.environ)
    env["PYTHONPATH"] = os.pathsep.join(filter(None, [str(COMMON), env.get("PYTHONPATH")]))
    if subprocess.run(["manim", "render", "-s", "-qk", "--media_dir", str(ep.media_dir), "-o", video["map"],
                       "scenes/maps.py", video["map"]], cwd=ep.path, env=env).returncode != 0:
        die("rendering the map failed (see above)")
    out = ep.output_dir / f"{ep.prefix}-map.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(ep.media_dir / "images" / "maps" / f"{video['map']}.png", out)
    print(f"Map: {out.relative_to(ROOT)}")
    return out


def cmd_schedule(args):
    """Add one video, its shorts and its posts to the publishing calendar."""
    import calendar_plan
    ep = pick_episode(args)
    pick_video(ep, args.video)
    calendar_plan.schedule(ep, args.start)
    print()
    cmd_reminders(args)


def cmd_reminders(args):
    """publishing/reminders/<topic>.ics: what to do by hand in YouTube Studio, day by day."""
    import reminders
    reminders.write(pick_episode(args))


def cmd_publish(args):
    """Main video (re-rendered only if something changed) + captions, shorts, thumbnails, posts."""
    import publish
    ep = pick_episode(args)
    video = pick_video(ep, args.video) if args.video else {}
    scenes = select_scenes(ep, video.get("scenes"))
    steps = args.only.split(",") if args.only else ["captions", "shorts", "thumbs", "posts"]
    bad = [s for s in steps if s not in ("captions", "shorts", "thumbs", "posts")]
    if bad:
        die(f"unknown step {bad[0]} (use captions, shorts, thumbs, posts)")
    started = time.time()
    main, clips = build_main(ep, scenes, args.quality, args.fallback, args, reuse=True, name=video.get("name"))
    if video.get("map") and not (ep.output_dir / f"{ep.prefix}-map.png").exists():
        make_map(ep)
    publish.publish(ep, scenes, main, clips, probe_duration, steps, voice=made_with(main).split(":")[0])
    print(f"\nDone in {fmt_s(time.time() - started)}. Next: {(ep.output_dir / 'PUBLISH.md').relative_to(ROOT)}")
    if args.open:
        open_file(ep.output_dir)


def cmd_check(args):
    ok = True
    def line(name, good, hint=""):
        nonlocal ok
        ok &= good or hint.startswith("optional")
        print(f"  {'OK ' if good else '-- '} {name:<20} {'' if good else hint}")
    print("Tools:")
    for tool, hint in [("ffmpeg", "sudo apt install ffmpeg"), ("ffprobe", "comes with ffmpeg"),
                       ("manim", "pip install manim"), ("latex", "sudo apt install texlive-full "
                        "(or texlive-latex-extra)"), ("dvisvgm", "comes with TeX Live")]:
        line(tool, shutil.which(tool) is not None, hint)
    rt = COMMON / "roomtone.mp3"
    line("room tone", rt.exists(), "optional: record ~10 s of your silent room -> common/roomtone.mp3")
    for mod, hint in [("manim_voiceover", "pip install 'manim-voiceover[gtts]'"),
                      ("numpy", "pip install numpy (breath removal)")]:
        try:
            __import__(mod)
            line(mod, True)
        except Exception:
            line(mod, False, hint)
    import elevenlabs as el
    try:
        have_key = bool(el.load_key())
    except (el.TTSError, OSError):
        have_key = False
    line("ElevenLabs key", have_key, f"optional: {el.KEY_NAME} in .env, only for make tts")
    for s in all_series():
        cfg = s.config.get("voice", {})
        mode = cfg.get("default", "me")
        line(f"voice {s.alias}", mode in VOICE_NAMES, 'default in [voice] must be me, ai or mix')
        if "voice_id" in cfg or mode in ("ai", "mix"):
            try:
                el.settings(cfg)
            except el.TTSError as e:
                line(f"ElevenLabs {s.alias}", False, str(e))
    df = shutil.which("deep-filter") or shutil.which("deepFilter") or \
        (Path.home() / ".cache/clean_voice/deep-filter").exists()
    line("deep-filter", bool(df), "optional: best denoiser (else RNNoise is used)")
    print("\nAll required tools are installed." if ok else "\nInstall the missing tools above.")


def cmd_clean(args):
    ep = pick_episode(args)
    if ep.media_dir.exists():
        shutil.rmtree(ep.media_dir)
        print(f"Deleted {ep.media_dir.relative_to(ROOT)}/ (renders + caches). "
              f"voice/, voice-ai/ and output/ were kept.")
    else:
        print("Nothing to clean.")


# ======================================================================= CLI
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    def with_series(p):
        p.add_argument("--series", default=os.environ.get("SERIES") or None,
                       help="series folder or alias (default: default_series in channel.toml)")
        return p

    def with_voice(p):
        p.add_argument("--voice", default=None, help="me, ai or mix (default: [voice] in series.toml)")
        return with_model(p)

    def with_model(p):
        p.add_argument("--model", default=None,
                       help="ElevenLabs model (default: tts_model in series.toml)")
        return p

    def with_yes(p):
        p.add_argument("--yes", action="store_true", help="don't ask for confirmation")
        return p

    def with_ep(p):
        p.add_argument("ep", nargs="?", default=os.environ.get("EP") or None,
                       help="episode: 1, 01, ep01 or folder name (default: newest)")
        return with_series(p)

    with_series(sub.add_parser("list")).set_defaults(fn=cmd_list)
    p = with_series(sub.add_parser("new"))
    p.add_argument("number")
    p.add_argument("title")
    p.set_defaults(fn=cmd_new)
    with_ep(sub.add_parser("script")).set_defaults(fn=cmd_script)
    p = with_ep(sub.add_parser("plan"))
    p.add_argument("--all", action="store_true", help="also list lines with no recording")
    p.set_defaults(fn=cmd_plan)

    p = with_voice(with_ep(sub.add_parser("voice")))
    p.add_argument("--auto", action="store_true",
                   help="run before another command: do nothing when its voice is ai")
    p.add_argument("--force", action="store_true", help="clean every recording again")
    p.add_argument("--speed", type=float, default=1.2)
    p.add_argument("--engine", default="auto", choices=["auto", "deepfilter", "rnnoise", "fft", "none"])
    p.add_argument("--lufs", type=float, default=-16.0)
    p.add_argument("--trim", action="store_true")
    p.add_argument("--keep-breaths", action="store_true")
    p.add_argument("--profile", default="auto",
                   help="noise profile: auto (common/roomtone.*), 0 (off) or a file")
    p.add_argument("--reduce", type=float, default=12.0, help="noise profile reduction in dB")
    p.add_argument("--sensitivity", type=float, default=1.5,
                   help="noise profile sensitivity (higher removes more)")
    p.set_defaults(fn=cmd_voice)

    with_voice(with_ep(sub.add_parser("status"))).set_defaults(fn=cmd_status)

    p = with_model(with_yes(with_ep(sub.add_parser("tts"))))
    p.add_argument("-s", "--scenes", default=None, help="only these scenes: 1,2")
    p.add_argument("--lines", default=None, help="only these lines: s1_01,s1_05 (s1_1 works too)")
    p.add_argument("--dry", action="store_true", help="only show the plan")
    p.add_argument("--force", action="store_true", help="generate the selected lines again")
    p.set_defaults(fn=cmd_tts)

    for name, fn, fb in (("scene", cmd_scene, "silent"), ("render", cmd_render, "silent")):
        p = with_yes(with_voice(with_ep(sub.add_parser(name))))
        p.add_argument("-s", "--scenes", default=None, help="0  |  Hook  |  0,2,5")
        p.add_argument("-q", "--quality", default="l", choices=list(QUALITY))
        p.add_argument("--fallback", default=fb, choices=["silent", "gtts", "error"],
                       help="voice for lines not recorded yet (error = refuse)")
        p.add_argument("--open", action="store_true", help="play the result when done")
        p.add_argument("--video", default=None, help="one of the [[videos]] of episode.toml: 1.0")
        p.set_defaults(fn=fn)

    with_ep(sub.add_parser("tidy")).set_defaults(fn=cmd_tidy)

    p = with_ep(sub.add_parser("map"))
    p.add_argument("--video", required=True, help="one of the [[videos]] of episode.toml: 1.0")
    p.add_argument("--open", action="store_true", help="show the picture when done")
    p.set_defaults(fn=cmd_map)

    p = with_ep(sub.add_parser("reminders"))
    p.set_defaults(fn=cmd_reminders)

    p = with_ep(sub.add_parser("schedule"))
    p.add_argument("--video", required=True, help="one of the [[videos]] of episode.toml: 1.0")
    p.add_argument("--start", default=None, help="earliest day, 2027-01-03 (default: after the last planned video)")
    p.set_defaults(fn=cmd_schedule)

    p = with_yes(with_voice(with_ep(sub.add_parser("publish"))))
    p.add_argument("--video", default=None, help="one of the [[videos]] of episode.toml: 1.0")
    p.add_argument("--only", default=None, help="captions,shorts,thumbs,posts (default: all)")
    p.add_argument("-q", "--quality", default="h", choices=list(QUALITY))
    p.add_argument("--fallback", default="error", choices=["silent", "gtts", "error"])
    p.add_argument("--open", action="store_true", help="open the output folder when done")
    p.set_defaults(fn=cmd_publish)

    sub.add_parser("check").set_defaults(fn=cmd_check)
    with_ep(sub.add_parser("clean")).set_defaults(fn=cmd_clean)

    args = ap.parse_args()
    args.fn(args)


if __name__ == "__main__":
    main()
