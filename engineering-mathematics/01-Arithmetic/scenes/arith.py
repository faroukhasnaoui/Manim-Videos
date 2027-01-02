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


# The revision map of each video: (card title, colour, lines in LaTeX). Shown at the end of the
# video, and saved as a PNG for the students by maps.py.
REVISION = {
    0: ("Arithmetic", [                                       # the course map: what each video teaches
        ("1.1  Integers", TARGET_COLOR, [r"\text{number line, signs,}", r"\text{order of operations, laws}"]),
        ("1.2  Factors and primes", NUM_COLOR, [r"\text{prime factorization}", r"\text{HCF and LCM}"]),
        ("1.3  Fractions", GOOD, [r"\text{multiply, divide, add, subtract}", r"\text{ratios and percentages}"]),
        ("1.4  Decimals", ACCENT, [r"\text{rounding, repeating decimals}", r"\text{irrational numbers}"]),
        ("1.5  Powers and roots", PURPLE, [r"\text{laws of powers, zero and}", r"\text{negative powers, roots}"]),
        ("1.6  Standard form", ORANGE, [r"\text{very big and small numbers}", r"\text{estimating, accuracy}"]),
        ("1.7  Number systems", NUM_COLOR, [r"\text{binary, octal, hexadecimal}", r"\text{changing the base}"]),
        ("1.8  Exercises", WHITE, [r"\text{practise everything,}", r"\text{solved step by step}"]),
    ]),
    1: ("Integers", [
        ("Place value", TARGET_COLOR, [r"347 = 300 + 40 + 7",
                                       r"\text{each place is worth 10 times the next}"]),
        ("Number line", NUM_COLOR, [r"-6 < -2 < 0 < 4", r"\text{further right is bigger}"]),
        ("Add and subtract", GOOD, [r"5 + (-3) = 5 - 3 = 2", r"5 - (-3) = 5 + 3 = 8"]),
        ("Signs in × and ÷", PURPLE, [r"\text{same signs} \to +\qquad (-1) \times (-2) = 2",
                                      r"\text{different signs} \to -\qquad 3 \times (-4) = -12"]),
        ("Order of operations", ORANGE, [r"(\;) \;\to\; \times \div \;\to\; + \,-",
                                         r"2 + 3 \times 4 = 2 + 12 = 14"]),
        ("Three laws", TARGET_COLOR, [r"\text{commutative:}\;\; ab = ba\;\;\text{(also for } + \text{)}",
                                      r"\text{associative:}\;\; (ab)c = a(bc)\;\;\text{(also for } + \text{)}",
                                      r"\text{distributive:}\;\; a(b + c) = ab + ac"]),
        ("Round and estimate", NUM_COLOR, [r"67 \to 70\qquad 63 \to 60\qquad 65 \to 70",
                                           r"39 \times 52 \approx 40 \times 50 = 2000"]),
        ("Common mistakes", ACCENT, [r"12 \div 0 \;\text{ has no answer}",
                                     r"12 \div 4 \times 2 = 6,\;\text{ not }\; 12 \div (4 \times 2)"]),
    ]),
    2: ("Factors\nand primes", [
        ("Factors", TARGET_COLOR, [r"12 = 1 \times 12 = 2 \times 6 = 3 \times 4",
                                   r"\text{factors of 12: } 1, 2, 3, 4, 6, 12"]),
        ("Prime numbers", GOOD, [r"\text{exactly two factors: 1 and itself}",
                                 r"2, 3, 5, 7, 11, 13, 17, 19, 23, 29 \ldots"]),
        ("Built from primes", NUM_COLOR, [r"60 = 2 \cdot 2 \cdot 3 \cdot 5", r"\text{in only one way}"]),
        ("Division method", PURPLE, [r"360 \overset{2}{\to} 180 \overset{2}{\to} 90 \overset{2}{\to} 45 "
                                     r"\overset{3}{\to} 15 \overset{3}{\to} 5 \overset{5}{\to} 1",
                                     r"360 = 2^3 \cdot 3^2 \cdot 5"]),
        ("Highest common factor", TARGET_COLOR, [r"48 = 2^4 \cdot 3\qquad 60 = 2^2 \cdot 3 \cdot 5",
                                                      r"\text{HCF} = 2 \cdot 2 \cdot 3 = 12\;\text{ (shared)}"]),
        ("Lowest common multiple", ORANGE, [r"\text{all primes, shared ones once}",
                                                 r"\text{LCM} = 2^4 \cdot 3 \cdot 5 = 240"]),
        ("Check", NUM_COLOR, [r"\text{HCF} \times \text{LCM} = \text{product}",
                              r"12 \times 240 = 48 \times 60 = 2880"]),
        ("Common mistakes", ACCENT, [r"1 \text{ is not a prime number}",
                                     r"\text{HCF} \le 48\qquad \text{LCM} \ge 60"]),
    ]),
    3: ("Fractions", [
        ("Fraction = division", TARGET_COLOR, [r"3 \div 4 = \tfrac{3}{4}",
                                               r"3 \text{: numerator},\;\; 4 \text{: denominator}"]),
        ("Mixed numbers", NUM_COLOR, [r"\tfrac{7}{4} = \tfrac{4}{4} + \tfrac{3}{4} = 1\,\tfrac{3}{4}", r"\text{big top: more than } 1"]),
        ("Simplify", GOOD, [r"\tfrac{84}{120} = \tfrac{7}{10}", r"\text{divide both by the HCF: } 12"]),
        ("Multiply", PURPLE, [r"\tfrac{2}{3} \times \tfrac{4}{5} = \tfrac{8}{15}",
                              r"\text{top} \times \text{top},\;\; \text{bottom} \times \text{bottom}"]),
        ("Divide", TARGET_COLOR, [r"\tfrac{2}{5} \div \tfrac{3}{7} = \tfrac{2}{5} \times \tfrac{7}{3} = \tfrac{14}{15}",
                                  r"\text{flip the second, multiply}"]),
        ("Add and subtract", ORANGE, [r"\tfrac{1}{2} + \tfrac{1}{3} = \tfrac{3}{6} + \tfrac{2}{6} = \tfrac{5}{6}",
                                      r"\text{same denominator first (LCM)}"]),
        ("Ratios and percentages", NUM_COLOR, [r"30\,\text{kg in } 1:2:3 \;\to\; 5,\, 10,\, 15\,\text{kg}",
                                               r"15\% \text{ of } 80 = \tfrac{15}{100} \times 80 = 12"]),
        ("Common mistakes", ACCENT, [r"\tfrac{1}{2} + \tfrac{1}{3} \neq \tfrac{2}{5}",
                                     r"+20\%,\text{ then } -20\%\text{: } 100 \to 96"]),
    ]),
    4: ("Decimals", [
        ("Place value", TARGET_COLOR, [r"3.125 = 3 + \tfrac{1}{10} + \tfrac{2}{100} + \tfrac{5}{1000}",
                                       r"\text{each place is worth 10 times less}"]),
        ("Compare", NUM_COLOR, [r"0.636\ldots > 0.625\text{, so } \tfrac{7}{11} > \tfrac{5}{8}",
                                r"\text{digit by digit, from the left}"]),
        ("Calculate", GOOD, [r"2.50 + 0.75 = 3.25\qquad 0.3 \times 0.2 = 0.06",
                             r"1.2 \div 0.4 = 12 \div 4 = 3"]),
        ("Round", PURPLE, [r"\pi \approx 3.14\;\;\text{(2 decimal places)}",
                           r"0.004567 \approx 0.0046\;\;\text{(2 significant figures)}"]),
        ("Stops or repeats?", TARGET_COLOR, [r"\tfrac{3}{8} = 0.375\qquad \tfrac{3}{11} = 0.\dot{2}\dot{7}",
                                             r"\text{stops: only 2s and 5s in the denominator}"]),
        ("Repeating to fraction", ORANGE, [r"100x - x = 27.\dot{2}\dot{7} - 0.\dot{2}\dot{7}",
                                           r"99x = 27 \;\to\; x = \tfrac{27}{99} = \tfrac{3}{11}"]),
        ("Real numbers", NUM_COLOR, [r"\text{rational: stops or repeats, like } \tfrac{3}{8}",
                                     r"\text{irrational: } \sqrt{2},\; \pi,\; e"]),
        ("Common mistakes", ACCENT, [r"0.45 > 0.398\;\;\text{(longer is not bigger)}",
                                     r"2.446 \to 2.4,\;\text{ not } 2.45 \to 2.5"]),
    ]),
    5: ("Powers\nand roots", [
        ("Power", TARGET_COLOR, [r"2^4 = 2 \cdot 2 \cdot 2 \cdot 2 = 16", r"2 \text{: base},\;\; 4 \text{: power}"]),
        ("Same base", NUM_COLOR, [r"2^3 \times 2^2 = 2^5\qquad 2^5 \div 2^3 = 2^2", r"(2^3)^2 = 2^{3 \times 2} = 2^6"]),
        ("Same power", GOOD, [r"2^2 \times 3^2 = (2 \times 3)^2 = 36", r"(3 + 4)^2 \neq 3^2 + 4^2"]),
        ("Zero and negative powers", PURPLE, [r"2^0 = 1", r"5^{-2} = \tfrac{1}{5^2} = \tfrac{1}{25}"]),
        ("Roots", TARGET_COLOR, [r"\sqrt{25} = 5\;\text{ because } 5^2 = 25", r"\sqrt[3]{8} = 2\;\text{ because } 2^3 = 8"]),
        ("Powers with a fraction", ORANGE, [r"9^{\frac{1}{2}} = \sqrt{9} = 3", r"8^{\frac{2}{3}} = (\sqrt[3]{8})^2 = 2^2 = 4"]),
        ("Surds", NUM_COLOR, [r"\sqrt{50} = \sqrt{25} \times \sqrt{2} = 5\sqrt{2}", r"\sqrt{9 + 16} = 5,\;\text{ not } 3 + 4"]),
        ("Common mistakes", ACCENT, [r"-3^2 = -9\;\text{ but }\; (-3)^2 = 9", r"2^3 \times 2^4 = 2^7,\;\text{ not } 4^7"]),
    ]),
}


