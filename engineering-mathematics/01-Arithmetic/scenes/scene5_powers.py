"""
Episode 1 - Arithmetic | Scene 5: Powers and roots

Render from the project root (Manim-Videos/):
    make scene SERIES=engmath EP=01 S=5          # quick preview, 480p
    make scene SERIES=engmath EP=01 S=5 Q=h      # final quality, 1080p60
"""
from manim import *
from manim_voiceover import VoiceoverScene

from style import *
from voice import RecordedVoice
from arith import *


def iso_cube(n, u=0.62, color=PURPLE):
    """An n x n x n cube seen from a corner: three visible faces, cut into small squares."""
    ex, ey, ez = np.array([0.87, -0.5, 0]) * u, np.array([-0.87, -0.5, 0]) * u, np.array([0, 1, 0]) * u
    g = VGroup()
    for o, a, b, op in ((ez * n, ex, ey, 0.55), (ey * n, ex, ez, 0.35), (ex * n, ey, ez, 0.2)):
        for i in range(n):
            for j in range(n):
                p = o + i * a + j * b
                g.add(Polygon(p, p + a, p + a + b, p + b, stroke_color=color, stroke_width=3, fill_color=color, fill_opacity=op))
    return g.center()


def squares(n, u=0.62, color=NUM_COLOR):
    return VGroup(*[Square(u, stroke_color=color, stroke_width=3, fill_color=color, fill_opacity=0.35)
                    for _ in range(n * n)]).arrange_in_grid(n, n, buff=0)


def twos(n, color, size=76, base="2"):
    """n equal factors with a dot between them. [0::2] = the numbers."""
    parts = []
    for i in range(n):
        parts += ([r"\cdot"] if i else []) + [base]
    return tex(*parts, size=size, colors={2 * i: color for i in range(n)})


