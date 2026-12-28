"""
publish.py - everything after the main video: captions, vertical shorts, thumbnails and the
text for every platform. Called by studio.py (`make video`, `make shorts`, ...).

Reads channel.toml (root), <series>/series.toml and <episode>/episode.toml. Writes into <episode>/output/:

    video/       Ep01-Two-Sum_1080p60.mp4 + .srt captions (upload both to YouTube)
    shorts/      Ep01-short1-hook.mp4 ...  1080x1920, burned-in captions, title + handle
    thumbnails/  youtube_1280x720.png  vertical_1080x1920.png  square_1080x1080.png
                 portrait_1080x1350.png
    posts/       youtube.md  tiktok.md  instagram.md  facebook.md  linkedin.md  x.md
    PUBLISH.md   checklist: which file goes where
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COMMON = ROOT / "common"
SHORT_W, SHORT_H = 1080, 1920
VIDEO_TOP = 520                      # where the 16:9 video starts in a short (pixels)
THUMBS = {"youtube": (1280, 720), "vertical": (1080, 1920), "tiktok": (1080, 1920),
          "square": (1080, 1080), "portrait": (1080, 1350)}
SAFE = {"tiktok": 0.72}   # share of the height that stays visible (TikTok grid shows the middle 3:4)


# ============================================================================ config
def load_config(ep):
    def read(p):
        if not p.exists():
            return {}
        with open(p, "rb") as f:
            try:
                return tomllib.load(f)
            except tomllib.TOMLDecodeError as e:
                sys.exit(f"\nError in {p.relative_to(ROOT)}: {e}")
    ch, epc = read(ROOT / "channel.toml"), read(ep.path / "episode.toml")
    series = {"name": "", "hashtags": [], "linkedin_intro": "", "instagram_cta": "", "maps_url": "",
              **read(ep.path.parent / "series.toml")}
    channel = {"name": "", "handle": "", "tagline": "", "website": "", "font": "",
               **ch.get("channel", {}), "series": series["name"]}
    e = epc.get("episode", {})
    title = e.get("title") or re.sub(r"^(ep)?\d+-?", "", ep.name, flags=re.I).replace("-", " ")
    episode = {"title": title, "youtube_title": e.get("youtube_title") or title,
               "hook": "", "summary": "", "key_points": [], "leetcode": None,
               "leetcode_url": "", "difficulty": "", "math_topic": "", "code_url": "",
               "youtube_url": "", "playlist_url": "", "hashtags": [], "tags": [],
               "chapter": "", "section": "", "book_refs": [], "prerequisites": [], **e}
    episode["summary"] = " ".join(episode["summary"].split())
    v = ep.video          # one of the [[videos]]: its own texts replace those of the folder
    if v:
        topic = ep.name.split("-", 1)[-1].replace("-", " ")
        episode.update({"youtube_url": "", "youtube_title": v["title"], "hook": "", "summary": "", "key_points": [],
                        **{k: x for k, x in v.items() if k in episode},
                        "title": f"{topic} {v['number']}, {v['title']}"})
        episode["summary"] = " ".join(episode["summary"].split())
    episode["map_url"] = f"{series['maps_url']}#{v['number']}" if v.get("map") and series.get("maps_url") else ""
    tags = []
    own, always = list(episode["hashtags"]), list(series["hashtags"])
    for t in own[:1] + always + own[1:]:          # e.g. #twosum #leetcode #math ... first
        t = re.sub(r"[^\w]", "", t.lstrip("#"))
        if t and t.lower() not in [x.lower() for x in tags]:
            tags.append(t)
    thumb = {"title": title.upper(), "subtitle": "", "formula": "", "badge": "",
             "frame": None, **epc.get("thumbnail", {}), **v.get("thumbnail", {})}
    own_scenes = tuple(f"s{n.strip()}_" for n in str(v.get("scenes", "")).split(","))
    shorts = [s for s in epc.get("shorts", []) if not v or s.get("from", "").startswith(own_scenes)]
    return {"channel": channel, "series": series, "links": ch.get("links", {}), "episode": episode,
            "hashtags": tags, "chapters": {str(k): v for k, v in epc.get("chapters", {}).items()},
            "line_chapters": v.get("chapters", {}),
            "cards": [{**c, **{k: w.get(k, "") for k in ("title", "youtube_url")}} for c in v.get("cards", [])
                      for w in epc.get("videos", []) if w["number"] == c["video"]], "thumbnail": thumb, "shorts": shorts, "number": ep.number}


# ============================================================================ timeline
def parse_srt(path):
    out = []
    if not path.exists():
        return out
    for block in re.split(r"\n\s*\n", path.read_text(encoding="utf-8").strip()):
        lines = block.strip().splitlines()
        m = next((re.match(r"(\S+) --> (\S+)", l) for l in lines if "-->" in l), None)
        if not m:
            continue
        i = next(k for k, l in enumerate(lines) if "-->" in l)
        out.append((srt_time(m.group(1)), srt_time(m.group(2)), " ".join(lines[i + 1:]).strip()))
    return out


def srt_time(s):
    h, m, rest = s.replace(",", ".").split(":")
    return int(h) * 3600 + int(m) * 60 + float(rest)


def fmt_srt(t):
    ms = int(round(t * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def norm(t):
    return re.sub(r"[^a-z0-9]", "", t.lower())


def build_timeline(scenes, clips, probe):
    """Place every voice line on the main video's clock.
    Returns (entries, scene_spans, total). entries: dicts start/end/text/fid/scene."""
    entries, spans, offset = [], [], 0.0
    clip_iter = iter(clips)
    for num, f, classes, lines in scenes:
        for cls in classes:
            clip = next(clip_iter)
            dur = probe(clip)
            subs = parse_srt(clip.with_suffix(".srt"))
            # manim-voiceover splits long lines into several subtitles, so walk both lists:
            # each voice line takes subtitles until their text adds up to the line's text
            k = 0
            for fid, ltxt in (lines if len(classes) == 1 else []):
                target, acc = norm(ltxt), ""
                while k < len(subs):
                    nxt = acc + norm(subs[k][2])
                    if acc and not target.startswith(nxt):
                        break
                    a, b, text = subs[k]
                    entries.append({"start": offset + a, "end": offset + b, "text": text,
                                    "fid": fid, "scene": num})
                    acc, k = nxt, k + 1
                    if acc == target or not target.startswith(acc):
                        break
            for a, b, text in subs[k:]:                    # anything not matched
                entries.append({"start": offset + a, "end": offset + b, "text": text,
                                "fid": None, "scene": num})
            spans.append((num, f, offset, dur))
            offset += dur
    # "H C F" and "L C M" are written with spaces only for the AI voice. A subtitle can end in the
    # middle of the letters: then all of them go to the first one.
    for a, b in zip(entries, entries[1:]):
        for word in ("H C F", "L C M"):
            for cut in (word[:1], word[:3]):
                rest = word[len(cut) + 1:]
                if re.search(rf"\b{cut}$", a["text"]) and re.match(rf"{rest}\b", b["text"]):
                    a["text"], b["text"] = f"{a['text']} {rest}", b["text"][len(rest):].lstrip()
                    if b["text"][:1] in (",", "."):
                        a["text"], b["text"] = a["text"] + b["text"][0], b["text"][1:].lstrip()
    entries = [e for e in entries if e["text"]]
    for e in entries:
        e["text"] = re.sub(r"\bH C F\b", "HCF", re.sub(r"\bL C M\b", "LCM", e["text"]))
    return entries, spans, offset


def write_srt(entries, path):
    path.write_text("".join(f"{i}\n{fmt_srt(e['start'])} --> {fmt_srt(e['end'])}\n{e['text']}\n\n"
                            for i, e in enumerate(entries, 1)), encoding="utf-8")


def line_span(entries, fid):
    """(start, end) of a voice line, across all of its subtitle pieces."""
    hits = [e for e in entries if e["fid"] == fid]
    return (hits[0]["start"], hits[-1]["end"]) if hits else None


def write_transcript(entries, path):
    """The narration as plain text, one paragraph per subject change (a pause of 1 s or more)."""
    out, last = [[]], None
    for e in entries:
        if last is not None and e["start"] - last > 1.0 and out[-1]:
            out.append([])
        out[-1].append(e["text"])
        last = e["end"]
    path.write_text("\n\n".join(" ".join(p) for p in out) + "\n", encoding="utf-8")


def fmt_clock(t):
    m, s = divmod(int(t), 60)
    h, m = divmod(m, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"


# ============================================================================ manim stills
def render_still(scene, cfg, size, out_png, ep, transparent=False):
    """Render one still from common/publish_scenes.py at size=(w, h) into out_png."""
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        (tmp / "cfg.json").write_text(json.dumps(cfg), encoding="utf-8")
        env = dict(os.environ, PUBLISH_CFG=str(tmp / "cfg.json"),
                   PYTHONPATH=os.pathsep.join(filter(None, [str(COMMON), os.environ.get("PYTHONPATH")])))
        cmd = ["manim", "render", "-s", "-r", f"{size[0]},{size[1]}", "--media_dir", str(tmp / "m"),
               "--disable_caching", "-v", "WARNING", str(COMMON / "publish_scenes.py"), scene]
        if transparent:
            cmd.insert(3, "-t")
        r = subprocess.run(cmd, env=env, cwd=ep.path, capture_output=True, text=True)
        pngs = sorted((tmp / "m").rglob("*.png"), key=lambda p: p.stat().st_mtime)
        if r.returncode != 0 or not pngs:
            sys.exit(f"\nError: rendering {scene} {size} failed:\n{(r.stderr or r.stdout)[-2500:]}")
        out_png.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(pngs[-1], out_png)


# ============================================================================ shorts
def ass_time(t):
    cs = int(round(max(0, t) * 100))
    h, cs = divmod(cs, 360000)
    m, cs = divmod(cs, 6000)
    s, cs = divmod(cs, 100)
    return f"{h}:{m:02d}:{s:02d}.{cs:02d}"


def caption_chunks(text, start, end, max_chars=30):
    """Split a sentence into short phone-size pieces, timed by their length."""
    words, chunks, cur = text.split(), [], ""
    for w in words:
        if cur and len(cur) + 1 + len(w) > max_chars:
            chunks.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    if cur:
        chunks.append(cur)
    total = sum(len(c) for c in chunks) or 1
    t, out = start, []
    for c in chunks:
        d = (end - start) * len(c) / total
        out.append((t, t + d, c))
        t += d
    return out


def write_ass(entries, t0, t1, path, top, font):
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {SHORT_W}
PlayResY: {SHORT_H}
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,{font or 'Sans'},64,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,5,2,8,70,70,{top},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ev = []
    for e in entries:
        if e["end"] <= t0 or e["start"] >= t1:
            continue
        for a, b, c in caption_chunks(e["text"], e["start"], e["end"]):
            a, b = max(a, t0) - t0, min(b, t1) - t0
            if b - a > 0.05:
                c = c.replace("{", "(").replace("}", ")")
                ev.append(f"Dialogue: 0,{ass_time(a)},{ass_time(b)},Cap,,0,0,0,,{c}")
    path.write_text(head + "\n".join(ev) + "\n", encoding="utf-8")


def make_shorts(ep, cfg, main, clips, entries, total, probe):
    import music
    how = music.mode(ep.video)      # the main video has music: take the voice from the scene clips instead
    shorts = cfg["shorts"]
    out_dir = ep.output_dir / "shorts"
    if not shorts:
        print("  shorts: none defined in episode.toml ([[shorts]] sections)")
        return []
    out_dir.mkdir(parents=True, exist_ok=True)
    info = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                           "stream=width,height,r_frame_rate", "-of", "json", str(main)],
                          capture_output=True, text=True)
    st = json.loads(info.stdout)["streams"][0]
    iw, ih = st["width"], st["height"]
    fps = st["r_frame_rate"]
    made = []
    for k, s in enumerate(shorts, 1):
        name = re.sub(r"[^\w-]+", "-", s.get("name", f"short{k}")).strip("-")
        a, b = line_span(entries, s.get("from")), line_span(entries, s.get("to"))
        if not a or not b:
            print(f"  ! short '{name}': line {s.get('from') if not a else s.get('to')} "
                  f"not found in the video, skipped")
            continue
        t0, t1 = max(0.0, a[0] - 0.3), min(total, b[1] + 0.7)
        if t1 - t0 < 3:
            print(f"  ! short '{name}': only {t1 - t0:.1f} s long, skipped (check from/to)")
            continue
        zoom = max(1.0, min(1.6, float(s.get("zoom", 1.0))))
        crop_w = int(iw / zoom) // 2 * 2
        vh = int(round(SHORT_W * ih / crop_w / 2)) * 2
        top, bottom = VIDEO_TOP, VIDEO_TOP + vh
        dur = t1 - t0
        out = out_dir / f"{ep.prefix}-short{k}-{name}.mp4"
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            render_still("ShortOverlay", {
                "title": s.get("title", cfg["episode"]["title"]),
                "series": cfg["channel"]["series"], "handle": cfg["channel"]["handle"],
                "cta": s.get("cta", "Full video on YouTube"), "font": cfg["channel"]["font"],
                "video_top": top, "video_bottom": bottom}, (SHORT_W, SHORT_H),
                tmp / "overlay.png", ep, transparent=True)
            write_ass(entries, t0, t1, tmp / "captions.ass", bottom + 60, cfg["channel"]["font"])
            fc = (f"[0:v]crop={crop_w}:{ih},scale={SHORT_W}:{vh},setsar=1[v];"
                  f"color=c=0x0E1117:s={SHORT_W}x{SHORT_H}:r={fps}[bg];"
                  f"[bg][v]overlay=0:{top}:shortest=1[a];[a][1:v]overlay=0:0[b];"
                  f"[b]ass=captions.ass,fade=t=in:st=0:d=0.25,"
                  f"fade=t=out:st={dur - 0.35:.2f}:d=0.35[out]")
            fades = f"afade=t=in:d=0.15,afade=t=out:st={dur - 0.4:.2f}:d=0.4"
            sound, audio = [], "0:a?"
            if how:
                (tmp / "clips.txt").write_text("".join(f"file '{c.resolve().as_posix()}'\n" for c in clips))
                sound = ["-ss", f"{t0:.3f}", "-to", f"{t1:.3f}", "-f", "concat", "-safe", "0", "-i", "clips.txt"]
                fc += f";[2:a]aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:{dur:.3f},{fades}"
                if how == "lesson":
                    sound += ["-i", str(music.short_bed(dur, tmp / "bed.wav"))]
                    fc += "[voice];[voice][3:a]amix=inputs=2:duration=first:normalize=0"
                fc, audio = fc + "[sound]", "[sound]"
            cmd = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
                   "-ss", f"{t0:.3f}", "-to", f"{t1:.3f}", "-i", str(main.resolve()),
                   "-i", "overlay.png", *sound, "-filter_complex", fc, "-map", "[out]", "-map", audio,
                   *([] if how else ["-af", fades]),
                   "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                   "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(out.resolve())]
            r = subprocess.run(cmd, cwd=tmp, capture_output=True, text=True)
            if r.returncode != 0:
                sys.exit(f"\nError: building short '{name}' failed:\n{r.stderr[-2000:]}")
        d = probe(out)
        note = ("" if d <= 60 else "  (over 60 s: fine for TikTok/YouTube Shorts, "
                                   "Facebook/Instagram may trim at 90 s)" if d <= 90 else
                "  (over 90 s: too long for Reels, shorten from/to)")
        print(f"  short {k}: {out.relative_to(ROOT)}  {d:.0f} s{note}")
        made.append({"file": out, "title": s.get("title", ""), "name": name, "duration": d,
                     "caption": s.get("caption", ""), "from": s.get("from"), "to": s.get("to"), "start": t0})
    return made


# ============================================================================ thumbnails
def make_thumbnails(ep, cfg, main, entries, total):
    th = cfg["thumbnail"]
    out_dir = ep.output_dir / "thumbnails"
    out_dir.mkdir(parents=True, exist_ok=True)
    when = th.get("frame")
    if isinstance(when, str) and line_span(entries, when):
        a, b = line_span(entries, when)
        t = a + 0.7 * (b - a)
    elif isinstance(when, (int, float)):
        t = float(when)
    else:
        t = total * 0.4
    t = max(0.0, min(total - 0.1, t))
    made = []
    with tempfile.TemporaryDirectory() as tmp:
        frame = Path(tmp) / "frame.png"
        subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-ss", f"{t:.2f}",
                        "-i", str(main), "-frames:v", "1", str(frame)], check=True)
        base = {"title": th["title"], "subtitle": th.get("subtitle", ""),
                "formula": th.get("formula", ""), "badge": th.get("badge", ""),
                "channel": cfg["channel"]["name"], "font": cfg["channel"]["font"],
                "frame_png": str(frame) if frame.exists() else ""}
        for name, size in THUMBS.items():
            out = out_dir / f"{name}_{size[0]}x{size[1]}.png"
            render_still("Thumbnail", {**base, "safe": SAFE.get(name, 1.0)}, size, out, ep)
            made.append(out)
            print(f"  thumbnail: {out.relative_to(ROOT)}")
    return made


# ============================================================================ posts
def fill(pattern, fields):
    """Fill {field} in a series.toml pattern. A part in [square brackets] is left out when a
    field inside it is empty."""
    def optional(m):
        used = re.findall(r"{(\w+)}", m.group(1))
        return m.group(1) if all(fields.get(k) for k in used) else ""
    def value(m):
        if m.group(1) not in fields:
            sys.exit(f"\nError in series.toml: unknown field {m.group(0)} in \"{pattern}\"")
        v = fields[m.group(1)]
        return ", ".join(map(str, v)) if isinstance(v, list) else str(v)
    return re.sub(r"{(\w+)}", value, re.sub(r"\[([^\[\]]*)\]", optional, pattern))


def lines(*parts):
    return "\n".join(p for p in parts if p)


def blocks(*parts):
    return "\n\n".join(p for p in parts if p)


MADE_WITH = {   # LinkedIn sentence, by the voice the video was made with
    "me": "I build these videos with Python and Manim, and I record and edit everything with "
          "my built in tools.",
    # never name the voice tool in posts (Farouk's choice)
    "ai": "I build these videos with Python and Manim, and edit them with my built in tools.",
    "mix": "I build these videos with Python and Manim, and edit them with my built in tools."}


def make_posts(ep, cfg, spans, total, shorts, voice="me", entries=()):
    e, ch, links, series = cfg["episode"], cfg["channel"], cfg["links"], cfg["series"]
    tags = cfg["hashtags"]
    hashtags = lambda n: " ".join(f"#{t}" for t in tags[:n])
    yt = e["youtube_url"] or "<YouTube link - paste after uploading>"
    intro = fill(series["linkedin_intro"],
                 {**e, "n": ep.number, "math_topic": e["math_topic"] or "math"})
    as_list = lambda v: [v] if isinstance(v, str) and v else list(v)
    books = "\n".join(f"• {b}" for b in as_list(e["book_refs"]))
    course = lines(f"Chapter: {e['chapter']}" if e["chapter"] else "",
                   f"Section: {e['section']}" if e["section"] else "",
                   f"Prerequisites: {', '.join(as_list(e['prerequisites']))}" if e["prerequisites"] else "",
                   f"Books:\n{books}" if books else "")
    points = "\n".join(f"• {p}" for p in e["key_points"])
    arrows = "\n".join(f"→ {p}" for p in e["key_points"])
    nice = {"youtube": "YouTube", "tiktok": "TikTok", "linkedin": "LinkedIn", "x": "X",
            "github": "GitHub", "instagram": "Instagram", "facebook": "Facebook"}
    socials = "\n".join(f"{nice.get(k, k.title())}: {v}" for k, v in links.items() if v)
    warnings = []

    chapters = []
    for num, f, start, dur in spans:
        name = cfg["chapters"].get(str(num)) or f.stem.split("_", 1)[-1].replace("_", " ").title()
        chapters.append(f"{fmt_clock(start)} {name}")
    if cfg["line_chapters"]:                              # chapters inside one scene: line id -> name
        starts = [(line_span(entries, fid), name) for fid, name in cfg["line_chapters"].items()]
        starts = [(0.0 if i == 0 else span[0], name) for i, (span, name) in enumerate(starts) if span]
        chapters = [f"{fmt_clock(t)} {name}" for t, name in starts]
        ends = [t for t, _ in starts[1:]] + [total]
        if len(starts) < 3 or any(b - a < 10 for (a, _), b in zip(starts, ends)):
            warnings.append("YouTube chapters need 3+ chapters of 10 s or more")
    elif ep.video:
        chapters = []
    elif len(chapters) < 3 or any(d < 10 for *_, d in spans):
        warnings.append("YouTube chapters need 3+ chapters of 10 s or more")

    cards = [(line_span(entries, c["line"]), c) for c in cfg["cards"]]     # links that pop up in the video
    cards = "".join(f"\n| {fmt_clock(a + (b - a) * c.get('at', 0))} | {c['video']} {c['title']} | {c['youtube_url'] or 'not uploaded yet'} "
                    f"| {c['teaser']} |" for (a, b), c in cards)
    if cards:
        cards = ("\n## Info cards (YouTube Studio → the video → Editor → Info cards → Video)\n\nThe other video must be public "
                 "first.\n\n| Time | Video | Link | Teaser text |\n|---|---|---|---|" + cards + "\n")
    say = lambda s: s.get("caption") or e["hook"]          # each short can have its own caption
    get_map = f"Free revision map: {e['map_url']}" if e["map_url"] else ""

    out_dir = ep.output_dir / "posts"
    out_dir.mkdir(parents=True, exist_ok=True)

    def write(name, text):
        if ep.video:                                       # this video has its own folder
            text = text.replace("`output/", "`")
        (out_dir / name).write_text(text.strip() + "\n", encoding="utf-8")

    # ---- YouTube
    desc = "\n\n".join(filter(None, [
        e["hook"], e["summary"],
        f"Free revision map of this video (PNG): {e['map_url']}" if e["map_url"] else "",
        f"All the videos of this course: {e['playlist_url']}" if e["playlist_url"] else "",
        f"In this video:\n{points}" if points else "",
        "Chapters:\n" + "\n".join(chapters) if chapters else "",
        course,
        "\n".join(filter(None, [f"Problem: {e['leetcode_url']}" if e["leetcode_url"] else "",
                                f"Code: {e['code_url']}" if e["code_url"] else "",
                                f"Website: {ch['website']}" if ch["website"] else ""])),
        f"{ch['name']}: {ch['tagline']}\nSeries: {ch['series']}" if ch["series"] else "",
        f"Follow:\n{socials}" if socials else "",
        hashtags(5)]))
    tag_line = ", ".join(e["tags"])
    if len(e["youtube_title"]) > 100:
        warnings.append(f"YouTube title is {len(e['youtube_title'])} characters (max 100)")
    if len(desc) > 5000:
        warnings.append("YouTube description is over 5000 characters")
    if len(tag_line) > 500:
        warnings.append(f"YouTube tags are {len(tag_line)} characters (max 500)")
    yt_shorts = ""
    for k, s in enumerate(shorts, 1):
        t = f"{s['title']} #shorts"
        yt_shorts += (f"\n\n### Short {k}: {s['file'].name}\n\n**Title** ({len(t)}/100)\n\n{t}\n\n"
                      f"**Description**\n\n{blocks(lines(s['title'], say(s), f'Full video: {yt}', get_map), hashtags(4))}")
    write("youtube.md", f"""# YouTube

