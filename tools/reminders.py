"""
reminders.py - one calendar file per topic (playlist): publishing/reminders/01-Arithmetic.ics

What Farouk must still do by hand in YouTube Studio once a video is public: end screens, info cards,
"Related video" of the shorts. One event per publishing day, 30 minutes after the last video of that day.
Called by `make schedule`, or alone with `make reminders SERIES=engmath EP=01`.

An extra task for one video goes in its [[videos]] block:   todo = ["Check that ..."]
"""
import re
import tomllib
from datetime import datetime, timedelta, timezone
from pathlib import Path

from calendar_plan import ROOT, load


def _tasks(ep, videos, when):
    """{day: [(video number, task), ...]} for the videos that are in the publishing plan."""
    days = {}

    def add(number, task):
        days.setdefault(when[number].date(), []).append((number, task))
    for k, v in enumerate(videos):
        n = v["number"]
        if n not in when:
            continue
        for task in v.get("todo", []):
            add(n, task)
        if k and videos[k - 1]["number"] in when:
            add(n, f"End screen of {videos[k - 1]['number']}: add video {n}")
        out = next(iter((ep.path / "output").glob(f"{n}-*")), None)
        shorts = len(list(out.glob("shorts/*.mp4"))) if out else 0
        if shorts:
            add(n, f"Short{'s' * (shorts > 1)} of {n}: Related video = {n}")
        page = out / "posts" / "youtube.md" if out else None
        cards = re.findall(r"^\| (\d+:\d+(?::\d+)?) \| (\S+) .*\| (.+?) \|$", page.read_text(encoding="utf-8"), re.M) \
            if v.get("cards") and page.exists() else []
        for clock, target, teaser in cards:            # both videos must be public
            if target in when:
                add(max((n, target), key=when.get), f"Video {n}: info card to {target} at {clock} ({teaser})")
    return days


def _event(uid, start, title, tasks, stamp):
    esc = lambda s: s.replace("\\", "\\\\").replace(",", "\\,").replace(";", "\\;").replace("\n", "\\n")
    utc = lambda t: t.astimezone(timezone.utc).strftime("%Y%m%dT%H%M%SZ")      # plan times are this computer's
    text = "In YouTube Studio:\n" + "\n".join(f"- {t}" for t in tasks)
    return ["BEGIN:VEVENT", f"UID:{uid}", f"DTSTAMP:{utc(stamp)}", f"SEQUENCE:{int(stamp.timestamp()) // 60 - 29000000}",
            f"DTSTART:{utc(start)}", f"DTEND:{utc(start + timedelta(minutes=15))}", f"SUMMARY:{esc(title)}",
            f"DESCRIPTION:{esc(text)}", "BEGIN:VALARM", "ACTION:DISPLAY", f"DESCRIPTION:{esc(title)}", "TRIGGER:PT0M",
            "END:VALARM", "END:VEVENT"]


def _fold(line):
    """Lines of an .ics file have at most 75 bytes."""
    out, cur = [], ""
    for ch in line:
        if len((cur + ch).encode()) > 74:
            out.append(cur)
            cur = " "
        cur += ch
    return out + [cur]


def write(ep):
    videos = tomllib.loads((ep.path / "episode.toml").read_text(encoding="utf-8")).get("videos", [])
    alias = ep.series.alias
    when = {i["video"][len(alias) + 1:]: datetime.fromisoformat(i["when"]) for i in load()
            if i["kind"] == "video" and i["video"].startswith(alias + "-")}
    when = {v["number"]: when[v["number"]] for v in videos if v["number"] in when}
    days = _tasks(ep, videos, when)
    path = ROOT / "publishing" / "reminders" / f"{ep.name}.ics"
    topic, stamp = ep.name.split("-", 1)[-1].replace("-", " "), datetime.now().astimezone()
    lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Manim-Videos//reminders//EN", f"X-WR-CALNAME:{topic} videos"]
    print(f"Reminders for {topic}:")
    for day in sorted(days):
        numbers = [n for n in when if when[n].date() == day]
        start = max(when[n] for n in numbers) + timedelta(minutes=30)
        # the first video of the day keeps the same id, so importing again can update the event
        lines += _event(f"{alias}-{numbers[0]}@manim-videos", start, f"YouTube: finish {topic} {' and '.join(numbers)}",
                        [t for _, t in days[day]], stamp)
        print(f"\n  {start:%a %d %b %Y, %H:%M}  finish {' and '.join(numbers)}")
        print("\n".join(f"    - {t}" for _, t in days[day]))
    text = "\r\n".join(x for l in lines + ["END:VCALENDAR"] for x in _fold(l)) + "\r\n"
    same = lambda s: re.sub(r"(DTSTAMP|SEQUENCE):.*", "", s)
    if not path.exists() or same(path.read_bytes().decode()) != same(text):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(text.encode())
        print("\nChanged, import it again:", path)
    else:
        print("\nNothing new:", path)
