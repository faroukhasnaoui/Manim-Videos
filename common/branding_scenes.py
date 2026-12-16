"""
Channel artwork drawn with Manim, in the channel colours.

    make branding            -> branding/youtube_banner_2048x1152.png

YouTube banner rules: 2048x1152, but phones only show the middle 1235x338 ("safe area")
and desktops a 2048x423 strip. So name + tagline sit in the safe area, and the math/code
decoration fills the parts only bigger screens show.
"""
import os

from manim import *

from style import *

FONT = os.environ.get("BRAND_FONT", "Inter")          # sudo apt install fonts-inter
MONO_FONT = os.environ.get("BRAND_MONO", "DejaVu Sans Mono")
NAME = os.environ.get("BRAND_NAME", "Farouk Hasnaoui")
TAGLINE = os.environ.get("BRAND_TAGLINE", "Math for Engineers & Software Developers")
ROLE = os.environ.get("BRAND_ROLE", "Software & cloud engineer")
WEBSITE = os.environ.get("BRAND_WEBSITE", "faroukhasnaoui.tech")

config.frame_height = 8.0
config.frame_width = 8.0 * config.pixel_width / config.pixel_height


def px(n):
    return n * config.frame_height / config.pixel_height


def T(text, size, color=WHITE, weight=NORMAL, font=None):
    return Text(text, font=font or FONT, font_size=size, color=color, weight=weight)


class YouTubeBanner(Scene):
    def construct(self):
        self.camera.background_color = BG
        W, H = config.frame_width, config.frame_height
        safe_w, safe_h = px(1235), px(338)            # visible on every device
        strip_h = px(423)                             # visible on desktop

        # ---- faint dot grid over the whole canvas (TV view) -----------------
        dots = VGroup(*[Dot([x, y, 0], radius=0.012, color=MUTED, fill_opacity=0.35)
                        for x in np.arange(-W / 2 + 0.25, W / 2, 0.5)
                        for y in np.arange(-H / 2 + 0.25, H / 2, 0.5)])
        self.add(dots)

        # ---- TV-only decoration: formulas above and below the strip ---------
        faint = [
            (r"e^{i\pi} + 1 = 0", [-5.0, 2.9]), (r"\sum_{k=0}^{n-1} x^{a_k}", [-1.2, 3.2]),
            (r"O(n \log n)", [3.2, 2.8]), (r"\hat f(\omega)=\int f(t)\,e^{-i\omega t}\,dt", [0.9, 2.15]),
            (r"\binom{n}{2} = \frac{n(n-1)}{2}", [-4.4, -2.5]), (r"\omega_n^k = e^{2\pi i k/n}", [-0.6, -3.1]),
            (r"\lim_{n\to\infty}\left(1+\tfrac{1}{n}\right)^n", [2.4, -2.6]),
            (r"\begin{bmatrix}1&1\\1&0\end{bmatrix}^n", [5.9, 2.6]),
        ]
        for tex, (x, y) in faint:
            self.add(MathTex(tex, color=NUM_COLOR, font_size=40).set_opacity(0.16).move_to([x, y, 0]))

        # ---- desktop strip, left: linear algebra + optimisation ------------
        left_edge, right_edge = -W / 2 + 0.35, W / 2 - 0.35
        side_w = (W - safe_w) / 2 - 0.55                # room between canvas edge and safe area

        def soften(group, k=0.6):                     # dim without filling outlines
            for m in group.family_members_with_points():
                m.set_stroke(opacity=k * (m.get_stroke_opacity() or 1))
                if m.get_fill_opacity() > 0:
                    m.set_fill(opacity=k * m.get_fill_opacity())
            return group

        axb = MathTex(r"\begin{bmatrix}2&1\\1&3\end{bmatrix}\begin{bmatrix}x\\y\end{bmatrix}"
                      r"=\begin{bmatrix}5\\10\end{bmatrix}", font_size=40, color=WHITE)
        grad = MathTex(r"x_{k+1}=x_k-\eta\,\nabla f(x_k)", font_size=40, color=TARGET_COLOR)
        left = VGroup(axb, grad).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        left.scale_to_fit_width(side_w)
        soften(left)
        if left.height > strip_h - 0.2:
            left.scale_to_fit_height(strip_h - 0.2)
        left.move_to([left_edge + left.width / 2, 0, 0])

        # ---- desktop strip, right: the code; FFT roots of unity in the TV area -
        right = VGroup(*[T(l, 26, c, font=MONO_FONT) for l, c in [
            ("import numpy as np", WHITE),
            ("x = np.linalg.solve(A, b)", MUTED),
            ("X = np.fft.fft(signal)", MUTED),
            ("p = np.mean(samples > t)", GOOD)]]).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
        right.scale_to_fit_width(side_w)
        if right.height > strip_h - 0.3:
            right.scale_to_fit_height(strip_h - 0.3)
        soften(right, 0.7)
        right.move_to([right_edge - right.width / 2, 0, 0])
        circle = Circle(radius=0.75, color=NUM_COLOR, stroke_width=3, fill_opacity=0)
        roots = VGroup(*[Dot(circle.point_at_angle(TAU * k / 8), radius=0.07,
                             color=TARGET_COLOR if k == 0 else NUM_COLOR) for k in range(8)])
        fft = soften(VGroup(circle, roots), 0.35).move_to([W / 2 - 1.6, -H / 2 + 1.25, 0])
        self.add(fft)
        self.add(left, right)

        # ---- safe area: who you are (seen on every device) -------------------
        name = T(NAME, 96, WHITE, weight=BOLD)
        tag = T(TAGLINE, 44, NUM_COLOR, weight=MEDIUM)
        sub = VGroup(T(ROLE, 32, TARGET_COLOR, weight=MEDIUM), T("·", 32, MUTED),
                     T(WEBSITE, 32, MUTED)).arrange(RIGHT, buff=0.18)
        accent = Line(LEFT, RIGHT, color=TARGET_COLOR, stroke_width=5).set_length(name.width * 0.18)
        block = VGroup(accent, name, tag, sub).arrange(DOWN, buff=0.16)
        block.scale_to_fit_height(min(block.height, safe_h * 0.82))      # margin inside safe area
        if block.width > safe_w * 0.82:
            block.scale_to_fit_width(safe_w * 0.82)
        self.add(block)

        if os.environ.get("BRAND_GUIDES"):            # show the safe areas while designing
            self.add(Rectangle(width=safe_w, height=safe_h, color=ACCENT, stroke_width=2),
                     Rectangle(width=W, height=strip_h, color=GOOD, stroke_width=2))


