"""
Still images for publishing, drawn with Manim so they match the videos (same colours,
real LaTeX). tools/publish.py renders them; you don't run this file yourself.

    Thumbnail     YouTube 1280x720, vertical 1080x1920, square 1080x1080, 1080x1350
    ShortOverlay  transparent 1080x1920 layer for a short: title on top, handle at the bottom

Settings come from the JSON file in the PUBLISH_CFG environment variable. The layout adapts
to the resolution manim is called with (-r W,H).
"""
import json
import os

from manim import *

from style import *

CFG = {}
if os.environ.get("PUBLISH_CFG"):
    with open(os.environ["PUBLISH_CFG"], encoding="utf-8") as f:
        CFG = json.load(f)

FONT = CFG.get("font") or ""

# Manim keeps the frame 14.2 units wide by default, which makes text tiny on tall images.
# Keep the height at 8 units instead, whatever the shape (-r W,H) is.
config.frame_height = 8.0
config.frame_width = 8.0 * config.pixel_width / config.pixel_height


def T(text, size, color=WHITE, bold=False):
    kw = {"font": FONT} if FONT else {}
    return Text(text, font_size=size, color=color, weight=BOLD if bold else NORMAL, **kw)


def fit(mob, max_w=None, max_h=None):
    if max_w and mob.width > max_w:
        mob.scale_to_fit_width(max_w)
    if max_h and mob.height > max_h:
        mob.scale_to_fit_height(max_h)
    return mob


def wrap(text, max_chars):
    """Split a title into lines of at most ~max_chars characters (by words)."""
    lines, cur = [], ""
    for word in text.split():
        if cur and len(cur) + 1 + len(word) > max_chars:
            lines.append(cur)
            cur = word
        else:
            cur = f"{cur} {word}".strip()
    return lines + ([cur] if cur else [])


def px(n):
    """pixels -> manim units for the current resolution"""
    return n * config.frame_height / config.pixel_height


def badge(text, size=34):
    label = T(text, size, color=BG, bold=True)
    box = RoundedRectangle(corner_radius=0.12, width=label.width + 0.5, height=label.height + 0.32,
                           fill_color=TARGET_COLOR, fill_opacity=1, stroke_width=0)
    return VGroup(box, label.move_to(box))


def screenshot(path, width):
    img = ImageMobject(path)
    img.scale_to_fit_width(width)
    frame = SurroundingRectangle(img, buff=0, color=NUM_COLOR, stroke_width=6)
    return Group(img, frame)


class Thumbnail(Scene):
    def construct(self):
        self.camera.background_color = BG
        W, H = config.frame_width, config.frame_height
        landscape, portrait = W / H > 1.3, H / W > 1.3
        m = 0.06 * min(W, H) + 0.25                           # margin

        title = VGroup(*[T(l, 140, bold=True)
                         for l in wrap(CFG.get("title", ""), CFG.get("wrap") or (4 if portrait else 12))])
        title.arrange(DOWN, aligned_edge=LEFT if landscape else ORIGIN,
                      buff=0.45 if CFG.get("wrap") else 0.1)
        sub = T(CFG.get("subtitle", ""), 70, TARGET_COLOR, bold=True) if CFG.get("subtitle") else VGroup()
        formula = (MathTex(CFG["formula"], color=NUM_COLOR, font_size=96)
                   if CFG.get("formula") else VGroup())
        tag = badge(CFG["badge"]) if CFG.get("badge") else VGroup()
        chan = T(CFG.get("channel", ""), 30, MUTED)
        shot = screenshot(CFG["frame_png"], 1) if CFG.get("frame_png") else Group()

        if landscape:
            col_w = W * 0.47
            title.scale_to_fit_width(col_w)                     # title as big as the column
            fit(title, None, H * 0.42)
            for mob in (sub, formula):
                fit(mob, col_w)
            left = VGroup(*[m for m in (tag, title, sub, formula) if len(m.submobjects) or m.points.size])
            left.arrange(DOWN, aligned_edge=LEFT, buff=0.35)
            fit(left, col_w, H - 2 * m - 0.6)
            left.to_edge(LEFT, buff=m).shift(UP * 0.25)
            chan.to_corner(DL, buff=m * 0.8)
            self.add(left, chan)
            if len(shot):
                shot.scale_to_fit_width(W * 0.40)
                shot.to_edge(RIGHT, buff=m * 0.8).rotate(-3 * DEGREES)
                self.add(shot)
        else:
            maxw = W - 2 * m
            title.scale_to_fit_width(maxw * 0.92)
            for mob in (sub, formula, tag):
                fit(mob, maxw)
            if len(shot):
                shot.scale_to_fit_width(maxw)
                fit(shot, None, H * (0.30 if portrait else 0.34))
            parts = [p for p in (tag, title, sub, shot, formula, chan)
                     if len(p.submobjects) or getattr(p, "points", None) is not None and p.points.size]
            buff = 0.45 if portrait else 0.25
            stack = Group(*parts).arrange(DOWN, buff=buff)
            # usable height: TikTok's profile grid crops covers to the middle 3:4, so a
            # "tiktok" cover keeps everything inside that band (safe < 1)
            avail = H * CFG.get("safe", 1.0) - 2 * m
            stack.scale(min(maxw / stack.width, avail / stack.height))         # fill the image
            spare = avail - stack.height                                       # spread out the rest
            if spare > 0 and len(parts) > 1:
                stack.arrange(DOWN, buff=buff + spare / (len(parts) - 1) * 0.6)
            stack.move_to(ORIGIN)
            self.add(stack)


class ShortOverlay(Scene):
    """Transparent layer: series + title above the video area, handle + call to action below
    the captions. The video area is passed in pixels (video_top / video_bottom)."""
    def construct(self):
        W, H = config.frame_width, config.frame_height
        top_px, bottom_px = CFG.get("video_top", 560), CFG.get("video_bottom", 1170)
        y = lambda p: H / 2 - px(p)                                  # pixel row -> y

        series = T(CFG.get("series", ""), 34, MUTED, bold=True)
        title = VGroup(*[T(l, 76, bold=True) for l in wrap(CFG.get("title", ""), 18)])
        title.arrange(DOWN, buff=0.12)
        head = VGroup(series, title).arrange(DOWN, buff=0.3)
        fit(head, W - px(120), px(top_px - 140))
        head.move_to([0, y((top_px + 60) / 2), 0])

        handle = T(CFG.get("handle", ""), 40, WHITE, bold=True)
        cta = T(CFG.get("cta", "Full video on YouTube"), 32, TARGET_COLOR)
        foot = VGroup(handle, cta).arrange(DOWN, buff=0.18)
        fit(foot, W - px(160))
        foot.move_to([0, y(config.pixel_height - 150), 0])

        line = Line([-W / 2 + px(80), 0, 0], [W / 2 - px(80), 0, 0], color=NUM_COLOR,
                    stroke_width=4).move_to([0, y(top_px - 30), 0])
        self.add(head, foot, line)
