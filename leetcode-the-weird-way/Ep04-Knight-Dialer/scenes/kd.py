"""Shared drawing helpers for Episode 4 (Knight Dialer).

Not a scene file: imported by the scene*.py files next to it.
"""
from manim import *

from style import *

CARD = "#161B22"
JUMPS = {0: [4, 6], 1: [6, 8], 2: [7, 9], 3: [4, 8], 4: [3, 9, 0],
         5: [], 6: [1, 7, 0], 7: [2, 6], 8: [1, 3], 9: [2, 4]}
EDGES = [(1, 6), (6, 7), (7, 2), (2, 9), (9, 4), (4, 3), (3, 8), (8, 1), (0, 4), (0, 6)]

# keys that behave the same way share a letter and a colour
GROUPS = {"x": [1, 3, 7, 9], "y": [2, 8], "z": [4, 6], "w": [0]}
GROUP_COLOR = {"x": TARGET_COLOR, "y": NUM_COLOR, "z": GOOD, "w": "#C77DFF"}
GROUP_OF = {d: g for g, ds in GROUPS.items() for d in ds}


def counts_by_length(n):
    """counts[k][d] = how many numbers of length k+1 end on key d, for k = 0..n-1."""
    rows = [[1] * 10]
    for _ in range(n - 1):
        prev = rows[-1]
        rows.append([sum(prev[p] for p in JUMPS[d]) for d in range(10)])
    return rows


def totals(n):
    return [sum(r) for r in counts_by_length(n)]


class Keypad:
    """The phone keypad as movable keys, plus the knight's jumps as lines that follow them.

    keys[d] = VGroup(circle, digit); use at(d) for a key's centre."""

    def __init__(self, center=ORIGIN, step=1.4, r=0.42, font_size=36):
        self.center, self.step, self.r = np.array(center, dtype=float), step, r
        self.keys = {}
        for d in range(10):
            c = Circle(radius=r, stroke_color=MUTED, stroke_width=3, fill_color=CARD,
                       fill_opacity=1)
            t = Text(str(d), font_size=font_size, weight=BOLD, color=WHITE).move_to(c)
            c.set_z_index(2)            # circle, then digit, always in this order
            t.set_z_index(3)
            self.keys[d] = VGroup(c, t).move_to(self.home(d))
        self.group = VGroup(*self.keys.values())
        self.edges = {}

    def home(self, d):
        """Where key d sits on a real phone."""
        row, col = (3, 1) if d == 0 else divmod(d - 1, 3)
        return self.center + self.step * np.array([col - 1, 1.5 - row, 0])

    def octagon(self, d, radius=2.2):
        """Where key d goes when the graph is untangled: 1-6-7-2-9-4-3-8 around a circle,
        0 in the middle."""
        if d == 0:
            return self.center.copy()
        k = [1, 6, 7, 2, 9, 4, 3, 8].index(d)
        a = (k - 1) * PI / 4
        return self.center + radius * np.array([np.cos(a), np.sin(a), 0])

    def at(self, d):
        return self.keys[d][0].get_center()

    def make_edge(self, a, b, color=MUTED, width=4):
        """A line that stays attached to its two keys while they move."""
        def place(m):
            p, q = self.at(a), self.at(b)
            u = (q - p) / np.linalg.norm(q - p)
            m.put_start_and_end_on(p + u * self.r, q - u * self.r)
        line = Line(LEFT, RIGHT, color=color, stroke_width=width).set_z_index(1)
        place(line)
        line.follow = place
        self.edges[(a, b)] = line
        return line

    def make_edges(self, **kw):
        return VGroup(*[self.make_edge(a, b, **kw) for a, b in EDGES])

    def follow(self, on=True):
        for line in self.edges.values():
            line.clear_updaters()
            if on:
                line.add_updater(line.follow)

    def value(self, d, v, color=WHITE, font_size=30):
        """The number v drawn in place of the digit on key d."""
        t = Text(str(v), font_size=font_size, weight=BOLD, color=color)
        if t.width > self.r * 1.5:
            t.scale_to_fit_width(self.r * 1.5)
        return t.move_to(self.at(d)).set_z_index(4)


def panel_at(mob, x, y, max_width=6.2):
    """Left-align mob at x, centred on height y, never wider than max_width."""
    if mob.width > max_width:
        mob.scale_to_fit_width(max_width)
    return mob.move_to([0, y, 0]).align_to([x, 0, 0], LEFT)


def code_block(src, font_size=24, max_w=11.5, max_h=5.6):
    code = Code(code_string=src, language="python", formatter_style="monokai",
                background="window",
                background_config={"fill_color": CARD, "stroke_color": MUTED},
                paragraph_config={"font": MONO, "font_size": font_size})
    return code.scale(min(1, max_w / code.width, max_h / code.height))


def line_box(code, a, b, color=TARGET_COLOR):
    return SurroundingRectangle(VGroup(*code.code_lines[a:b + 1]), color=color, buff=0.06,
                                corner_radius=0.06, stroke_width=3)


def result_card():
    """The LeetCode result: 1 ms, beats 99.84 %. The card is sized from its content."""
    ms = VGroup(Text("1", font_size=96, weight=BOLD), Text("ms", font_size=40, color=MUTED))\
        .arrange(RIGHT, buff=0.15, aligned_edge=DOWN)
    beats = VGroup(Text("beats", font_size=32, color=MUTED),
                   Text("99.84%", font_size=56, weight=BOLD, color=GOOD))\
        .arrange(RIGHT, buff=0.2, aligned_edge=DOWN)
    res = VGroup(ms, beats).arrange(RIGHT, buff=0.8)
    card = RoundedRectangle(width=res.width + 1.2, height=res.height + 1.0, corner_radius=0.25,
                            stroke_color=GOOD, stroke_width=3, fill_color=CARD, fill_opacity=1)
    res.move_to(card)
    return VGroup(card, res)