class RevisionMap:
    """One page with everything from one video: the topic in the middle, eight cards around it.

    cards[k] and links[k] belong together, so a scene can show them one by one."""
    W, H = 5.0, 1.6

    def __init__(self, video):
        name, data = REVISION[video]
        lines = VGroup(*[Text(t, font_size=34, weight=BOLD) for t in name.split("\n")]).arrange(DOWN, buff=0.12)
        self.root = node(lines, WHITE, 2.5, 1.1 + 0.4 * (len(lines) - 1)).move_to([0, 0.25, 0])
        self.cards, self.links = [], []
        for k, (title, color, rows) in enumerate(data):
            side, y = (LEFT if k < 4 else RIGHT), 2.95 - 1.8 * (k % 4)
            box = RoundedRectangle(width=self.W, height=self.H, corner_radius=0.18, stroke_color=color,
                                   stroke_width=3, fill_color=CARD, fill_opacity=1)
            head = Text(title, font_size=26, weight=BOLD, color=color)
            body = VGroup(*[MathTex(r, font_size=34 if len(rows) < 3 else 29) for r in rows])
            even(body, self.W - 0.4)
            body.arrange(DOWN, buff=0.16 if len(rows) < 3 else 0.09)
            card = VGroup(box, head, body).set_z_index(1)
            head.move_to(box.get_top() + DOWN * (0.14 + head.height / 2))
            body.move_to([0, box.get_bottom()[1] + 0.58, 0])
            card.move_to([side[0] * 4.35, y, 0])
            self.cards.append(card)
            self.links.append(link(self.root[0].get_edge_center(side), box.get_edge_center(-side), color))
        self.shown = VGroup(*self.links, self.root, *self.cards)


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


    def see(self, topic, number):
        """Small sign "topic: video 1.2" in the top right, just under the place of YouTube's card (the link that
        Farouk adds in YouTube Studio, see [[videos.cards]] in episode.toml)."""
        t = VGroup(Text(topic, font_size=26, weight=BOLD, color=TARGET_COLOR),
                   Text(f"video {number}", font_size=26), MathTex(r"\nearrow", font_size=40, color=TARGET_COLOR))
        t.arrange(RIGHT, buff=0.2)
        box = RoundedRectangle(width=t.width + 0.5, height=0.62, corner_radius=0.15, stroke_color=TARGET_COLOR,
                               stroke_width=2, fill_color=CARD, fill_opacity=1)
        return VGroup(box, t).move_to([6.75 - box.width / 2, 2.75, 0])

    def like_subscribe(self, y=2.85):
        """The "Like" and "Subscribe" signs for the last voice line of a video (HANDOFF.md, rule 22)."""
        hand = VGroup(RoundedRectangle(width=0.30, height=0.30, corner_radius=0.07).move_to([0.10, -0.03, 0]),
                      Polygon([-0.05, 0.05, 0], [0.07, 0.32, 0], [0.16, 0.30, 0], [0.13, 0.05, 0]).round_corners(0.03),
                      RoundedRectangle(width=0.09, height=0.30, corner_radius=0.02).move_to([-0.15, -0.03, 0]))
        hand.set_stroke(width=0).set_fill(WHITE, 1)

        def pill(content, stroke, fill):
            box = RoundedRectangle(width=content.width + 0.7, height=0.72, corner_radius=0.36, stroke_color=stroke,
                                   stroke_width=3, fill_color=fill, fill_opacity=1)
            return VGroup(box, content.move_to(box))
        like = pill(VGroup(hand, Text("Like", font_size=32, weight=BOLD)).arrange(RIGHT, buff=0.2), NUM_COLOR, CARD)
        sub = pill(Text("Subscribe", font_size=32, weight=BOLD), ACCENT, ACCENT)
        return VGroup(like, sub).arrange(RIGHT, buff=0.5).move_to([0, y, 0])

    def show_cards(self, r, tracker, times):
        """Cards of a RevisionMap appear in order; times = (wait before, card number), as fractions of the line."""
        for before, k in times:
            self.wait(tracker.duration * before)
            self.play(Create(r.links[k]), FadeIn(r.cards[k]), run_time=tracker.duration * 0.12)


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
