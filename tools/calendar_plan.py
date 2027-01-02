"""
calendar_plan.py - the publishing calendar. Called by `make schedule` (studio.py).

publishing/plan.json   every planned post of every series (the tool's memory)
publishing/PLAN.md     the same, day by day, with the file and the text of each post. Tick [x] what
                       is published: the ticks are kept.

A new video is planned after the last planned video, so nothing is ever published twice on one day.
Days and times are in [publishing] in channel.toml, in the time of this computer.
"""
import json
import re
import sys
import tomllib
from datetime import date, datetime, time, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLAN, PAGE = ROOT / "publishing" / "plan.json", ROOT / "publishing" / "PLAN.md"
DAYS = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]
DEFAULTS = {"video_slots": {"sunday": "10:00", "wednesday": "16:00"}, "short": "18:00", "tiktok": "19:00",
            "reels": "20:00", "linkedin": "09:00", "map": "12:00"}


def load():
    items = json.loads(PLAN.read_text(encoding="utf-8")) if PLAN.exists() else []
    if PAGE.exists():                                   # keep what was ticked by hand
        ticked = dict((i, x.lower() == "x") for x, i in
                      re.findall(r"^- \[([ xX])\].*<!-- (\S+) -->$", PAGE.read_text(encoding="utf-8"), re.M))
        for it in items:
            it["done"] = ticked.get(it["id"], it["done"])
    return items


def settings():
    ch = tomllib.loads((ROOT / "channel.toml").read_text(encoding="utf-8"))
    return {**DEFAULTS, **ch.get("publishing", {})}


def next_slot(items, cfg, first):
    """The first free day and hour for a new video: a video day, after the last planned video."""
    days = [i["when"][:10] for i in items if i["kind"] == "video"]
    slots = {DAYS.index(d): t for d, t in cfg["video_slots"].items()}
    d = max([first] + [date.fromisoformat(x) + timedelta(days=1) for x in days])
    while d.weekday() not in slots:
        d += timedelta(days=1)
    return datetime.combine(d, time.fromisoformat(slots[d.weekday()]))


