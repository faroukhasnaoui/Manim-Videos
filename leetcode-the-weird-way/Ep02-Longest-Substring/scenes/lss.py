"""Shared drawing helpers for Episode 2 (Longest Substring Without Repeating Characters).

Not a scene file: imported by the scene*.py files next to it.
"""
from manim import *

from style import *

TWIN_COLOR = MUTED          # an arc that is fine (twin outside the window)
TRAPPED = ACCENT            # an arc with both ends inside the window
STAIR_COLOR = TARGET_COLOR  # the staircase (running maximum)
GAP_COLOR = GOOD            # the gap between diagonal and staircase


def prev_array(s):
    """prev[k] = index of the previous copy of s[k], or -1."""
    last, out = {}, []
    for k, ch in enumerate(s):
        out.append(last.get(ch, -1))
        last[ch] = k
    return out


def staircase(prev):
    """Running maximum of prev."""
    out, m = [], -1
    for v in prev:
        m = max(m, v)
        out.append(m)
    return out


def char_cells(s, size=0.8, font_size=40, show_index=True):
    """Row of square cells holding letters, with indices underneath.
    Returns (cells, indices); cells[k] = VGroup(square, letter)."""
    cells = VGroup()
    for ch in s:
        box = Square(side_length=size, stroke_color=WHITE, stroke_width=2)
        letter = Text(ch, font_size=font_size, font=MONO, color=NUM_COLOR).move_to(box)
        cells.add(VGroup(box, letter))
    cells.arrange(RIGHT, buff=0)
    indices = VGroup(*[
        Text(str(i), font_size=20, color=MUTED).next_to(c, DOWN, buff=0.12)
        for i, c in enumerate(cells)
    ])
    if not show_index:
        indices.set_opacity(0)
    return cells, indices


def twin_arc(cells, a, b, color=TWIN_COLOR, width=3):
    """Arc above the row joining cell a (the older twin) to cell b."""
    return ArcBetweenPoints(cells[a].get_top() + UP * 0.05,
                            cells[b].get_top() + UP * 0.05,
                            angle=-PI * 0.55, color=color, stroke_width=width)


def twin_arcs(cells, prev, color=TWIN_COLOR):
    """{k: arc from prev[k] to k} for every letter that has a twin."""
    return {k: twin_arc(cells, p, k, color) for k, p in enumerate(prev) if p >= 0}


def window_box(cells, i, j, color=GOOD):
    return SurroundingRectangle(VGroup(*cells[i:j + 1]), color=color, buff=0.08,
                                corner_radius=0.08, stroke_width=4)


class Board:
    """A hand-made coordinate grid: x = position k, y = prev value.

    Everything is placed with p(x, y), so the string cells can sit exactly above
    the columns (cell k above x = k)."""

    def __init__(self, n, origin, ux=0.72, uy=0.55, ymin=-1, ymax=None):
        self.n, self.ux, self.uy, self.ymin = n, ux, uy, ymin
        self.ymax = n - 0.5 if ymax is None else ymax
        self.origin = np.array(origin, dtype=float)   # where (0, ymin) sits on screen

    def p(self, x, y):
        return self.origin + RIGHT * self.ux * x + UP * self.uy * (y - self.ymin)

    def axes(self, x_label="position  j", y_label="prev"):
        n, lo, hi = self.n, self.ymin, self.ymax
        x_axis = Arrow(self.p(-0.7, lo - 0.6), self.p(n - 0.2, lo - 0.6), buff=0,
                       stroke_width=2, color=MUTED, max_tip_length_to_length_ratio=0.03)
        y_axis = Arrow(self.p(-0.7, lo - 0.6), self.p(-0.7, hi + 0.3), buff=0,
                       stroke_width=2, color=MUTED, max_tip_length_to_length_ratio=0.03)
        xt = VGroup(*[Text(str(k), font_size=20, color=MUTED)
                      .move_to(self.p(k, lo - 0.6) + DOWN * 0.25) for k in range(n)])
        yt = VGroup(*[Text(str(v), font_size=20, color=MUTED)
                      .move_to(self.p(-0.7, v) + LEFT * 0.3) for v in range(lo, int(hi) + 1)])
        grid = VGroup(*[DashedLine(self.p(-0.7, v), self.p(n - 0.3, v), stroke_width=1,
                                   color=MUTED, dash_length=0.05).set_opacity(0.25)
                        for v in range(lo, int(hi) + 1)])
        xl = Text(x_label, font_size=22, color=MUTED).next_to(x_axis, DOWN, buff=0.45)\
            .align_to(x_axis, RIGHT)
        yl = Text(y_label, font_size=22, color=MUTED).next_to(y_axis, UP, buff=0.1)
        return VGroup(grid, x_axis, y_axis, xt, yt, xl, yl)

    def diagonal(self):
        lo = self.ymin
        return DashedLine(self.p(lo + 0.5, lo + 0.5), self.p(self.ymax, self.ymax),
                          color=WHITE, stroke_width=3, dash_length=0.12)

    def dot(self, k, v, color=NUM_COLOR, radius=0.11):
        return Dot(self.p(k, v), radius=radius, color=color)

    def stairs(self, values, upto=None, extend=0.6):
        """Step line: flat at values[k] from x=k to x=k+1, then a vertical riser."""
        upto = len(values) - 1 if upto is None else upto
        pts = [self.p(0, values[0])]
        for k in range(1, upto + 1):
            pts += [self.p(k, values[k - 1]), self.p(k, values[k])]
        pts.append(self.p(upto + extend, values[upto]))
        return VMobject(color=STAIR_COLOR, stroke_width=5).set_points_as_corners(pts)

    def gap(self, j, s):
        return Line(self.p(j, s), self.p(j, j), color=GAP_COLOR, stroke_width=10)

    def level_line(self, y, color=ACCENT):
        """Horizontal line across the board at height y."""
        return DashedLine(self.p(-0.7, y), self.p(self.n - 0.3, y), color=color,
                          stroke_width=3, dash_length=0.1)