## Main video: {e['title']}

**Title** ({len(e['youtube_title'])}/100)

{e['youtube_title']}

**Description**

```
{desc}
```

**Tags** ({len(tag_line)}/500)

```
{tag_line}
```

Upload: `output/video/*.mp4`, thumbnail `output/thumbnails/youtube_1280x720.png`,
subtitles `output/video/*.srt` (Subtitles → Upload file → With timing).
Add an end screen pointing to the next episode and the Shorts.
{cards}
## Shorts (upload as Shorts, vertical){yt_shorts}
""")

    # ---- TikTok / Instagram / Facebook (one caption per short)
    def per_short(fmt):
        return "\n\n".join(f"## Short {k}: {s['file'].name} ({s['duration']:.0f} s)\n\n```\n{fmt(s)}\n```"
                           for k, s in enumerate(shorts, 1)) or "_No shorts defined._"

    write("tiktok.md", "# TikTok\n\nCover: `output/thumbnails/tiktok_1080x1920.png` "
          "(everything sits in the middle, so the profile grid doesn't cut it).\n\n" + per_short(lambda s:
          blocks(lines(s["title"] if s.get("caption") else f"{s['title']} 🤯", say(s),
                       f"Full video on YouTube: {ch['handle']}"),
                 f"{hashtags(6)} #fyp")))
    write("instagram.md", "# Instagram (Reels)\n\nCover: `output/thumbnails/vertical_1080x1920.png`; "
          "grid crop: `portrait_1080x1350.png`.\n\n" + per_short(lambda s:
          blocks(s["title"], say(s), "" if s.get("caption") else arrows,
                 lines("Full video on YouTube (link in bio).", series["instagram_cta"]), hashtags(10))) +
          (f"\n\n## Map post (picture)\n\nImage: `{ep.prefix}-map.png`\n\n```\n" +
           blocks(f"{e['title']}: everything on one page.", "Save it for your revision. The full size is free, "
                  f"link in bio.\n{e['map_url']}", hashtags(10)) + "\n```" if e["map_url"] else ""))
    write("facebook.md", "# Facebook (Reels + page post)\n\n" + per_short(lambda s:
          blocks(lines(s["title"], say(s), f"Full video: {yt}", get_map), hashtags(4))) +
          f"\n\n## Page post for the main video\n\n```\n"
          f"{blocks(e['hook'], e['summary'], lines(f'Watch: {yt}', get_map), hashtags(4))}\n```\nImage: `output/thumbnails/youtube_1280x720.png`")

    # ---- LinkedIn (recruiters read this one)
    # key points as ". point" lines (no arrows), no closing question
    dots = "\n".join(f". {k}" for k in e["key_points"])
    li = blocks(e["hook"], intro, dots,
                MADE_WITH[voice],
                lines(f"Full video: {yt}", get_map, f"Code: {e['code_url']}" if e["code_url"] else ""),
                hashtags(5))
    write("linkedin.md", f"# LinkedIn\n\nPost with the short `{shorts[0]['file'].name if shorts else 'video'}` "
          f"uploaded natively (native video gets more reach than a YouTube link), or with "
          f"`output/thumbnails/youtube_1280x720.png`.\n\n```\n{li}\n```")

    # ---- X (280 characters)
    xs = []
    for k, s in enumerate(shorts or [{"title": e["title"]}], 1):
        t = blocks(s["title"], say(s), yt, hashtags(2))
        if len(t) > 280:
            t = f"{s['title']}\n\n{yt}\n\n{hashtags(2)}"
        xs.append(f"## Post {k} ({len(t)}/280)\n\n```\n{t}\n```")
    write("x.md", "# X (Twitter)\n\nAttach the short video of the same number.\n\n" + "\n\n".join(xs))

    for w in warnings:
        print(f"  ! {w}")
    print(f"  posts: {out_dir.relative_to(ROOT)}/ (youtube, tiktok, instagram, facebook, linkedin, x)")
    return chapters


def write_checklist(ep, cfg, main, srt, shorts, thumbs):
    rel = lambda p: p.relative_to(ep.path).as_posix()
    short_list = "\n".join(f"  - [ ] `{rel(s['file'])}` ({s['duration']:.0f} s): {s['title']}"
                           for s in shorts) or "  - (none)"
    text = f"""# {cfg['episode']['title']} · publishing checklist

