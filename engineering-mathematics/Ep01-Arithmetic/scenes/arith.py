"""Shared drawing helpers for Episode 1 (Arithmetic): the mind map, questions, number lines.

Not a scene file: imported by the scene*.py files next to it.
"""
from manim import *

from style import *

CARD = "#161B22"
PURPLE, ORANGE = "#C77DFF", "#FF9F6E"

# section name, colour, key rule (shown on the map when the section is finished)
SECTIONS = [
    ("Integers", TARGET_COLOR, r"(\;) \;\to\; \times \div \;\to\; + \,-"),
    ("Factors and primes", NUM_COLOR, r"60 = 2^2 \cdot 3 \cdot 5"),
    ("Fractions", GOOD, r"\tfrac{a}{b} \div \tfrac{c}{d} = \tfrac{a}{b} \cdot \tfrac{d}{c}"),
    ("Decimals", ACCENT, r"0.2727\ldots = \tfrac{3}{11}"),
    ("Powers and roots", PURPLE, r"a^m \cdot a^n = a^{m+n}"),
    ("Standard form", ORANGE, r"4.7 \times 10^{-4}"),
    ("Number systems", NUM_COLOR, r"1011_2 = 11_{10}"),
]


def even(texts, width):
    """Shrink all texts by the same factor, so the widest one fits and they keep one size."""
    f = min(1, width / max(t.width for t in texts))
    for t in texts:
        t.scale(f)
    return texts


def node(text, color, width, height=0.8, font_size=28):
    """A rounded box with its text inside. node[0] = box, node[1] = text."""
    box = RoundedRectangle(width=width, height=height, corner_radius=0.18, stroke_color=color,
                           stroke_width=3, fill_color=CARD, fill_opacity=1).set_z_index(1)
    label = text if isinstance(text, Mobject) else Text(text, font_size=font_size, weight=BOLD)
    if label.width > width - 0.35:
        label.scale_to_fit_width(width - 0.35)
    return VGroup(box, label.move_to(box).set_z_index(2))


def link(a, b, color, width=4):
    """Curved line from point a to point b, leaving and arriving horizontally."""
    mid = (a[0] + b[0]) / 2
    return CubicBezier(a, [mid, a[1], 0], [mid, b[1], 0], b, color=color, stroke_width=width).set_z_index(0)


class ArithmeticMap:
    """The mind map of the video. Branches are grey until their section is done.

    done = how many sections already show their colour and key rule."""

    def __init__(self, done=0):
        self.root = node("Arithmetic", WHITE, 2.9, 1.1, 34)
        heads = even([Text(f"{k + 1}  {s[0]}", font_size=28, weight=BOLD) for k, s in enumerate(SECTIONS)], 3.4)
        self.links, self.nodes, self.rules = [], [], []
        for k, (name, color, rule) in enumerate(SECTIONS):
            side = LEFT if k < 4 else RIGHT
            y = 1.7 * (1.5 - k) + 0.25 if k < 4 else 1.95 * (5 - k) + 0.25
            c = color if k < done else MUTED
            n = node(heads[k], c, 3.8).move_to([side[0] * 4.7, y, 0])
            r = MathTex(rule, font_size=46, color=color)
            r.scale(min(1, 0.6 / r.height, 3.6 / r.width))
            r.next_to(n, DOWN, buff=0.12)
            self.nodes.append(n)
            self.rules.append(r)
            self.links.append(link(self.root[0].get_edge_center(side), n[0].get_edge_center(-side), c))
        self.shown = VGroup(self.root, *self.links, *self.nodes, *self.rules[:done])

    def light(self, k):
        """Animations that switch branch k on."""
        c = SECTIONS[k][1]
        return [self.links[k].animate.set_stroke(c, 6), self.nodes[k][0].animate.set_stroke(c, 5)]


class Lesson:
    """Mix-in for the scenes: section label, questions, wiping the screen."""
    header = None

    def wipe(self, run_time=0.5):
        """Clear everything except the section label, so every topic starts on a clean screen."""
        old = [m for m in self.mobjects if m is not self.header]
        if old:
            self.play(*[FadeOut(m) for m in old], run_time=run_time)

    def ask(self, *lines, size=54):
        """A question alone in the middle of the screen."""
        q = VGroup(*[Text(t, font_size=size, weight=BOLD) for t in lines]).arrange(DOWN, buff=0.3)
        if q.width > 12.5:
            q.scale_to_fit_width(12.5)
        return q


def up(q, y=2.65, height=0.5):
    """Move a question to the top as a title."""
    k = min(height * len(q) / q.height, 1)
    return q.animate.scale(k).move_to([0, y, 0])


def number_line(a, b, length=12, y=0.0, font_size=34):
    return NumberLine(x_range=[a, b, 1], length=length, include_numbers=True, font_size=font_size,
                      color=MUTED).move_to([0, y, 0])


def hop(line, a, b, color, height=0.2):
    """Curved arrow above the line, from number a to number b."""
    up_ = UP * height
    return CurvedArrow(line.n2p(a) + up_, line.n2p(b) + up_, angle=-PI / 2 if b > a else PI / 2, color=color,
                       stroke_width=6, tip_length=0.25)


def tex(*parts, size=72, colors=None):
    """MathTex with some parts coloured: colors = {index: colour}."""
    m = MathTex(*parts, font_size=size)
    for i, c in (colors or {}).items():
        m[i].set_color(c)
    return m


def dot_grid(rows, cols, gap=0.62, color=NUM_COLOR, r=0.17):
    return VGroup(*[Dot([gap * (c - (cols - 1) / 2), gap * ((rows - 1) / 2 - i), 0], radius=r, color=color)
                    for i in range(rows) for c in range(cols)])
