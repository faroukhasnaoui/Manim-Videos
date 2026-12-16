#!/usr/bin/env python3
"""
studio.py - one tool for the whole episode workflow. Normally you call it through `make`
(see `make help`), but it works on its own too:

    python3 tools/studio.py <command> [episode] [options]

Commands
    list                      episodes found in this folder
    new <NN> <Name>           create a new episode folder (e.g. new 02 Valid-Parentheses)
    script  [EP]              write <episode>/recording_script.md from the scene code
    plan    [EP]              show which recording becomes which voice line (changes nothing)
    voice   [EP]              clean new/changed recordings -> <episode>/voice/sX_YY.wav
    status  [EP]              recorded / missing lines and their lengths
    scene   [EP] -s S         render one or more scenes (S = number, class name, or 0,2,5)
    render  [EP]              render every scene and join them into one video
    publish [EP]              main video + captions, shorts, thumbnails, posts (--only ...)
    check                     check that ffmpeg, manim, LaTeX, ... are installed
    clean   [EP]              delete rendered media of an episode (keeps voice + output)

EP can be 1, 01, ep01 or the folder name; without it the newest episode is used.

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


# ======================================================================= episodes
class Episode:
    def __init__(self, path):
        self.path = Path(path)
        self.name = self.path.name
        m = re.match(r"ep(\d+)", self.name, re.I)
        self.number = int(m.group(1)) if m else 0
        self.scenes_dir = self.path / "scenes"
        self.record_dir = self.path / "record"
        self.voice_dir = self.path / "voice"
        self.media_dir = self.path / "media"
        self.output_dir = self.path / "output"
        self.manifest_path = self.voice_dir / ".manifest.json"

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


def all_episodes():
    eps = [Episode(p) for p in ROOT.iterdir()
           if p.is_dir() and re.match(r"ep\d+", p.name, re.I) and (p / "scenes").is_dir()]
    return sorted(eps, key=lambda e: (e.number, e.name))


def resolve_episode(ref):
    eps = all_episodes()
    if not eps:
        die(f"no episodes in {ROOT}. Create one with:  make new N=02 NAME=My-Problem")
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
    die(f'episode "{ref}" not found. Episodes: {", ".join(e.name for e in eps)}')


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
    for e in all_episodes():
        sc = e.scenes()
        n_lines = sum(len(s[3]) for s in sc)
        n_done = sum(1 for fid, _, _ in e.voice_lines() if (e.voice_dir / f"{fid}.wav").exists())
        print(f"  {e.name:<32} {len(sc)} scenes, {n_done}/{n_lines} lines recorded")


def cmd_new(args):
    num = int(re.sub(r"\D", "", args.number) or 0)
    if not num:
        die("give the episode number, e.g.  make new N=02 NAME=Valid-Parentheses")
    name = re.sub(r"[^A-Za-z0-9_-]+", "-", args.title).strip("-") or "Untitled"
    path = ROOT / f"Ep{num:02d}-{name}"
    if path.exists():
        die(f"{path.name} already exists")
    for d in ("scenes", "record", "voice"):
        (path / d).mkdir(parents=True)
    (path / "scenes" / "scene0_hook.py").write_text(f'''"""
Episode {num} - {name.replace("-", " ")} | Scene 0: Hook