Texts for every platform are in `output/posts/` (copy and paste).
After uploading to YouTube, put the link in episode.toml (`youtube_url = "..."`) and run
`make posts {ep.make_args}` so every post links to it.

## 1. YouTube (desktop + TV)
- [ ] Video `{rel(main)}`
- [ ] Thumbnail `output/thumbnails/youtube_1280x720.png`
- [ ] Subtitles `{rel(srt)}` (English, with timing); plain text: `{rel(srt.with_name(srt.stem + '_transcript.txt'))}`
- [ ] Title, description, tags, chapters: `output/posts/youtube.md`

## 2. Shorts (phones): YouTube Shorts, TikTok, Instagram Reels, Facebook Reels
{short_list}
  - Cover: `output/thumbnails/vertical_1080x1920.png`
  - Captions: `output/posts/tiktok.md`, `instagram.md`, `facebook.md`, `youtube.md`
  - Spread them out: one short every 1-2 days after the main video

## 3. LinkedIn + X
- [ ] `output/posts/linkedin.md` with short 1 (native upload)
- [ ] `output/posts/x.md`

## Other images
- `output/thumbnails/square_1080x1080.png`: Facebook / LinkedIn / X image posts
- `output/thumbnails/portrait_1080x1350.png`: Instagram feed post
"""
    if ep.video:
        text = text.replace("`output/", "`").replace("episode.toml (", "its [[videos]] block in episode.toml (")
    (ep.output_dir / "PUBLISH.md").write_text(text, encoding="utf-8")
    print(f"  checklist: {(ep.output_dir / 'PUBLISH.md').relative_to(ROOT)}")


# ============================================================================ entry point
def publish(ep, scenes, main, clips, probe, steps=("captions", "shorts", "thumbs", "posts"),
            voice="me"):
    cfg = load_config(ep)
    entries, spans, total = build_timeline(scenes, clips, probe)
    print(f"\nPublishing kit for {ep.video.get('name', ep.name)}:")
    srt = main.with_suffix(".srt")
    write_srt(entries, srt)
    write_transcript(entries, srt.with_name(srt.stem + "_transcript.txt"))
    print(f"  captions + transcript: {srt.relative_to(ROOT)} ({len(entries)} lines)")
    shorts = make_shorts(ep, cfg, main, clips, entries, total, probe) if "shorts" in steps else []
    if "shorts" not in steps:          # posts still need the list of existing shorts
        for k, s in enumerate(cfg["shorts"], 1):
            name = re.sub(r"[^\w-]+", "-", s.get("name", f"short{k}")).strip("-")
            f = ep.output_dir / "shorts" / f"{ep.prefix}-short{k}-{name}.mp4"
            if f.exists():
                shorts.append({"file": f, "title": s.get("title", ""), "name": name,
                               "caption": s.get("caption", ""), "duration": probe(f)})
    thumbs = make_thumbnails(ep, cfg, main, entries, total) if "thumbs" in steps else []
    if "posts" in steps:
        make_posts(ep, cfg, spans, total, shorts, voice, entries)
    write_checklist(ep, cfg, main, srt, shorts, thumbs)