# ============================================================================ logo
def monogram(size=1.0):
    """f(h): Farouk Hasnaoui written as a function call - math and code at once."""
    f = MathTex(r"f", color=NUM_COLOR)
    lp, rp = MathTex(r"(", color=WHITE), MathTex(r")", color=WHITE)
    h = MathTex(r"h", color=TARGET_COLOR)
    mark = VGroup(f, lp, h, rp).arrange(RIGHT, buff=0.06)
    mark.scale_to_fit_height(size)
    return mark


class Logo(Scene):
    """Square logo / avatar on the channel background (render with -r 800,800)."""
    def construct(self):
        self.camera.background_color = BG
        W = config.frame_width
        ring = RoundedRectangle(corner_radius=W * 0.18, width=W * 0.9, height=W * 0.9,
                                color=NUM_COLOR, stroke_width=10)
        self.add(ring, monogram(W * 0.36).move_to(ORIGIN))


class Watermark(Scene):
    """Round badge on a transparent background for the YouTube watermark (-t -r 600,600)."""
    def construct(self):
        W = config.frame_width
        badge = Circle(radius=W * 0.47, color=NUM_COLOR, stroke_width=14,
                       fill_color=BG, fill_opacity=1)
        self.add(badge, monogram(W * 0.40).move_to(ORIGIN))


# ============================================================================ other banners
BANNERS = {
    # LinkedIn is about the engineer; X and Facebook carry the channel.
    "linkedin": dict(title="Backend & Cloud Engineer",
                     line="AWS Certified Solutions Architect · Python · Node.js · Go",
                     art="architecture", align="right"),
    "x": dict(title="Math for Engineers & Software Developers",
              line="Software & cloud engineer", art="math", align="right"),
    "facebook": dict(title="Math for Engineers & Software Developers",
                     line="Software & cloud engineer", art="math", align="center"),
}