class Powers(Lesson, VoiceoverScene):
    def construct(self):
        self.camera.background_color = BG
        self.set_speech_service(RecordedVoice())
        self.header = section_header("5 · Powers and roots")
        self.intro()
        self.meaning()
        self.paper()
        self.laws()
        self.square_of_sum()
        self.zero_and_negative()
        self.example()
        self.order()
        self.roots()
        self.half_power()
        self.surds()
        self.resistor()
        self.revision()
        self.recap()

    # ==================================================================== welcome, and the last video
    def intro(self):
        series = Text("Arithmetic 1.5", font_size=44, color=MUTED).move_to([0, 1.3, 0])
        title = Text("Powers and roots", font_size=84, weight=BOLD, color=PURPLE).move_to([0, -0.2, 0])
        with self.voiceover(file="s5_01", text="Welcome to the Arithmetic series. Today, we are going to explain powers and "
                            "roots.") as tracker:
            self.play(FadeIn(series), run_time=tracker.duration * 0.2)
            self.wait(tracker.duration * 0.4)
            self.play(FadeIn(title, scale=0.9), run_time=tracker.duration * 0.25)
        self.play(FadeOut(title), FadeOut(series), FadeIn(self.header), run_time=0.5)

        last = node("last video: Decimals", ACCENT, 6.4, 1.0, 38).move_to([0, 2.0, 0])
        e = VGroup(tex(r"2 + 2 + 2 + 2", "=", r"4 \times 2", size=84, colors={2: GOOD}),
                   tex(r"2 \times 2 \times 2 \times 2", "=", r"\;?", size=84, colors={2: PURPLE})).arrange(DOWN, buff=0.9).move_to([0, -0.9, 0])
        with self.voiceover(file="s5_49", text="We finished the last video with a question. Repeated addition gives multiplication, so what "
                            "does repeated multiplication give? In this video, we are going to answer it.") as tracker:
            self.play(FadeIn(last), run_time=tracker.duration * 0.1)
            self.wait(tracker.duration * 0.16)
            self.play(FadeIn(e[0]), run_time=tracker.duration * 0.12)
            self.wait(tracker.duration * 0.12)
            self.play(FadeIn(e[1]), run_time=tracker.duration * 0.12)
        self.wipe()

    # ==================================================================== what a power is
    def meaning(self):
        e = tex(r"2 \times 2 \times 2 \times 2", "=", "2", "^{4}", "=", "16", size=110, colors={2: NUM_COLOR, 3: PURPLE, 5: TARGET_COLOR})
        e.move_to([0, 0.8, 0])
        with self.voiceover(file="s5_02", text="Repeated multiplication gives a power. Two times two times two times two is "
                            "two to the power of four, which is sixteen.") as tracker:
            self.wait(tracker.duration * 0.25)
            self.play(FadeIn(e[0]), run_time=tracker.duration * 0.2)
            self.wait(tracker.duration * 0.1)
            self.play(FadeIn(e[1:4]), run_time=tracker.duration * 0.2)
            self.play(FadeIn(e[4:]), run_time=tracker.duration * 0.12)
        self.wipe(0.4)
        p = tex("2", "^{4}", size=220, colors={0: NUM_COLOR, 1: PURPLE}).move_to([0, 0.3, 0])
        lb = Text("base", font_size=44, weight=BOLD, color=NUM_COLOR).move_to([-4.0, -0.2, 0])
        lp = VGroup(Text("power", font_size=44, weight=BOLD, color=PURPLE), Text("index, exponent", font_size=34, color=MUTED))\
            .arrange(DOWN, buff=0.2).move_to([4.2, 0.9, 0])
        ab = Arrow(lb.get_right(), [p[0].get_left()[0], -0.2, 0], buff=0.2, color=NUM_COLOR)
        ap = Arrow([lp.get_left()[0], p[1].get_y(), 0], p[1].get_right(), buff=0.2, color=PURPLE)
        with self.voiceover(file="s5_03", text="The big number is called the base, and it is the number we multiply. The small number is the "
                            "power, which is also called the index or the exponent, and it tells us how many times the "
                            "base appears.") as tracker:
            self.play(FadeIn(p), run_time=tracker.duration * 0.08)
            self.play(FadeIn(lb), GrowArrow(ab), run_time=tracker.duration * 0.12)
            self.wait(tracker.duration * 0.22)
            self.play(FadeIn(lp[0]), GrowArrow(ap), run_time=tracker.duration * 0.12)
            self.wait(tracker.duration * 0.06)
            self.play(FadeIn(lp[1]), run_time=tracker.duration * 0.12)
        self.wipe()
        w = VGroup(tex("2^4", "=", r"2 \cdot 2 \cdot 2 \cdot 2", "=", "16", size=84, colors={0: PURPLE, 4: GOOD}),
                   tex(r"2 \times 4", "=", "2 + 2 + 2 + 2", "=", "8", size=84, colors={0: ACCENT, 4: ACCENT})).arrange(DOWN, buff=1.0)
        w[1].shift(RIGHT * (w[0][1].get_x() - w[1][1].get_x()))
        with self.voiceover(file="s5_04", text="Be careful here, because two to the power of four is not two times four. In two times four, "
                            "we add four twos, which gives eight. Here, we multiply four twos, and that gives sixteen.") as tracker:
            self.wait(tracker.duration * 0.12)
            self.play(FadeIn(w[0][0]), run_time=tracker.duration * 0.1)
            self.play(FadeIn(w[1][0]), run_time=tracker.duration * 0.1)
            self.wait(tracker.duration * 0.12)
            self.play(FadeIn(w[1][1:]), run_time=tracker.duration * 0.14)
            self.wait(tracker.duration * 0.14)
            self.play(FadeIn(w[0][1:]), run_time=tracker.duration * 0.14)
        self.wipe()

        s, c = squares(3).move_to([-3.4, 0.5, 0]), iso_cube(3).move_to([3.4, 0.5, 0])
        ls = tex("3^2", "=", "9", size=76, colors={0: NUM_COLOR, 2: TARGET_COLOR}).move_to([-3.4, -2.2, 0])
        lc = tex("3^3", "=", "27", size=76, colors={0: PURPLE, 2: TARGET_COLOR}).move_to([3.4, -2.2, 0])
        with self.voiceover(file="s5_05", text="Two powers have a shape. Three squared is a square with sides of three: nine small squares. Three "
                            "cubed is a cube with sides of three: twenty-seven small cubes. That is where the names come from.") as tracker:
            self.wait(tracker.duration * 0.1)
            self.play(FadeIn(s), run_time=tracker.duration * 0.15)
            self.play(FadeIn(ls), run_time=tracker.duration * 0.12)
            self.wait(tracker.duration * 0.08)
            self.play(FadeIn(c), run_time=tracker.duration * 0.15)
            self.play(FadeIn(lc), run_time=tracker.duration * 0.12)
        self.wipe()

    # ==================================================================== short: folding paper to the Moon
    def paper(self):
        g = VGroup(*[tex(t, size=z, colors={0: PURPLE}) for t, z in (("2", 60), ("4", 76), ("8", 96), ("16", 124), ("32", 160))])
        g.arrange(RIGHT, buff=0.9, aligned_edge=DOWN)
        with self.voiceover(file="s5_50", text="Powers also grow faster than most people expect, so let's look at an example.") as tracker:
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in g], lag_ratio=0.5), run_time=tracker.duration * 0.6)
        self.wipe(0.4)
        q = self.ask("Can a folded sheet of paper", "reach the Moon?")
        with self.voiceover(file="s5_06", text="Can a folded sheet of paper reach the Moon?") as tracker:
            self.play(FadeIn(q), run_time=tracker.duration * 0.4)
        self.wipe(0.4)

        def stack(n, w, x):
            return VGroup(*[Rectangle(width=w, height=0.13, stroke_width=0, fill_color=NUM_COLOR if i % 2 else WHITE, fill_opacity=0.95)
                            .move_to([x, -0.6 + 0.17 * i, 0]) for i in range(n)])
        st = [stack(1, 3.6, -4.6), stack(2, 1.8, -1.0), stack(4, 0.9, 1.9), stack(8, 0.45, 4.7)]
        lab = [tex(t, size=62, colors={0: c}).move_to([x, -1.6, 0]) for t, c, x in
               (("1", WHITE, -4.6), ("2^1 = 2", PURPLE, -1.0), (r"2^2 = 4", PURPLE, 1.9), (r"2^3 = 8", PURPLE, 4.7))]
        top = Text("layers", font_size=40, color=MUTED).move_to([0, 2.3, 0])
        with self.voiceover(file="s5_07", text="A sheet is about one tenth of a millimetre thick, and each time we fold it, the thickness "
                            "doubles. After one fold we have two layers, after two folds we have four, and after three "
                            "folds we have eight.") as tracker:
            self.play(FadeIn(st[0]), FadeIn(lab[0]), FadeIn(top), run_time=tracker.duration * 0.15)
            self.wait(tracker.duration * 0.35)
            for k in (1, 2, 3):
                self.play(TransformFromCopy(st[k - 1], st[k]), FadeIn(lab[k]), run_time=tracker.duration * 0.12)
                self.wait(tracker.duration * 0.03)
        self.wipe(0.4)
        t = VGroup(tex(r"2^{10}", "=", r"1024 \text{ layers}", size=88, colors={0: PURPLE}),
                   tex(r"1024 \times 0.1\,\mathrm{mm}", r"\approx", r"10\,\mathrm{cm}", size=80, colors={2: TARGET_COLOR})).arrange(DOWN, buff=0.9)
        with self.voiceover(file="s5_08", text="After ten folds, we have one thousand twenty-four layers. That is about ten centimetres.") as tracker:
            self.play(FadeIn(t[0]), run_time=tracker.duration * 0.4)
            self.wait(tracker.duration * 0.12)
            self.play(FadeIn(t[1]), run_time=tracker.duration * 0.3)
        self.wipe(0.4)
        base, u = -2.5, 4.6 / 440
        bar = Rectangle(width=1.5, height=440 * u, stroke_width=0, fill_color=PURPLE, fill_opacity=0.85).move_to([-1.0, base + 220 * u, 0])
        earth = Line([-6.2, base, 0], [2.0, base, 0], color=GOOD, stroke_width=6)
        ym = base + 384 * u
        moon = VGroup(Circle(radius=0.42, stroke_width=0, fill_color="#C9D1D9", fill_opacity=1).move_to([-4.6, ym, 0]),
                      DashedLine([-4.1, ym, 0], [2.0, ym, 0], color="#C9D1D9", stroke_width=4))
        lm = VGroup(Text("Moon", font_size=38, weight=BOLD), tex(r"\approx 384\,000\,\mathrm{km}", size=52)).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        lm.move_to([4.4, ym, 0])
        lf = VGroup(Text("42 folds", font_size=38, weight=BOLD, color=PURPLE), tex(r"\approx 440\,000\,\mathrm{km}", size=52, colors={0: PURPLE}))\
            .arrange(DOWN, buff=0.2, aligned_edge=LEFT).move_to([4.4, base + 0.9, 0])
        lm.align_to(lf, LEFT)
        with self.voiceover(file="s5_09", text="The Moon is about three hundred eighty-four thousand kilometres away. If we could fold the "
                            "paper forty-two times, it would be about four hundred forty thousand kilometres thick, and "
                            "that is more than the distance to the Moon.") as tracker:
            self.play(FadeIn(earth), FadeIn(moon), FadeIn(lm), run_time=tracker.duration * 0.14)
            self.wait(tracker.duration * 0.24)
            self.play(GrowFromEdge(bar, DOWN), FadeIn(lf), run_time=tracker.duration * 0.34)
        self.wipe(0.4)
        r = VGroup(tex(r"0.1\,\mathrm{mm} \times 2^{42}", r"\approx", r"440\,000\,\mathrm{km}", size=76, colors={0: PURPLE, 2: TARGET_COLOR}),
                   Text("powers grow very fast", font_size=48, weight=BOLD)).arrange(DOWN, buff=0.9)
        with self.voiceover(file="s5_10", text="Of course, nobody can fold a sheet so many times. But this shows how fast powers grow.") as tracker:
            self.play(FadeIn(r[0]), run_time=tracker.duration * 0.3)
            self.wait(tracker.duration * 0.2)
            self.play(FadeIn(r[1]), run_time=tracker.duration * 0.25)
        self.wipe()

    # ==================================================================== the laws
    def laws(self):
        q = VGroup(self.ask("The laws of powers"), Text("count the 2s", font_size=44, color=TARGET_COLOR)).arrange(DOWN, buff=0.6)
        with self.voiceover(file="s5_11", text="Powers follow a few laws, and we can find each one by counting how many twos we have.") as tracker:
            self.play(FadeIn(q[0]), run_time=tracker.duration * 0.3)
            self.wait(tracker.duration * 0.25)
            self.play(FadeIn(q[1]), run_time=tracker.duration * 0.25)
        self.wipe()

        # multiply -> add (short)
        q = self.ask("Why do we add the powers", "when we multiply?")
        with self.voiceover(file="s5_51", text="Why do we add the powers when we multiply?") as tracker:
            self.play(FadeIn(q), run_time=tracker.duration * 0.4)
        self.wipe(0.4)
        h = tex("2^3", r"\times", "2^2", size=110, colors={0: NUM_COLOR, 2: GOOD}).move_to([0, 2.0, 0])
        a, b = twos(3, NUM_COLOR), twos(2, GOOD)
        row = VGroup(a, tex(r"\times", size=60, colors={0: MUTED}), b).arrange(RIGHT, buff=0.45).move_to([0, 0.3, 0])
        br = Brace(row, DOWN, color=MUTED)
        r = tex("2^{3+2}", "=", "2^5", "=", "32", size=84, colors={0: PURPLE, 2: PURPLE, 4: TARGET_COLOR}).move_to([0, -1.9, 0])
        with self.voiceover(file="s5_12", text="Take two cubed times two squared. Two cubed is three twos, and two squared is two twos, so "
                            "together we multiply five twos. That is two to the power of five, and this is why we add the "
                            "powers.") as tracker:
            self.play(FadeIn(h), run_time=tracker.duration * 0.1)
            self.wait(tracker.duration * 0.08)
            self.play(FadeIn(a), run_time=tracker.duration * 0.1)
            self.wait(tracker.duration * 0.05)
            self.play(FadeIn(row[1:]), run_time=tracker.duration * 0.1)
            self.wait(tracker.duration * 0.05)
            self.play(GrowFromCenter(br), run_time=tracker.duration * 0.1)
            self.wait(tracker.duration * 0.05)
            self.play(FadeIn(r), run_time=tracker.duration * 0.14)
        self.wipe()

        h = tex("2^3", r"\times", "2^4", size=120, colors={0: NUM_COLOR, 2: GOOD}).move_to([0, 1.9, 0])
        no = tex("4^7", size=110, colors={0: ACCENT}).move_to([-2.6, -0.3, 0])
        ok = tex("2^7", size=110, colors={0: PURPLE}).move_to([2.6, -0.3, 0])
        x = Cross(no, stroke_color=ACCENT, stroke_width=7)
        n = Text("seven 2s, the base stays 2", font_size=42, weight=BOLD).move_to([0, -2.3, 0])
        with self.voiceover(file="s5_52", text="But the base doesn't change. For two cubed times two to the power of four, some people "
                            "multiply the bases too, and write four to the power of seven. We only have seven twos, so the "
                            "answer is two to the power of seven.") as tracker:
            self.wait(tracker.duration * 0.12)
            self.play(FadeIn(h), run_time=tracker.duration * 0.1)
            self.wait(tracker.duration * 0.28)
            self.play(FadeIn(no), run_time=tracker.duration * 0.08)
            self.wait(tracker.duration * 0.06)
            self.play(Create(x), run_time=tracker.duration * 0.06)
            self.play(FadeIn(n), run_time=tracker.duration * 0.08)
            self.wait(tracker.duration * 0.04)
            self.play(FadeIn(ok), run_time=tracker.duration * 0.08)
        self.wipe()

        # divide -> subtract
        h = tex(r"2^5 \div 2^3", size=100, colors={}).move_to([0, 2.2, 0])
        n, d = twos(5, NUM_COLOR), twos(3, GOOD)
        n.move_to([0, 0.75, 0])
        ln = Line(LEFT * 2.3, RIGHT * 2.3, color=WHITE, stroke_width=4).move_to([0, 0.15, 0])
        d.move_to([0, -0.5, 0]).align_to(n, LEFT)
        cut = VGroup(*[Line(m.get_corner(DL) + 0.08 * DL, m.get_corner(UR) + 0.08 * UR, color=ACCENT, stroke_width=6)
                       for m in [*n[0:6:2], *d[0::2]]])
        r = tex("2^{5-3}", "=", "2^2", "=", "4", size=84, colors={0: PURPLE, 2: PURPLE, 4: TARGET_COLOR}).move_to([0, -2.1, 0])
        with self.voiceover(file="s5_13", text="For division, we can count again. We have five twos on the top, and three twos at the "
                            "bottom. Three pairs cancel, because two divided by two is one, so only two twos are left. "
                            "That is why we subtract the powers when we divide.") as tracker:
            self.play(FadeIn(h), run_time=tracker.duration * 0.1)
            self.wait(tracker.duration * 0.05)
            self.play(FadeIn(n), run_time=tracker.duration * 0.1)
            self.wait(tracker.duration * 0.03)
            self.play(FadeIn(ln), FadeIn(d), run_time=tracker.duration * 0.1)
            self.wait(tracker.duration * 0.03)
            self.play(LaggedStart(*[Create(c) for c in cut], lag_ratio=0.2), run_time=tracker.duration * 0.2)
            self.wait(tracker.duration * 0.12)
            self.play(FadeIn(r), run_time=tracker.duration * 0.13)
        self.wipe()

        # power of a power -> multiply
        h = tex(r"(", "2^3", ")^2", size=110, colors={1: NUM_COLOR}).move_to([0, 2.0, 0])
        g = VGroup(*[VGroup(RoundedRectangle(width=3.5, height=1.3, corner_radius=0.2, stroke_color=NUM_COLOR, stroke_width=4), twos(3, NUM_COLOR))
                     for _ in range(2)])
        row = VGroup(g[0], tex(r"\times", size=60, colors={0: MUTED}), g[1]).arrange(RIGHT, buff=0.4).move_to([0, 0.1, 0])
        r = tex(r"2^{3 \times 2}", "=", "2^6", "=", "64", size=84, colors={0: PURPLE, 2: PURPLE, 4: TARGET_COLOR}).move_to([0, -1.9, 0])
        with self.voiceover(file="s5_14", text="Now, what about a power of a power, like two cubed, all squared? Squared means that we "
                            "multiply two cubed by itself, so we have two groups of three twos, which makes six twos. So "
                            "here, we multiply the powers.") as tracker:
            self.wait(tracker.duration * 0.13)
            self.play(FadeIn(h), run_time=tracker.duration * 0.14)
            self.wait(tracker.duration * 0.2)
            self.play(FadeIn(row), run_time=tracker.duration * 0.16)
            self.wait(tracker.duration * 0.12)
            self.play(FadeIn(r), run_time=tracker.duration * 0.14)
        self.wipe()
        w = VGroup(tex("(2^3)^2", "=", "2^6", "=", "64", size=88, colors={4: NUM_COLOR}),
                   tex("2^{3^2}", "=", "2^9", "=", "512", size=88, colors={4: TARGET_COLOR})).arrange(DOWN, buff=1.0, aligned_edge=LEFT)
        with self.voiceover(file="s5_15", text="The brackets are important here, because without them, we start with the top power. Three "
                            "squared is nine, so we get two to the power of nine, which is five hundred twelve, and not "
                            "sixty-four.") as tracker:
            self.play(FadeIn(w[0]), run_time=tracker.duration * 0.15)
            self.wait(tracker.duration * 0.12)
            self.play(FadeIn(w[1][0]), run_time=tracker.duration * 0.15)
            self.wait(tracker.duration * 0.08)
            self.play(FadeIn(w[1][1:3]), run_time=tracker.duration * 0.15)
            self.play(FadeIn(w[1][3:]), run_time=tracker.duration * 0.15)
        self.wipe()

        # same power
        L = VGroup(tex("2^2", r"\times", "3^2", size=92, colors={0: NUM_COLOR, 2: GOOD}),
                   tex("2", r"\cdot", "2", r"\cdot", "3", r"\cdot", "3", "=", "(", "2", r"\cdot", "3", ")", r"\cdot", "(", "2", r"\cdot", "3", ")", size=72,
                       colors={0: NUM_COLOR, 2: NUM_COLOR, 4: GOOD, 6: GOOD, 9: NUM_COLOR, 11: GOOD, 15: NUM_COLOR, 17: GOOD}),
                   tex(r"(2 \times 3)^2", "=", "6^2", "=", "36", size=84, colors={0: PURPLE, 2: PURPLE, 4: TARGET_COLOR})).arrange(DOWN, buff=0.85)
        with self.voiceover(file="s5_16", text="Sometimes the bases are different, but the power is the same, like two squared times three "
                            "squared. In a multiplication we can change the order, so we make two pairs of two times "
                            "three. That is six squared, which is thirty-six.") as tracker:
            self.wait(tracker.duration * 0.2)
            self.play(FadeIn(L[0]), run_time=tracker.duration * 0.15)
            self.wait(tracker.duration * 0.14)
            self.play(FadeIn(L[1]), run_time=tracker.duration * 0.18)
            self.wait(tracker.duration * 0.1)
            self.play(FadeIn(L[2]), run_time=tracker.duration * 0.15)
        self.wipe()
        x = VGroup(tex("2^3", r"\times", "3^2", size=100, colors={0: NUM_COLOR, 2: GOOD}), Text("no law: just calculate", font_size=42, color=MUTED),
                   tex(r"8 \times 9", "=", "72", size=84, colors={2: TARGET_COLOR})).arrange(DOWN, buff=0.75)
        with self.voiceover(file="s5_17", text="But if the bases and the powers are both different, no law helps. Two cubed "
                            "times three squared is simply eight times nine, which equals seventy-two.") as tracker:
            self.wait(tracker.duration * 0.2)
            self.play(FadeIn(x[1]), run_time=tracker.duration * 0.15)
            self.wait(tracker.duration * 0.1)
            self.play(FadeIn(x[0]), run_time=tracker.duration * 0.18)
            self.play(FadeIn(x[2]), run_time=tracker.duration * 0.2)
        self.wipe()

    # ==================================================================== short: (3+4)^2
    def square_of_sum(self):
        q = tex("(3+4)^2", "=", "3^2 + 4^2", r"\;?", size=120, colors={0: NUM_COLOR, 2: GOOD, 3: ACCENT})
        with self.voiceover(file="s5_18", text="Is three plus four, all squared, the same as three squared plus four squared?") as tracker:
            self.play(FadeIn(q), run_time=tracker.duration * 0.4)
        self.wipe(0.4)
        u = 0.7
        o = np.array([-5.4, -2.75, 0])

        def rect(x, y, w, h, c, s):
            r = Rectangle(width=w * u, height=h * u, stroke_color=c, stroke_width=5, fill_color=c, fill_opacity=0.25)
            r.move_to(o + np.array([(x + w / 2) * u, (y + h / 2) * u, 0]))
            return VGroup(r, tex(s, size=60).move_to(r))
        A, B = rect(0, 4, 3, 3, NUM_COLOR, "9"), rect(3, 0, 4, 4, GOOD, "16")
        C, D = rect(3, 4, 4, 3, ACCENT, "12"), rect(0, 0, 3, 4, ACCENT, "12")
        side = VGroup(*[tex(s, size=46, colors={0: MUTED}).move_to(o + np.array(p)) for s, p in
                        (("3", [1.5 * u, 7 * u + 0.35, 0]), ("4", [5 * u, 7 * u + 0.35, 0]), ("3", [-0.35, 5.5 * u, 0]), ("4", [-0.35, 2 * u, 0]))])
        t1 = tex(r"3^2 + 4^2", "=", "25", size=68, colors={2: GOOD}).move_to([3.4, 1.5, 0])
        t2 = tex(r"12 + 12", "=", "24", size=68, colors={0: ACCENT, 2: ACCENT}).move_to([3.4, 0, 0])
        t3 = tex(r"(3+4)^2", "=", "49", size=68, colors={2: TARGET_COLOR}).move_to([3.4, -1.5, 0])
        for t in (t2, t3):
            t.shift(RIGHT * (t1[1].get_x() - t[1].get_x()))
        with self.voiceover(file="s5_19", text="To check, let's draw a square with sides of three plus four. Inside it, we find a square of "
                            "three by three, which is nine, and a square of four by four, which is sixteen. Together, "
                            "they make twenty-five.") as tracker:
            frame = Square(7 * u, stroke_color=WHITE, stroke_width=5).move_to(o + np.array([3.5 * u, 3.5 * u, 0]))
            self.play(Create(frame), FadeIn(side), run_time=tracker.duration * 0.22)
            self.wait(tracker.duration * 0.1)
            self.play(FadeIn(A), run_time=tracker.duration * 0.13)
            self.wait(tracker.duration * 0.1)
            self.play(FadeIn(B), run_time=tracker.duration * 0.13)
            self.wait(tracker.duration * 0.08)
            self.play(FadeIn(t1), run_time=tracker.duration * 0.14)
        with self.voiceover(file="s5_20", text="But they don't fill the big square, because there are two more rectangles. Each one is three "
                            "times four, so together they add twenty-four, and the full area is forty-nine.") as tracker:
            self.play(FadeIn(C), FadeIn(D), run_time=tracker.duration * 0.25)
            self.wait(tracker.duration * 0.2)
            self.play(FadeIn(t2), run_time=tracker.duration * 0.18)
            self.play(FadeIn(t3), run_time=tracker.duration * 0.2)
        self.wipe(0.4)
        r = VGroup(tex("(3+4)^2", r"\neq", "3^2 + 4^2", size=110, colors={1: ACCENT}), tex("49", r"\neq", "25", size=90, colors={1: ACCENT}),
                   Text("a power does not split a sum", font_size=44, weight=BOLD)).arrange(DOWN, buff=0.65)
        with self.voiceover(file="s5_21", text="So they are not the same. A power can be shared over a multiplication, but never over an addition.") as tracker:
            self.play(FadeIn(r[:2]), run_time=tracker.duration * 0.25)
            self.wait(tracker.duration * 0.25)
            self.play(FadeIn(r[2]), run_time=tracker.duration * 0.25)
        self.wipe()

    # ==================================================================== short: power zero, negative powers
    def zero_and_negative(self):
        q = VGroup(self.ask("Why is"), tex("2^0", "=", "1", r"\;?", size=150, colors={0: PURPLE, 2: TARGET_COLOR, 3: ACCENT})).arrange(DOWN, buff=0.6)
        with self.voiceover(file="s5_22", text="Why is two to the power of zero equal to one?") as tracker:
            self.play(FadeIn(q), run_time=tracker.duration * 0.4)
        self.wipe(0.4)
        vals = [("2^3", "8"), ("2^2", "4"), ("2^1", "2"), ("2^0", "1"), ("2^{-1}", r"\tfrac{1}{2}"), ("2^{-2}", r"\tfrac{1}{4}")]
        ys = [2.45 - 1.05 * k for k in range(6)]
        rows = []
        for k, ((a, b), y) in enumerate(zip(vals, ys)):
            m = tex(a, "=", b, size=68 if k < 4 else 58, colors={0: PURPLE, 2: TARGET_COLOR if k >= 3 else WHITE}).move_to([0, y, 0])
            m.shift(LEFT * m[1].get_x())
            rows.append(m)

        def down(k):
            a = CurvedArrow([1.35, ys[k], 0], [1.35, ys[k + 1] + 0.1, 0], angle=-PI / 2, color=GOOD, stroke_width=5, tip_length=0.18)
            return VGroup(a, tex(r"\div 2", size=46, colors={0: GOOD}).next_to(a, RIGHT, buff=0.15))
        ar = [down(k) for k in range(5)]
        with self.voiceover(file="s5_23", text="Let's follow a pattern. Two cubed is eight, two squared is four, and two to the power of one "
                            "is two. So each time the power goes down by one, the result is divided by two.") as tracker:
            self.wait(tracker.duration * 0.12)
            for k in range(3):
                self.play(FadeIn(rows[k]), run_time=tracker.duration * 0.1)
                self.wait(tracker.duration * 0.05)
            self.wait(tracker.duration * 0.1)
            self.play(FadeIn(ar[0]), FadeIn(ar[1]), run_time=tracker.duration * 0.2)
        with self.voiceover(file="s5_24", text="If we continue in the same way, we divide two by two, which is one. So two to the power of "
                            "zero must be one.") as tracker:
            self.wait(tracker.duration * 0.12)
            self.play(FadeIn(ar[2]), run_time=tracker.duration * 0.15)
            self.wait(tracker.duration * 0.1)
            self.play(FadeIn(rows[3]), run_time=tracker.duration * 0.15)
            self.wait(tracker.duration * 0.15)
            self.play(Create(SurroundingRectangle(rows[3], color=TARGET_COLOR, buff=0.09, corner_radius=0.1, stroke_width=5)), run_time=tracker.duration * 0.15)
        with self.voiceover(file="s5_25", text="We can continue below zero too. If we divide one by two, we get one half, so that is two to "
                            "the power of minus one. And if we divide by two again, we get one quarter, which is two to "
                            "the power of minus two.") as tracker:
            self.wait(tracker.duration * 0.15)
            self.play(FadeIn(ar[3]), FadeIn(rows[4]), run_time=tracker.duration * 0.15)
            self.wait(tracker.duration * 0.3)
            self.play(FadeIn(ar[4]), FadeIn(rows[5]), run_time=tracker.duration * 0.15)
        self.wipe(0.4)
        e = VGroup(tex("5^{-2}", "=", r"\frac{1}{5^2}", "=", r"\frac{1}{25}", size=100, colors={0: PURPLE, 4: TARGET_COLOR}),
                   Text("minus in the power = one over", font_size=44, weight=BOLD)).arrange(DOWN, buff=0.8)
        with self.voiceover(file="s5_26", text="So a negative power doesn't give a negative number. It means one divided by the positive "
                            "power. For example, five to the power of minus two is one over five squared, which is one "
                            "over twenty-five.") as tracker:
            self.wait(tracker.duration * 0.25)
            self.play(FadeIn(e[1]), run_time=tracker.duration * 0.15)
            self.wait(tracker.duration * 0.08)
            self.play(FadeIn(e[0][:3]), run_time=tracker.duration * 0.2)
            self.wait(tracker.duration * 0.08)
            self.play(FadeIn(e[0][3:]), run_time=tracker.duration * 0.15)
        self.wipe()
        c = VGroup(tex(r"2^3 \div 2^3", "=", "2^{3-3}", "=", "2^0", size=84, colors={2: PURPLE, 4: PURPLE}),
                   tex(r"8 \div 8", "=", "1", size=84, colors={2: TARGET_COLOR}), Text("for every base except 0", font_size=40, color=MUTED)).arrange(DOWN, buff=0.8)
        with self.voiceover(file="s5_27", text="The law of division gives the same answer. For two cubed divided by two cubed, we subtract "
                            "the powers, and we get two to the power of zero. But eight divided by eight is one, so the "
                            "two answers agree. It works for every base except zero, because we can't divide by zero.") as tracker:
            self.wait(tracker.duration * 0.13)
            self.play(FadeIn(c[0][0]), run_time=tracker.duration * 0.1)
            self.wait(tracker.duration * 0.05)
            self.play(FadeIn(c[0][1:]), run_time=tracker.duration * 0.14)
            self.wait(tracker.duration * 0.06)
            self.play(FadeIn(c[1]), run_time=tracker.duration * 0.1)
            self.wait(tracker.duration * 0.16)
            self.play(FadeIn(c[2]), run_time=tracker.duration * 0.1)
        self.wipe()

    # ==================================================================== worked example: the laws together
    def example(self):
        L = VGroup(tex(r"2^4 \times 2^{-1} \div 2^2", size=92), tex("=", "2^{4 - 1 - 2}", size=92, colors={1: PURPLE}),
                   tex("=", "2^1", "=", "2", size=92, colors={1: PURPLE, 3: TARGET_COLOR})).arrange(DOWN, buff=0.75)
        x = L[0].get_left()[0] - 0.2
        for m in L[1:]:
            m.shift(RIGHT * (x - m[0].get_x()))
        L.move_to(ORIGIN)
        with self.voiceover(file="s5_53", text="Let's use these laws together in one example: two to the power of four, times two to the power "
                            "of minus one, divided by two squared. The base is always two, so we only work with the powers. Four "
                            "minus one is three, and three minus two is one, so the answer is two to the power of one, which is "
                            "simply two.") as tracker:
            self.wait(tracker.duration * 0.12)
            self.play(FadeIn(L[0]), run_time=tracker.duration * 0.12)
            self.wait(tracker.duration * 0.3)
            self.play(FadeIn(L[1]), run_time=tracker.duration * 0.12)
            self.wait(tracker.duration * 0.12)
            self.play(FadeIn(L[2]), run_time=tracker.duration * 0.12)
        self.wipe()

    # ==================================================================== order of operations with powers
    def order(self):
        names = [("brackets", TARGET_COLOR), ("powers", PURPLE), (r"\times \; \div", NUM_COLOR), (r"+ \; -", GOOD)]
        cards = VGroup(*[node(MathTex(t, font_size=60) if "\\" in t else Text(t, font_size=38, weight=BOLD), c, 2.7, 1.2) for t, c in names])
        row = VGroup()
        for k, c in enumerate(cards):
            row.add(c)
            if k < 3:
                row.add(MathTex(r"\to", font_size=56))
        row.arrange(RIGHT, buff=0.2).scale(0.9).move_to([0, 1.5, 0])
        e = tex(r"5 \times 2^3", "=", r"5 \times 8", "=", "40", size=88, colors={4: TARGET_COLOR}).move_to([0, -1.1, 0])
        with self.voiceover(file="s5_28", text="In video one point one, we learned the order of operations, and now we can add powers to it. "
                            "They come just after the brackets and before multiplication, because a power belongs only to "
                            "its own base. So for five times two cubed, we calculate two cubed first, which is eight, and "
                            "then five times eight is forty. If the order is not clear, I recommend that you go back and "
                            "watch that video.") as tracker:
            self.play(FadeIn(row[0]), FadeIn(row[3:]), FadeIn(self.see("Order", "1.1"), shift=LEFT * 0.3), run_time=tracker.duration * 0.1)
            self.wait(tracker.duration * 0.04)
            self.play(FadeIn(row[1:3], shift=DOWN * 0.3), run_time=tracker.duration * 0.08)
            self.wait(tracker.duration * 0.22)
            self.play(FadeIn(e[0]), run_time=tracker.duration * 0.07)
            self.wait(tracker.duration * 0.07)
            self.play(FadeIn(e[1:3]), run_time=tracker.duration * 0.07)
            self.wait(tracker.duration * 0.04)
            self.play(FadeIn(e[3:]), run_time=tracker.duration * 0.07)
        self.wipe()
        q = VGroup(tex("-3^2", size=150, colors={0: NUM_COLOR}), Text("or", font_size=50, color=MUTED), tex("(-3)^2", size=150, colors={0: GOOD}),
                   Text("?", font_size=90, weight=BOLD)).arrange(RIGHT, buff=0.8)
        with self.voiceover(file="s5_29", text="Are these two the same? Minus three squared, without brackets, and with brackets.") as tracker:
            self.play(FadeIn(q), run_time=tracker.duration * 0.3)
        self.wipe(0.4)
        a = VGroup(tex("-3^2", "=", r"-(3 \times 3)", "=", "-9", size=84, colors={0: NUM_COLOR, 4: ACCENT}),
                   tex("(-3)^2", "=", r"(-3) \times (-3)", "=", "+9", size=84, colors={0: GOOD, 4: GOOD})).arrange(DOWN, buff=1.1)
        a[0].shift(RIGHT * (a[1][1].get_x() - a[0][1].get_x()))
        a.move_to(ORIGIN)
        with self.voiceover(file="s5_30", text="Without brackets, the power touches only the three. So we calculate three times three first, "
                            "and the minus stays in front, which gives minus nine. With brackets, the minus is inside, so "
                            "we multiply minus three by minus three, and we get plus nine.") as tracker:
            self.play(FadeIn(a[0][:3]), run_time=tracker.duration * 0.25)
            self.wait(tracker.duration * 0.12)
            self.play(FadeIn(a[0][3:]), run_time=tracker.duration * 0.12)
            self.wait(tracker.duration * 0.05)
            self.play(FadeIn(a[1][:3]), run_time=tracker.duration * 0.2)
            self.wait(tracker.duration * 0.06)
            self.play(FadeIn(a[1][3:]), run_time=tracker.duration * 0.12)
        self.wipe()

    # ==================================================================== roots
    def roots(self):
        s = squares(5, 0.62).move_to([-3.4, 0, 0])
        qs = tex("?", size=70, colors={0: ACCENT}).next_to(s, DOWN, buff=0.25)
        five = tex("5", size=70, colors={0: TARGET_COLOR}).move_to(qs)
        t = VGroup(tex(r"\text{area} = 25", size=68), tex(r"\sqrt{25}", "=", "5", size=96, colors={0: PURPLE, 2: TARGET_COLOR}),
                   tex(r"5^2 = 25", size=68, colors={0: MUTED})).arrange(DOWN, buff=0.7).move_to([3.2, 0, 0])
        with self.voiceover(file="s5_31", text="We can go from the side of a square to its area. But can we go back? The area is twenty-five. What is the side?") as tracker:
            self.wait(tracker.duration * 0.35)
            self.play(FadeIn(s), FadeIn(t[0]), run_time=tracker.duration * 0.25)
            self.play(FadeIn(qs), run_time=tracker.duration * 0.15)
        with self.voiceover(file="s5_32", text="It is five, because five squared is twenty-five. So we say that five is the square root of "
                            "twenty-five, and a root does the opposite of a power.") as tracker:
            self.play(ReplacementTransform(qs, five), FadeIn(t[2]), run_time=tracker.duration * 0.2)
            self.wait(tracker.duration * 0.2)
            self.play(FadeIn(t[1]), run_time=tracker.duration * 0.25)
        self.wipe()
        c = iso_cube(2, 0.95).move_to([-3.4, 0, 0])
        t = VGroup(tex(r"\text{volume} = 8", size=68), tex(r"\sqrt[3]{8}", "=", "2", size=96, colors={0: PURPLE, 2: TARGET_COLOR}),
                   tex("2^3 = 8", size=68, colors={0: MUTED})).arrange(DOWN, buff=0.7).move_to([3.2, 0, 0])
        with self.voiceover(file="s5_33", text="It works in the same way for a cube. If the volume is eight, the side is two, because two "
                            "cubed is eight. So two is the cube root of eight, and the small three tells us which root it "
                            "is.") as tracker:
            self.play(FadeIn(c), run_time=tracker.duration * 0.15)
            self.play(FadeIn(t[0]), run_time=tracker.duration * 0.15)
            self.play(FadeIn(t[2]), run_time=tracker.duration * 0.15)
            self.wait(tracker.duration * 0.05)
            self.play(FadeIn(t[1]), run_time=tracker.duration * 0.2)
        self.wipe()
        t = VGroup(tex(r"5 \times 5", "=", "25", size=84, colors={0: GOOD}), tex(r"(-5) \times (-5)", "=", "25", size=84, colors={0: NUM_COLOR}),
                   tex(r"\sqrt{25}", "=", "5", r"\quad\text{the positive one}", size=84, colors={0: PURPLE, 2: TARGET_COLOR, 3: MUTED})).arrange(DOWN, buff=0.85)
        with self.voiceover(file="s5_34", text="There is one thing to be careful with. Five times five is twenty-five, but minus five times "
                            "minus five is twenty-five too, so twenty-five has two square roots. To avoid confusion, the "
                            "root sign always means the positive one.") as tracker:
            self.wait(tracker.duration * 0.08)
            self.play(FadeIn(t[0]), run_time=tracker.duration * 0.15)
            self.wait(tracker.duration * 0.05)
            self.play(FadeIn(t[1]), run_time=tracker.duration * 0.18)
            self.wait(tracker.duration * 0.25)
            self.play(FadeIn(t[2]), run_time=tracker.duration * 0.18)
        self.wipe()
        t = VGroup(tex(r"\sqrt[3]{-8}", "=", "-2", size=92, colors={0: PURPLE, 2: GOOD}),
                   tex(r"(-2) \times (-2) \times (-2)", "=", "-8", size=64, colors={0: MUTED, 1: MUTED, 2: MUTED})).arrange(DOWN, buff=0.45).move_to([0, 1.5, 0])
        b = VGroup(tex(r"\sqrt{-1}", "=", r"\;?", size=92, colors={0: PURPLE, 2: ACCENT}),
                   Text("no real number", font_size=42, weight=BOLD, color=ACCENT)).arrange(DOWN, buff=0.45).move_to([0, -1.2, 0])
        later = Text("new numbers for this: Complex numbers, a later lesson", font_size=30, color=MUTED).move_to([0, -3.3, 0])
        with self.voiceover(file="s5_35", text="What about the roots of negative numbers? The cube root of minus eight is minus two, because "
                            "minus two times minus two times minus two is minus eight. But minus one has no square root "
                            "among the real numbers, because a number times itself is never negative.") as tracker:
            self.wait(tracker.duration * 0.13)
            self.play(FadeIn(t[0]), run_time=tracker.duration * 0.12)
            self.wait(tracker.duration * 0.05)
            self.play(FadeIn(t[1]), run_time=tracker.duration * 0.13)
            self.wait(tracker.duration * 0.1)
            self.play(FadeIn(b[0]), run_time=tracker.duration * 0.1)
            self.wait(tracker.duration * 0.04)
            self.play(FadeIn(b[1]), run_time=tracker.duration * 0.1)
            self.wait(tracker.duration * 0.04)
            self.play(FadeIn(later), run_time=tracker.duration * 0.08)
        self.wipe()

    # ==================================================================== short: a power of one half
    def half_power(self):
        q = tex(r"9^{\frac{1}{2}}", "=", r"\;?", size=170, colors={0: PURPLE, 2: ACCENT})
        with self.voiceover(file="s5_37", text="What is nine to the power of one half?") as tracker:
            self.play(FadeIn(q), run_time=tracker.duration * 0.4)
        self.wipe(0.4)
        a = tex(r"9^{\frac{1}{2}}", r"\times", r"9^{\frac{1}{2}}", "=", r"9^{\frac{1}{2}+\frac{1}{2}}", "=", "9^1", "=", "9", size=84,
                colors={0: PURPLE, 2: PURPLE, 4: PURPLE, 6: PURPLE, 8: TARGET_COLOR}).move_to([0, 1.1, 0])
        b = Text("times itself, it gives 9", font_size=46, weight=BOLD).move_to([0, -1.2, 0])
        with self.voiceover(file="s5_38", text="We can't write nine half a time, so let's use the law of multiplication. If we multiply this "
                            "number by itself, we add the powers, and one half plus one half is one. So we get nine to "
                            "the power of one, which is nine.") as tracker:
            self.wait(tracker.duration * 0.28)
            self.play(FadeIn(a[:3]), run_time=tracker.duration * 0.18)
            self.wait(tracker.duration * 0.05)
            self.play(FadeIn(a[3:5]), run_time=tracker.duration * 0.15)
            self.play(FadeIn(a[5:]), run_time=tracker.duration * 0.15)
            self.play(FadeIn(b), run_time=tracker.duration * 0.1)
        self.wipe(0.4)
        r = tex(r"9^{\frac{1}{2}}", "=", r"\sqrt{9}", "=", "3", size=140, colors={0: PURPLE, 4: TARGET_COLOR})
        with self.voiceover(file="s5_39", text="So it is the number that gives nine when we multiply it by itself, and we already have a "
                            "name for that. It is the square root of nine, which is three.") as tracker:
            self.play(FadeIn(r[0]), run_time=tracker.duration * 0.1)
            self.wait(tracker.duration * 0.48)
            self.play(FadeIn(r[1:3]), run_time=tracker.duration * 0.14)
            self.wait(tracker.duration * 0.06)
            self.play(FadeIn(r[3:]), run_time=tracker.duration * 0.12)
        self.wipe()
        t = VGroup(tex(r"8^{\frac{1}{3}}", "=", r"\sqrt[3]{8}", "=", "2", size=96, colors={0: PURPLE, 4: TARGET_COLOR}),
                   tex(r"8^{\frac{2}{3}}", "=", r"\left(\sqrt[3]{8}\right)^2", "=", "2^2", "=", "4", size=96, colors={0: PURPLE, 6: TARGET_COLOR}))\
            .arrange(DOWN, buff=1.0, aligned_edge=LEFT)
        with self.voiceover(file="s5_40", text="In the same way, a power of one third is a cube root. And a power of two thirds? The bottom gives the root, and the top gives the "
                            "power. The cube root of eight is two, and two squared is four.") as tracker:
            self.play(FadeIn(t[0]), run_time=tracker.duration * 0.2)
            self.wait(tracker.duration * 0.1)
            self.play(FadeIn(t[1][0]), run_time=tracker.duration * 0.12)
            self.wait(tracker.duration * 0.1)
            self.play(FadeIn(t[1][1:3]), run_time=tracker.duration * 0.15)
            self.wait(tracker.duration * 0.08)
            self.play(FadeIn(t[1][3:]), run_time=tracker.duration * 0.15)
        self.wipe()

    # ==================================================================== surds
    def surds(self):
        t = VGroup(tex(r"\sqrt{50}", "=", r"\sqrt{25 \times 2}", size=88, colors={0: PURPLE}), tex("=", r"\sqrt{25} \times \sqrt{2}", size=88),
                   tex("=", r"5\sqrt{2}", size=88, colors={1: TARGET_COLOR})).arrange(DOWN, buff=0.7)
        t[1].shift(RIGHT * (t[0][1].get_x() - t[1][0].get_x()))
        t[2].shift(RIGHT * (t[0][1].get_x() - t[2][0].get_x()))
        with self.voiceover(file="s5_41", text="Because a root is a power, it can also be shared over a multiplication. The "
                            "square root of fifty is the square root of twenty-five, times the square root "
                            "of two. So we get five root two.") as tracker:
            self.wait(tracker.duration * 0.33)
            self.play(FadeIn(t[0]), run_time=tracker.duration * 0.15)
            self.wait(tracker.duration * 0.05)
            self.play(FadeIn(t[1]), run_time=tracker.duration * 0.2)
            self.play(FadeIn(t[2]), run_time=tracker.duration * 0.15)
        self.wipe()
        t = VGroup(tex(r"5\sqrt{2}", r"\quad\text{exact}", size=88, colors={0: TARGET_COLOR, 1: GOOD}),
                   tex("7.071", r"\quad\text{rounded}", size=88, colors={1: MUTED}), Text("surd", font_size=56, weight=BOLD, color=PURPLE)).arrange(DOWN, buff=0.75)
        t[2].move_to([0, 2.3, 0])
        t[:2].move_to([0, -0.2, 0])
        with self.voiceover(file="s5_42", text="In the last video, we saw that the square root of two is not a fraction. A root like this is "
                            "called a surd, and we often keep it as it is, because it is exact, and seven point zero "
                            "seven one is only a rounded value.") as tracker:
            self.play(FadeIn(t[0][0]), FadeIn(self.see("Irrational", "1.4"), shift=LEFT * 0.3), run_time=tracker.duration * 0.1)
            self.wait(tracker.duration * 0.2)
            self.play(FadeIn(t[2]), run_time=tracker.duration * 0.1)
            self.wait(tracker.duration * 0.16)
            self.play(FadeIn(t[0][1]), run_time=tracker.duration * 0.1)
            self.wait(tracker.duration * 0.08)
            self.play(FadeIn(t[1]), run_time=tracker.duration * 0.12)
        self.wipe()
        t = VGroup(tex(r"\sqrt{9 + 16}", "=", r"\sqrt{25}", "=", "5", size=88, colors={4: GOOD}),
                   tex(r"\sqrt{9} + \sqrt{16}", "=", "3 + 4", "=", "7", size=88, colors={4: ACCENT})).arrange(DOWN, buff=1.1)
        with self.voiceover(file="s5_43", text="And like powers, a root is never shared over an addition. The square root of "
                            "nine plus sixteen is the square root of twenty-five, which is five. It is not "
                            "three plus four.") as tracker:
            self.wait(tracker.duration * 0.3)
            self.play(FadeIn(t[0][:3]), run_time=tracker.duration * 0.2)
            self.play(FadeIn(t[0][3:]), run_time=tracker.duration * 0.15)
            self.play(FadeIn(t[1]), run_time=tracker.duration * 0.2)
        self.wipe()

    # ==================================================================== worked example
    def resistor(self):
        zz = [[-2.4, 0, 0], [-0.9, 0, 0]] + [[-0.9 + 0.3 * (i + 0.5), 0.32 * (-1) ** i, 0] for i in range(6)] + [[0.9, 0, 0], [2.4, 0, 0]]
        res = VMobject(color=TARGET_COLOR, stroke_width=6).set_points_as_corners(zz).move_to([-4.0, 1.9, 0])
        rl = tex(r"R = 12\,\Omega", size=54, colors={0: TARGET_COLOR}).next_to(res, DOWN, buff=0.35)
        f = tex("P", "=", r"\frac{V^2}{R}", size=88, colors={0: GOOD}).move_to([2.6, 1.6, 0])
        with self.voiceover(file="s5_44", text="Engineers use powers every day. For example, the electrical power in a resistor is the "
                            "voltage squared, divided by the resistance. Let's take a resistor of twelve ohms.") as tracker:
            self.wait(tracker.duration * 0.2)
            self.play(Create(res), run_time=tracker.duration * 0.15)
            self.play(FadeIn(f), run_time=tracker.duration * 0.2)
            self.wait(tracker.duration * 0.2)
            self.play(FadeIn(rl), run_time=tracker.duration * 0.12)
        rows = VGroup(tex(r"V = 6\,\mathrm{V}", r"\quad P = \frac{6^2}{12} = \frac{36}{12} =", r"3\,\mathrm{W}", size=56, colors={0: NUM_COLOR, 2: GOOD}),
                      tex(r"V = 12\,\mathrm{V}", r"\quad P = \frac{12^2}{12} = \frac{144}{12} =", r"12\,\mathrm{W}", size=56, colors={0: NUM_COLOR, 2: GOOD}))
        rows.arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to([0, -1.7, 0])
        with self.voiceover(file="s5_45", text="With six volts, we get thirty-six over twelve, which is three watts. With "
                            "twelve volts, one hundred forty-four over twelve, which gives twelve watts. "
                            "The voltage is two times bigger, but the power is four times bigger.") as tracker:
            self.play(FadeIn(rows[0]), run_time=tracker.duration * 0.2)
            self.wait(tracker.duration * 0.1)
            self.play(FadeIn(rows[1]), run_time=tracker.duration * 0.2)
        self.wipe()
        L = VGroup(tex(r"27", "=", r"\frac{V^2}{12}", size=76, colors={0: GOOD}), tex("V^2", "=", r"27 \times 12 = 324", size=76, colors={0: NUM_COLOR}),
                   tex("V", "=", r"\sqrt{324}", "=", r"18\,\mathrm{V}", size=76, colors={0: NUM_COLOR, 4: TARGET_COLOR})).arrange(DOWN, buff=0.6).move_to([0, -0.2, 0])
        for m in L:
            m.shift(RIGHT * (-1.6 - m[1].get_x()))
        with self.voiceover(file="s5_46", text="We can also go the other way. If we want twenty-seven watts, the voltage squared must be "
                            "twenty-seven times twelve, which is three hundred twenty-four. So we take the square root, "
                            "and we get eighteen volts.") as tracker:
            self.wait(tracker.duration * 0.1)
            self.play(FadeIn(L[0]), run_time=tracker.duration * 0.13)
            self.wait(tracker.duration * 0.08)
            self.play(FadeIn(L[1]), run_time=tracker.duration * 0.2)
            self.wait(tracker.duration * 0.2)
            self.play(FadeIn(L[2]), run_time=tracker.duration * 0.15)
        self.wipe()

    # ==================================================================== revision map
    def revision(self):
        """Everything from this video on one page (also the PNG for the students)."""
        r = RevisionMap(5)
        with self.voiceover(file="s5_54", text="Now, let's revise everything on one page. A power is a repeated multiplication. When the base "
                            "is the same, we add the powers to multiply, and we subtract them to divide.") as tracker:
            self.play(FadeOut(self.header), FadeIn(r.root, scale=0.8), run_time=tracker.duration * 0.14)
            self.show_cards(r, tracker, ((0.08, 0), (0.1, 1)))
        self.header = None
        with self.voiceover(file="s5_55", text="When the power is the same, we can multiply the bases, but we can't share a power over an "
                            "addition. A power of zero gives one, and a negative power means one divided by the positive "
                            "power.") as tracker:
            self.show_cards(r, tracker, ((0.02, 2), (0.36, 3)))
        with self.voiceover(file="s5_56", text="A root does the opposite of a power. It is also a power, written with a fraction: the bottom "
                            "gives the root, and the top gives the power.") as tracker:
            self.show_cards(r, tracker, ((0.02, 4), (0.16, 5)))
        with self.voiceover(file="s5_57", text="A surd is a root that we keep exact. And remember the common mistakes: minus three squared needs "
                            "brackets if the minus is part of the base, and when we add the powers, the base doesn't "
                            "change.") as tracker:
            self.show_cards(r, tracker, ((0.02, 6), (0.12, 7)))
        with self.voiceover(file="s5_58", text="You can download this map as an image, and the link is in the description.") as tracker:
            self.play(r.root[0].animate.set_stroke(TARGET_COLOR, 6), run_time=tracker.duration * 0.3)
        self.wait(2)
        self.wipe()

    # ==================================================================== back to the map
    def recap(self):
        m = ArithmeticMap(done=4)
        with self.voiceover(file="s5_47", text="This is where we are in the series. We now know how powers and roots work, and there are "
                            "only two topics left.") as tracker:
            self.play(FadeIn(m.shown), run_time=tracker.duration * 0.15)
            self.play(*m.light(4), run_time=tracker.duration * 0.12)
            self.play(Write(m.rules[4]), run_time=tracker.duration * 0.3)
        self.wipe()
        e = VGroup(tex(r"150\,000\,000\,000\,\mathrm{m}", size=96, colors={0: TARGET_COLOR}), Text("from the Earth to the Sun", font_size=40, color=MUTED))\
            .arrange(DOWN, buff=0.4).move_to([0, 0.9, 0])
        a = Text("standard form", font_size=54, weight=BOLD, color=ORANGE).move_to([0, -2.0, 0])
        with self.voiceover(file="s5_48", text="Now, think about the distance to the Sun. It is about one hundred fifty billion metres, and "
                            "with all these zeros, it is hard to read. Powers can help us write it in a shorter way, "
                            "called standard form, which we will see in the next video.") as tracker:
            self.wait(tracker.duration * 0.1)
            self.play(FadeIn(e), run_time=tracker.duration * 0.14)
            self.wait(tracker.duration * 0.52)
            self.play(FadeIn(a, shift=UP * 0.2), run_time=tracker.duration * 0.1)
        # stays on screen for YouTube's end screen
        self.play(FadeIn(Text("next video: Arithmetic 1.6", font_size=34, color=MUTED).move_to([0, -2.9, 0])), run_time=0.5)
        like, sub = self.like_subscribe()
        with self.voiceover(file="s5_59", text="If powers and roots make more sense to you now, hit the like button. And subscribe if you want "
                            "to follow the next video, because we will use powers of ten to write very big and very small "
                            "numbers.") as tracker:
            self.wait(tracker.duration * 0.22)
            self.play(FadeIn(like, scale=0.8), run_time=tracker.duration * 0.08)
            self.wait(tracker.duration * 0.08)
            self.play(FadeIn(sub, scale=0.8), run_time=tracker.duration * 0.08)
        self.wait(6)
        self.wipe(0.6)