Render from the project root (Manim-Videos/):
    make scene EP={num:02d} S=0          # quick preview, 480p
    make scene EP={num:02d} S=0 Q=h      # final quality, 1080p60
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
    (path / "episode.toml").write_text(f'''# Titles, shorts, thumbnail and post texts for this episode (see Ep01 for a full example)

[episode]
title         = "{pretty}"
leetcode      = 0
leetcode_url  = ""
difficulty    = ""
math_topic    = ""
youtube_title = "{pretty} | LeetCode the weird way #{num}"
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
    print(f"Next: write scenes in {path.name}/scenes/, then  make script EP={num:02d}")


def cmd_script(args, ep=None, quiet=False):
    ep = ep or resolve_episode(args.ep)
    scenes = ep.scenes()
    total = sum(len(s[3]) for s in scenes)
    out = [f"# {ep.name.replace('-', ' ')} · Recording script", "",
           f"**{total} lines in total.** One line = one recording, in this order.",
           "Leave about 0.2 s of silence at the start and end of each take.",
           "Put the files in `record/`, then run `make voice EP=%02d`." % ep.number, ""]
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
    ep = resolve_episode(args.ep)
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
    ep = ep or resolve_episode(args.ep)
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
              f"(see {ep.name}/recording_script.md)")


def cmd_status(args):
    ep = resolve_episode(args.ep)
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


def render(ep, scenes, quality, fallback, open_player=False):
    env = dict(os.environ)
    env["PYTHONPATH"] = os.pathsep.join(filter(None, [str(COMMON), env.get("PYTHONPATH")]))
    env["VOICE_DIR"] = str(ep.voice_dir)
    env["VOICE_FALLBACK"] = fallback
    clips = []
    for num, f, classes, _ in scenes:
        for cls in classes:
            print(f"\n=== Scene {num}: {cls} ({f.name}) · {QUALITY[quality]} ===", flush=True)
            cmd = ["manim", "render", f"-q{quality}", "--media_dir", str(ep.media_dir),
                   str(f.relative_to(ep.path)), cls]
            if open_player:
                cmd.insert(2, "-p")
            if subprocess.run(cmd, cwd=ep.path, env=env).returncode != 0:
                die(f"rendering {cls} failed (see above)")
            clip = ep.media_dir / "videos" / f.stem / QUALITY[quality] / f"{cls}.mp4"
            if not clip.exists():
                die(f"expected output not found: {clip}")
            clips.append(clip)
    return clips


def require_voice(ep, scenes):
    need = [fid for _, _, _, lines in scenes for fid, _ in lines
            if not (ep.voice_dir / f"{fid}.wav").exists()]
    if need:
        die(f"{len(need)} line(s) have no recording yet: {', '.join(need[:12])}"
            f"{' ...' if len(need) > 12 else ''}\n"
            f"Record them (or render a preview: make preview), then: make voice")


def cmd_scene(args):
    ep = resolve_episode(args.ep)
    if not args.scenes:
        die("which scene? e.g.  make scene S=0   (numbers, class names, or 0,2,5)")
    scenes = select_scenes(ep, args.scenes)
    if args.fallback == "error":
        require_voice(ep, scenes)
    clips = render(ep, scenes, args.quality, args.fallback, open_player=args.open)
    print("\nDone:")
    for c in clips:
        print(f"  {c.relative_to(ROOT)}  ({fmt_s(probe_duration(c))})")


def main_video_path(ep, quality, final):
    return ep.output_dir / "video" / f"{ep.name}_{QUALITY[quality]}{'' if final else '_preview'}.mp4"


def up_to_date(target, ep):
    """True if target is newer than every scene, shared module and voice file."""
    if not target.exists():
        return False
    sources = [*ep.scenes_dir.glob("*.py"), *ep.voice_dir.glob("*.wav"),
               *(p for p in COMMON.glob("*.py") if p.name != "publish_scenes.py")]
    return all(p.stat().st_mtime <= target.stat().st_mtime for p in sources)


def build_main(ep, scenes, quality, fallback, partial=False, reuse=False):
    """Render the scenes, join them, add room tone. Returns (video path, scene clips).

    The joined scenes are kept as a hidden raw file next to the video, so changing only
    the room tone (common/roomtone.mp3, ROOMTONE, ROOMTONE_DB) remixes without re-rendering."""
    import roomtone
    final = fallback == "error" and not partial
    out = main_video_path(ep, quality, final)
    raw = out.with_name(f".{out.stem}.raw.mp4")
    stamp = out.with_name(f".{out.stem}.roomtone")
    clips = [ep.media_dir / "videos" / f.stem / QUALITY[quality] / f"{c}.mp4"
             for _, f, classes, _ in scenes for c in classes]
    key = roomtone.key(ep.voice_dir)
    have_clips = all(c.exists() for c in clips)
    if reuse and have_clips and up_to_date(out, ep) and stamp.exists() \
            and stamp.read_text() == key:
        print(f"Main video is up to date: {out.relative_to(ROOT)}")
        return out, clips
    started = time.time()
    if reuse and have_clips and up_to_date(raw, ep):
        print("Scenes unchanged, only redoing the room tone")
    else:
        if fallback == "error":
            require_voice(ep, scenes)
        clips = render(ep, scenes, quality, fallback)
        out.parent.mkdir(parents=True, exist_ok=True)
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
    print(roomtone.apply(raw, out, ep.voice_dir))
    stamp.write_text(key)
    print(f"\nVideo: {out.relative_to(ROOT)}  ({fmt_s(probe_duration(out))} long, "
          f"done in {fmt_s(time.time() - started)})")
    return out, clips


def open_file(path):
    opener = "xdg-open" if sys.platform.startswith("linux") else "open"
    if shutil.which(opener):
        subprocess.Popen([opener, str(path)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def cmd_render(args):
    ep = resolve_episode(args.ep)
    scenes = select_scenes(ep, args.scenes)
    out, _ = build_main(ep, scenes, args.quality, args.fallback, partial=bool(args.scenes))
    if args.open:
        open_file(out)


def cmd_publish(args):
    """Main video (re-rendered only if something changed) + captions, shorts, thumbnails, posts."""
    import publish
    ep = resolve_episode(args.ep)
    scenes = ep.scenes()
    steps = args.only.split(",") if args.only else ["captions", "shorts", "thumbs", "posts"]
    bad = [s for s in steps if s not in ("captions", "shorts", "thumbs", "posts")]
    if bad:
        die(f"unknown step {bad[0]} (use captions, shorts, thumbs, posts)")
    started = time.time()
    main, clips = build_main(ep, scenes, args.quality, args.fallback, reuse=True)
    publish.publish(ep, scenes, main, clips, probe_duration, steps)
    print(f"\nDone in {fmt_s(time.time() - started)}. Next: {ep.name}/output/PUBLISH.md")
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
    df = shutil.which("deep-filter") or shutil.which("deepFilter") or \
        (Path.home() / ".cache/clean_voice/deep-filter").exists()
    line("deep-filter", bool(df), "optional: best denoiser (else RNNoise is used)")
    print("\nAll required tools are installed." if ok else "\nInstall the missing tools above.")


def cmd_clean(args):
    ep = resolve_episode(args.ep)
    if ep.media_dir.exists():
        shutil.rmtree(ep.media_dir)
        print(f"Deleted {ep.media_dir.relative_to(ROOT)}/ (renders + caches). "
              f"voice/ and output/ were kept.")
    else:
        print("Nothing to clean.")


# ======================================================================= CLI
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    def with_ep(p):
        p.add_argument("ep", nargs="?", default=os.environ.get("EP") or None,
                       help="episode: 1, 01, ep01 or folder name (default: newest)")
        return p

    sub.add_parser("list").set_defaults(fn=cmd_list)
    p = sub.add_parser("new")
    p.add_argument("number")
    p.add_argument("title")
    p.set_defaults(fn=cmd_new)
    with_ep(sub.add_parser("script")).set_defaults(fn=cmd_script)
    p = with_ep(sub.add_parser("plan"))
    p.add_argument("--all", action="store_true", help="also list lines with no recording")
    p.set_defaults(fn=cmd_plan)

    p = with_ep(sub.add_parser("voice"))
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

    with_ep(sub.add_parser("status")).set_defaults(fn=cmd_status)

    for name, fn, fb in (("scene", cmd_scene, "silent"), ("render", cmd_render, "silent")):
        p = with_ep(sub.add_parser(name))
        p.add_argument("-s", "--scenes", default=None, help="0  |  Hook  |  0,2,5")
        p.add_argument("-q", "--quality", default="l", choices=list(QUALITY))
        p.add_argument("--fallback", default=fb, choices=["silent", "gtts", "error"],
                       help="voice for lines not recorded yet (error = refuse)")
        p.add_argument("--open", action="store_true", help="play the result when done")
        p.set_defaults(fn=fn)

    p = with_ep(sub.add_parser("publish"))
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