def architecture_art():
    """Client -> API -> DB with a queue: a quiet system diagram."""
    def box(label, w=1.5):
        r = RoundedRectangle(corner_radius=0.12, width=w, height=0.62, color=NUM_COLOR,
                             stroke_width=3, fill_opacity=0)
        return VGroup(r, T(label, 24, WHITE, font=MONO_FONT).move_to(r))
    client, api, db, queue = box("client"), box("api"), box("postgres", 1.8), box("queue")
    VGroup(client, api, db).arrange(RIGHT, buff=0.7)
    queue.next_to(api, DOWN, buff=0.6)
    arrows = VGroup(Arrow(client.get_right(), api.get_left(), buff=0.08, color=MUTED, stroke_width=3),
                    Arrow(api.get_right(), db.get_left(), buff=0.08, color=MUTED, stroke_width=3),
                    Arrow(api.get_bottom(), queue.get_top(), buff=0.08, color=TARGET_COLOR, stroke_width=3))
    return VGroup(client, api, db, queue, arrows)


def math_art():
    return VGroup(
        MathTex(r"\hat f(\omega)=\int f(t)\,e^{-i\omega t}\,dt", font_size=40, color=NUM_COLOR),
        MathTex(r"x_{k+1}=x_k-\eta\,\nabla f(x_k)", font_size=40, color=TARGET_COLOR),
        MathTex(r"P(A\mid B)=\frac{P(B\mid A)\,P(A)}{P(B)}", font_size=40, color=WHITE),
    ).arrange(DOWN, buff=0.35, aligned_edge=LEFT)


def dim(group, k):
    for m in group.family_members_with_points():
        m.set_stroke(opacity=k * (m.get_stroke_opacity() or 1))
        if m.get_fill_opacity() > 0:
            m.set_fill(opacity=k * m.get_fill_opacity())
    return group


class SocialBanner(Scene):
    """LinkedIn 1584x396, X 1500x500, Facebook 1640x624 (BANNER=linkedin|x|facebook).
    The profile photo covers the bottom-left on LinkedIn and X, so the text sits right."""
    def construct(self):
        self.camera.background_color = BG
        spec = BANNERS[os.environ.get("BANNER", "linkedin")]
        W, H = config.frame_width, config.frame_height
        self.add(VGroup(*[Dot([x, y, 0], radius=0.014, color=MUTED, fill_opacity=0.3)
                          for x in np.arange(-W / 2 + 0.25, W / 2, 0.5)
                          for y in np.arange(-H / 2 + 0.25, H / 2, 0.5)]))

        name = T(NAME, 96, WHITE, weight=BOLD)
        title = T(spec["title"], 46, NUM_COLOR, weight=MEDIUM)
        line = T(spec["line"], 30, TARGET_COLOR, weight=MEDIUM)
        web = T(WEBSITE, 30, MUTED)
        align = LEFT if spec["align"] == "right" else ORIGIN
        block = VGroup(name, title, VGroup(line, T("·", 30, MUTED), web).arrange(RIGHT, buff=0.16))
        block.arrange(DOWN, buff=0.22, aligned_edge=align)
        accent = Line(LEFT, RIGHT, color=TARGET_COLOR, stroke_width=6).set_length(name.width * 0.16)
        accent.next_to(block, UP, buff=0.2, aligned_edge=align)
        block = VGroup(accent, block)

        art = architecture_art() if spec["art"] == "architecture" else math_art()
        if spec["align"] == "right":
            block.scale_to_fit_width(min(block.width, W * 0.52))
            if block.height > H * 0.72:
                block.scale_to_fit_height(H * 0.72)
            block.to_edge(RIGHT, buff=W * 0.06).shift(UP * H * 0.04)
            art.scale_to_fit_width(W * 0.30)
            if art.height > H * 0.5:
                art.scale_to_fit_height(H * 0.5)
            art.move_to([-W / 2 + W * 0.06 + art.width / 2, H / 2 - H * 0.1 - art.height / 2, 0])
        else:
            block.scale_to_fit_width(min(block.width, W * 0.46))
            block.move_to(UP * H * 0.04)
            art.scale_to_fit_height(H * 0.5)
            if art.width > W * 0.17:
                art.scale_to_fit_width(W * 0.17)
            art.move_to([-W / 2 + W * 0.05 + art.width / 2, H * 0.04, 0])
            twin = MathTex(r"e^{i\pi}+1=0", font_size=60, color=NUM_COLOR)
            twin.scale_to_fit_width(art.width * 0.7).move_to([W / 2 - W * 0.05 - art.width * 0.35, H * 0.04, 0])
            self.add(dim(twin, 0.4))
        self.add(dim(art, 0.4), block)
