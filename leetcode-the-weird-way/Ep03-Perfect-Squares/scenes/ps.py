"""Shared drawing helpers for Episode 3 (Perfect Squares).

Not a scene file: imported by the scene*.py files next to it.
"""
from math import isqrt

from manim import *

from style import *

# one colour per answer (1..4)
ANS_COLOR = {1: TARGET_COLOR, 2: NUM_COLOR, 3: "#6E7681", 4: ACCENT}


def dp_answers(n):
    """dp[i] = fewest perfect squares adding up to i, for i = 0..n."""
    dp = [0] + [10 ** 9] * n
    for i in range(1, n + 1):
        j = 1
        while j * j <= i:
            dp[i] = min(dp[i], dp[i - j * j] + 1)
            j += 1
    return dp


def math_answer(n):
    """The O(sqrt n) answer: Lagrange + Legendre + a two-square search."""
    if isqrt(n) ** 2 == n:
        return 1
    while n % 4 == 0:
        n //= 4
    if n % 8 == 7:
        return 4
    for a in range(1, isqrt(n) + 1):
        if isqrt(n - a * a) ** 2 == n - a * a:
            return 2
    return 3


def square_tile(k, unit=0.3, color=TARGET_COLOR, label=True):
    """A k x k block of unit squares: the picture of k^2. Optional label "k²" inside."""
    cells = VGroup(*[Square(side_length=unit, stroke_width=1.5, stroke_color=BG,
                            fill_color=color, fill_opacity=0.85)
                     for _ in range(k * k)])
    cells.arrange_in_grid(rows=k, cols=k, buff=0)
    group = VGroup(cells)
    if label:
        # white bold number on a small dark badge: readable on any tile colour,
        # and the grid lines of the tile don't cross it
        t = Text(str(k * k), font_size=int(70 * unit), weight=BOLD, color=WHITE)
        if t.width > cells.width * 0.6:
            t.scale_to_fit_width(cells.width * 0.6)
        badge = RoundedRectangle(width=t.width + unit * 0.35, height=t.height + unit * 0.35,
                                 corner_radius=unit * 0.15, stroke_width=0,
                                 fill_color=BG, fill_opacity=0.85)
        VGroup(badge, t).move_to(cells)
        group.add(VGroup(badge, t))
    return group


def tiles_row(ks, unit=0.3, buff=0.25, colors=None):
    """Several square tiles side by side, bottoms aligned, with '+' between them."""
    colors = colors or [TARGET_COLOR] * len(ks)
    parts = VGroup()
    for idx, (k, c) in enumerate(zip(ks, colors)):
        if idx:
            parts.add(MathTex("+", font_size=40))
        parts.add(square_tile(k, unit, c))
    parts.arrange(RIGHT, buff=buff, aligned_edge=DOWN)
    for p in parts:                     # keep the + signs vertically centred
        if isinstance(p, MathTex):
            p.set_y(parts.get_bottom()[1] + unit * 0.6)
    return parts


def number_grid(n=100, cols=10, size=0.52, answers=None, colored=True):
    """Grid of the numbers 1..n; cell k is coloured by its answer when colored=True.
    Returns VGroup of cells; cells[k-1] = VGroup(square, number)."""
    answers = answers or dp_answers(n)
    cells = VGroup()
    for k in range(1, n + 1):
        a = answers[k]
        box = Square(side_length=size, stroke_color=BG, stroke_width=2,
                     fill_color=ANS_COLOR[a] if colored else "#21262D", fill_opacity=1)
        txt = Text(str(k), font_size=int(40 * size), color=BG if colored and a != 3 else WHITE)
        txt.move_to(box)
        cells.add(VGroup(box, txt))
    cells.arrange_in_grid(cols=cols, buff=0.04)
    return cells


def legend(items=(1, 2, 3, 4), font_size=26):
    rows = VGroup()
    for a in items:
        sw = Square(side_length=0.32, stroke_width=0, fill_color=ANS_COLOR[a], fill_opacity=1)
        t = Text(f"answer {a}", font_size=font_size)
        rows.add(VGroup(sw, t).arrange(RIGHT, buff=0.2))
    return rows.arrange(DOWN, aligned_edge=LEFT, buff=0.22)


def dp_row(values, size=0.62, font_size=28, upto=None):
    """Row of dp cells: index on top, value inside (hidden for i > upto)."""
    cells = VGroup()
    for i, v in enumerate(values):
        box = Square(side_length=size, stroke_color=WHITE, stroke_width=2)
        num = Text(str(v), font_size=font_size, color=ANS_COLOR.get(v, WHITE) if i else MUTED)
        num.move_to(box)
        if upto is not None and i > upto:
            num.set_opacity(0)
        cells.add(VGroup(box, num))
    cells.arrange(RIGHT, buff=0)
    idx = VGroup(*[Text(str(i), font_size=20, color=MUTED).next_to(c, UP, buff=0.1)
                   for i, c in enumerate(cells)])
    return cells, idx