def save(items):
    PLAN.parent.mkdir(exist_ok=True)
    PLAN.write_text(json.dumps(items, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    write_page(items)


def schedule(ep, start=None):
    cfg = settings()
    v, key = ep.video, f"{ep.series.alias}-{ep.video['number']}"
    out = ep.output_dir
    main = next(iter(sorted(out.glob("video/*_1080p60.mp4"))), None)
    if not main or not (out / "posts").is_dir():
        sys.exit(f"\nError: nothing to plan yet. First run: make video {ep.make_args}")
    everything = load()
    if any(i["video"] == key and i["done"] for i in everything):
        sys.exit(f"\nError: {v['number']} is already partly published, so its dates stay as they are.")
    items = [i for i in everything if i["video"] != key]                 # planning again replaces it
    day_of = lambda kind: {i["when"][:10] for i in items if i["kind"] == kind}
    first = date.today() + timedelta(days=1)
    if start:
        first = max(first, date.fromisoformat(start))
    at = lambda d, hhmm, plus=0: (datetime.combine(d, time.fromisoformat(hhmm)) + timedelta(minutes=plus)
                                  ).isoformat(timespec="minutes")

    def free(d, kind, days=range(7)):
        """The first day from d on without a post of this kind."""
        while str(d) in day_of(kind) or d.weekday() not in days:
            d += timedelta(days=1)
        return d

    # ---- the day of the video: after the last planned one, or together with it
    mains = sorted((i for i in items if i["kind"] == "video"), key=lambda i: i["when"])
    partner = next((i for i in mains if i["video"] == f"{ep.series.alias}-{v.get('same_day_as')}"), None)
    if partner:
        when = (datetime.fromisoformat(partner["when"]) + timedelta(minutes=30)).isoformat(timespec="minutes")
        d = date.fromisoformat(when[:10])
    else:
        when = next_slot(items, cfg, first).isoformat(timespec="minutes")
        d = date.fromisoformat(when[:10])

    rel = lambda p: p.relative_to(ROOT).as_posix()
    name, posts = f"{v['number']} {v['title']}", rel(out / "posts")

    def add(kind, when, where, what, files, text):
        items.append({"id": f"{key}-{kind}-{sum(i['video'] == key for i in items)}", "video": key, "kind": kind,
                      "when": when, "where": where, "what": what, "files": files, "text": text, "done": False})

    hour = when[11:]
    add("video", when, "YouTube", f"Video {name}",
        [rel(main), rel(out / "thumbnails/youtube_1280x720.png"), rel(main.with_suffix(".srt"))], f"{posts}/youtube.md")
    add("page", at(d, hour, 60), "Facebook", f"Page post for {name}",
        [rel(out / "thumbnails/youtube_1280x720.png")], f"{posts}/facebook.md (page post)")
    add("linkedin", at(free(d + timedelta(days=1), "linkedin", range(5)), cfg["linkedin"]), "LinkedIn",
        f"Post for {name}", [rel(p) for p in sorted(out.glob("shorts/*-short1-*.mp4"))]
        or [rel(out / "thumbnails/youtube_1280x720.png")], f"{posts}/linkedin.md")
    for p in out.glob("*-map.png"):
        add("map", at(free(d + timedelta(days=1), "map"), cfg["map"]), "Instagram + Facebook", f"Revision map of {name}",
            [rel(p)], f"{posts}/instagram.md (map post)")
    # ---- one short a day, from the day after the video
    shorts = sorted(out.glob("shorts/*.mp4"), key=lambda p: int(re.search(r"-short(\d+)-", p.name)[1]))
    sd = d
    for k, p in enumerate(shorts, 1):
        sd = free(sd + timedelta(days=1), "short")
        what = f"Short {k} of {name}: {p.stem.split('-short')[1].split('-', 1)[1].replace('-', ' ')}"
        add("short", at(sd, cfg["short"]), "YouTube Shorts + X", what, [rel(p)], f"{posts}/youtube.md (Short {k}) and x.md (Post {k})")
        add("tiktok", at(sd, cfg["tiktok"]), "TikTok", what, [rel(p), rel(out / "thumbnails/tiktok_1080x1920.png")], f"{posts}/tiktok.md (Short {k})")
        add("reels", at(sd, cfg["reels"]), "Instagram + Facebook Reels", what, [rel(p), rel(out / "thumbnails/vertical_1080x1920.png")],
            f"{posts}/instagram.md and facebook.md (Short {k})")

    items.sort(key=lambda i: i["when"])
    save(items)
    print(f"{name}: video on {when.replace('T', ' at ')}, last short on {sd}.\nCalendar: {rel(PAGE)}")


def write_page(items):
    mains = [i for i in items if i["kind"] == "video"]
    last = date.fromisoformat(items[-1]["when"][:10])
    out = [f"""# Publishing plan

Made by `make schedule`. Tick `[x]` what is published: your ticks are kept when new videos are added.
All times are your computer's local time.

- **Last video planned:** {mains[-1]['what'][6:]}, {datetime.fromisoformat(mains[-1]['when']):%A %d %B %Y}
- **Last post planned:** {last:%A %d %B %Y}
- **Still to publish:** {sum(not i['done'] for i in items)} of {len(items)} posts

## Why this order

1. **Two videos a week, always on the same days.** People and YouTube learn when to expect you.
2. **One short a day, never at the same hour as a video.** Each short brings people to its full video for
   days after it comes out.
3. **A new series starts with two videos on the same day,** so the introduction has a next video to click.
4. **LinkedIn on weekday mornings,** with the short uploaded directly, not only a link.
5. **After 4 weeks, look at YouTube Studio → Audience → "When your viewers are on YouTube"** and change the
   hours in `[publishing]` in `channel.toml`. Your own numbers are better than any general advice.

## For every video

1. Upload it to YouTube early, with visibility **Schedule** and the date below. Add the thumbnail, the subtitles
   (.srt) and the playlists.
2. Copy its link into `youtube_url` in `episode.toml` and run `make posts` for that video, so every post has the link.
3. Add an end screen with the next video and the playlist, and pin a comment with a question and the map link.
4. For each short, set **Related video** to its full video.
5. Answer comments in the first hour.

## Calendar"""]
    day = None
    for i in items:
        t = datetime.fromisoformat(i["when"])
        if t.date() != day:
            day = t.date()
            out.append(f"\n### {t:%A %d %B %Y}\n")
        out.append(f"- [{'x' if i['done'] else ' '}] **{t:%H:%M} · {i['where']}** · {i['what']} <!-- {i['id']} -->")
        out += [f"  - file: `{f}`" for f in i["files"]] + [f"  - text: `{i['text']}`"]
    PAGE.write_text("\n".join(out) + "\n", encoding="utf-8")
