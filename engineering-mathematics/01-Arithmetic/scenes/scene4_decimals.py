"""
Episode 1 - Arithmetic | Scene 4: Decimals

Render from the project root (Manim-Videos/):
    make scene SERIES=engmath EP=01 S=4          # quick preview, 480p
    make scene SERIES=engmath EP=01 S=4 Q=h      # final quality, 1080p60
"""
from manim import *
from manim_voiceover import VoiceoverScene

from style import *
from voice import RecordedVoice
from arith import *


class Decimals(Lesson, VoiceoverScene):
    def construct(self):
        self.camera.background_color = BG
        self.set_speech_service(RecordedVoice())
        self.header = section_header("4 · Decimals")
        self.intro()
        self.places()
        self.compare()
        self.by_hand()
        self.calculate()
        self.product()
        self.divide()
        self.rounding()
        self.why_repeat()
        self.to_fraction()
        self.nines()
        self.irrational()
        self.real_numbers()
        self.revision()
        self.recap()

    # ==================================================================== welcome, and the last video
    def intro(self):
        series = Text("Arithmetic 1.4", font_size=44, color=MUTED).move_to([0, 1.3, 0])
        title = Text("Decimals", font_size=84, weight=BOLD, color=ACCENT).move_to([0, -0.2, 0])
        with self.voiceover(file="s4_01", text="Welcome to the Arithmetic series. Today, we are going to explain "
                            "decimals.") as tracker:
            self.play(FadeIn(series), run_time=tracker.duration * 0.2)
            self.wait(tracker.duration * 0.4)
            self.play(FadeIn(title, scale=0.9), run_time=tracker.duration * 0.25)
        self.play(FadeOut(title), FadeOut(series), FadeIn(self.header), run_time=0.5)

        last = node("last video: Fractions", GOOD, 6.4, 1.0, 38).move_to([0, 2.0, 0])
        e = tex(r"\frac{3}{4}", "=", "0.75", size=96, colors={0: GOOD, 2: ACCENT}).move_to([0, -0.15, 0])
        uses = VGroup(*[node(n, c, 3.4, 0.95, 38) for n, c in
                        (("compare", NUM_COLOR), ("calculate", TARGET_COLOR), ("round", PURPLE))])
        uses.arrange(RIGHT, buff=0.5).move_to([0, -2.2, 0])
        with self.voiceover(file="s4_50", text="In the last video, we learned to calculate with fractions. In this video, we "
                            "write them in another way, as decimals. It makes them easy to compare, to calculate with, "
                            "and to round.") as tracker:
            self.play(FadeIn(last), run_time=tracker.duration * 0.1)
            self.play(FadeIn(e[0]), run_time=tracker.duration * 0.1)
            self.wait(tracker.duration * 0.18)
            self.play(FadeIn(e[1:]), run_time=tracker.duration * 0.12)
            self.wait(tracker.duration * 0.13)
            for u in uses:
                self.play(FadeIn(u), run_time=tracker.duration * 0.08)
                self.wait(tracker.duration * 0.02)
        self.wipe()

    # ==================================================================== decimal places
    def places(self):
        xs = [-5.6, -3.4, -1.3, 1.1, 3.2, 5.6]
        names = ["hundreds", "tens", "units", "tenths", "hundredths", "thousandths"]
        vals = ["100", "10", "1", r"\frac{1}{10}", r"\frac{1}{100}", r"\frac{1}{1000}"]
        cols = [MUTED, MUTED, WHITE, NUM_COLOR, GOOD, PURPLE]
        top = VGroup(*[Text(n, font_size=26, color=c).move_to([x, 2.1, 0]) for n, x, c in zip(names, xs, cols)])
        mid = VGroup(*[tex(v, size=60, colors={0: c}).move_to([x, 0.9, 0]) for v, x, c in zip(vals, xs, cols)])

        def step(i):
            a = CurvedArrow([xs[i] + 0.15, -0.05, 0], [xs[i + 1] - 0.15, -0.05, 0], angle=PI / 2, color=TARGET_COLOR,
                            stroke_width=4, tip_length=0.18)
            return VGroup(a, tex(r"\div 10", size=34, colors={0: TARGET_COLOR}).next_to(a, DOWN, buff=0.08))
        steps = [step(i) for i in range(5)]
        with self.voiceover(file="s4_02", text="We know place value: hundreds, tens, units. Each time we move one place to "
                            "the right, the value is divided by ten.") as tracker:
            self.play(FadeIn(top[:3]), FadeIn(mid[:3]), run_time=tracker.duration * 0.3)
            self.wait(tracker.duration * 0.2)
            self.play(FadeIn(steps[0]), FadeIn(steps[1]), run_time=tracker.duration * 0.3)
        point = Dot([0, 0.6, 0], radius=0.11, color=ACCENT)
        with self.voiceover(file="s4_03", text="But why stop at the units? Go one more place to the right, and divide by ten "
                            "again. Tenths. Then hundredths. Then thousandths.") as tracker:
            self.wait(tracker.duration * 0.35)
            for i in range(3, 6):
                self.play(FadeIn(steps[i - 1]), FadeIn(top[i]), FadeIn(mid[i]), run_time=tracker.duration * 0.15)
                self.wait(tracker.duration * 0.03)
        ds = VGroup(*[Text(d, font_size=80, weight=BOLD, color=c).move_to([x, -2.3, 0]) for d, x, c in
                      zip("3125", xs[2:], cols[2:])])
        pt = Dot([0, -2.65, 0], radius=0.12, color=ACCENT)
        with self.voiceover(file="s4_04", text="The decimal point separates the whole part from the small parts. So three "
                            "point one two five is three units, one tenth, two hundredths, and five thousandths.") as tracker:
            self.play(FadeIn(point, scale=2), run_time=tracker.duration * 0.15)
            self.wait(tracker.duration * 0.15)
            self.play(FadeIn(ds[0]), FadeIn(pt), run_time=tracker.duration * 0.15)
            for d in ds[1:]:
                self.play(FadeIn(d, shift=DOWN * 0.2), run_time=tracker.duration * 0.13)
        self.wipe()

        def zoom(a, b, y, dec, hi):
            ln = Line([-5.2, y, 0], [5.2, y, 0], color=MUTED, stroke_width=4)
            g = VGroup(ln)
            for i in range(11):
                x = -5.2 + 1.04 * i
                g.add(Line([x, y - 0.12, 0], [x, y + 0.12, 0], color=MUTED, stroke_width=3))
                if i in (0, 5, 10) or i in hi:
                    v = a + (b - a) * i / 10
                    g.add(Text(f"{v:.{dec}f}", font_size=28, color=TARGET_COLOR if i in hi else WHITE).move_to([x, y - 0.45, 0]))
            return g
        z1, z2, z3 = zoom(3, 4, 2.0, 1, (1, 2)), zoom(3.1, 3.2, 0.0, 2, (2, 3)), zoom(3.12, 3.13, -2.0, 3, (5,))

        def cone(i, y1, y2):
            x = -5.2 + 1.04 * i
            return Polygon([x, y1 - 0.65, 0], [x + 1.04, y1 - 0.65, 0], [5.2, y2 + 0.2, 0], [-5.2, y2 + 0.2, 0], stroke_width=0,
                           fill_color=TARGET_COLOR, fill_opacity=0.12)
        end = Dot([0, -2.0, 0], radius=0.17, color=ACCENT)
        with self.voiceover(file="s4_05", text="On the number line, each new digit works like a zoom. Three point one two five is "
                            "somewhere between three point one and three point two. If we zoom in there, it is between "
                            "three point one two and three point one three. And if we zoom in once more, we find it "
                            "exactly in the middle.") as tracker:
            self.play(FadeIn(z1), run_time=tracker.duration * 0.2)
            self.wait(tracker.duration * 0.15)
            self.play(FadeIn(cone(1, 2.0, 0.0)), FadeIn(z2), run_time=tracker.duration * 0.2)
            self.wait(tracker.duration * 0.12)
            self.play(FadeIn(cone(2, 0.0, -2.0)), FadeIn(z3), run_time=tracker.duration * 0.15)
            self.play(FadeIn(end, scale=2), run_time=tracker.duration * 0.08)
        self.wipe()

    # ==================================================================== short: which is bigger
    def compare(self):
        lead = VGroup(Text("the question from the last video", font_size=44, weight=BOLD),
                      Text("which fraction is bigger?", font_size=44, color=TARGET_COLOR)).arrange(DOWN, buff=0.5)
        with self.voiceover(file="s4_51", text="At the end of the last video, we asked which of two fractions is bigger. Now we "
                            "can answer.") as tracker:
            self.play(FadeIn(lead[0]), run_time=tracker.duration * 0.25)
            self.wait(tracker.duration * 0.15)
            self.play(FadeIn(lead[1]), run_time=tracker.duration * 0.2)
        self.wipe(0.4)
        q = VGroup(tex(r"\frac{5}{8}", size=150, colors={0: NUM_COLOR}), Text("or", font_size=50, color=MUTED),
                   tex(r"\frac{7}{11}", size=150, colors={0: GOOD}), Text("?", font_size=90, weight=BOLD)).arrange(RIGHT, buff=0.8)
        with self.voiceover(file="s4_06", text="Which one is bigger, five eighths or seven elevenths?") as tracker:
            self.play(FadeIn(q), run_time=tracker.duration * 0.5)
        self.wipe(0.4)
        a = tex(r"\frac{5}{8}", r"= 5 \div 8 =", "0.625", size=80, colors={0: NUM_COLOR, 2: NUM_COLOR}).move_to([0, 1.4, 0])
        b = tex(r"\frac{7}{11}", r"= 7 \div 11 =", r"0.636\ldots", size=80, colors={0: GOOD, 2: GOOD}).move_to([0, -1.4, 0])
        with self.voiceover(file="s4_07", text="A fraction is a division, so let's divide. Five divided by eight is zero point "
                            "six two five.") as tracker:
            self.wait(tracker.duration * 0.25)
            self.play(FadeIn(a[:2]), run_time=tracker.duration * 0.25)
            self.play(FadeIn(a[2]), run_time=tracker.duration * 0.25)
        with self.voiceover(file="s4_08", text="Seven divided by eleven is zero point six three six, and it goes on.") as tracker:
            self.play(FadeIn(b[:2]), run_time=tracker.duration * 0.3)
            self.play(FadeIn(b[2]), run_time=tracker.duration * 0.35)
        self.wipe(0.4)

        def digits(s, y):
            return VGroup(*[Text(c, font_size=96, weight=BOLD).move_to([-3.0 + 1.35 * i - (0.35 if i > 1 else 0), y - (0.32 if c == "." else 0), 0])
                            for i, c in enumerate(s)])
        da, db = digits("0.625", 1.2), digits("0.636", -0.9)
        la, lb = tex(r"\frac{5}{8}", size=60, colors={0: NUM_COLOR}).move_to([-5.2, 1.2, 0]), \
            tex(r"\frac{7}{11}", size=60, colors={0: GOOD}).move_to([-5.2, -0.9, 0])

        def box(i, c):
            return RoundedRectangle(width=1.15, height=3.7, corner_radius=0.2, color=c, stroke_width=5)\
                .move_to([da[i].get_x(), 0.15, 0])
        b1, b2 = box(2, MUTED), box(3, TARGET_COLOR)
        r = tex(r"\frac{7}{11}", ">", r"\frac{5}{8}", size=66, colors={0: GOOD, 2: NUM_COLOR}).move_to([5.0, 0.15, 0])
        with self.voiceover(file="s4_09", text="Now compare the digits from the left. The first one is the same: six and six. The "
                            "second one: two and three. Three is bigger, so seven elevenths is bigger.") as tracker:
            self.play(FadeIn(da), FadeIn(db), FadeIn(la), FadeIn(lb), run_time=tracker.duration * 0.2)
            self.play(Create(b1), run_time=tracker.duration * 0.15)
            self.wait(tracker.duration * 0.12)
            self.play(ReplacementTransform(b1, b2), run_time=tracker.duration * 0.12)
            self.wait(tracker.duration * 0.05)
            self.play(db[3].animate.set_color(GOOD), FadeIn(r), run_time=tracker.duration * 0.18)
        self.wipe()
        m = Text("longer is not always bigger", font_size=46, weight=BOLD, color=ACCENT).move_to([0, 1.8, 0])
        e = tex("0.45", ">", "0.398", size=120, colors={0: GOOD}).move_to([0, -0.4, 0])
        with self.voiceover(file="s4_10", text="A common mistake: a longer decimal is not always bigger. Zero point four five is "
                            "bigger than zero point three nine eight, because four tenths is more than three "
                            "tenths.") as tracker:
            self.play(FadeIn(m), run_time=tracker.duration * 0.25)
            self.wait(tracker.duration * 0.1)
            self.play(FadeIn(e), run_time=tracker.duration * 0.25)
        self.wipe()

    # ==================================================================== division by hand, and back
    def by_hand(self):
        rows = [(r"50 \div 8", "6", "2"), (r"20 \div 8", "2", "4"), (r"40 \div 8", "5", "0")]
        head = tex(r"5 \div 8 =", r"0.", "6", "2", "5", size=88, colors={2: NUM_COLOR, 3: GOOD, 4: PURPLE}).move_to([0, 2.3, 0])
        cols = [NUM_COLOR, GOOD, PURPLE]
        R = VGroup()
        for k, (d, q, r) in enumerate(rows):
            g = VGroup(tex(d, "=", q, size=64, colors={2: cols[k]}).move_to([-2.0, 0.6 - 1.2 * k, 0]),
                       tex(r"\text{remainder}", r"\;" + r, size=52, colors={0: MUTED}).move_to([3.0, 0.6 - 1.2 * k, 0]))
            R.add(g)
        with self.voiceover(file="s4_11", text="How do we find these digits by hand? Five is smaller than eight, so we write zero, "
                            "and the point. Then, at each step, we add a zero to the remainder and divide.") as tracker:
            self.play(FadeIn(head[0]), run_time=tracker.duration * 0.25)
            self.wait(tracker.duration * 0.15)
            self.play(FadeIn(head[1]), run_time=tracker.duration * 0.15)
        with self.voiceover(file="s4_12", text="Fifty divided by eight is six, remainder two. Twenty divided by eight is two, "
                            "remainder four. Forty divided by eight is five, and this time the remainder is zero, so "
                            "the division stops, and five eighths is exactly zero point six two five.") as tracker:
            for k in range(3):
                self.play(FadeIn(R[k]), run_time=tracker.duration * 0.08)
                self.play(TransformFromCopy(R[k][0][2], head[2 + k]), run_time=tracker.duration * 0.06)
                self.wait(tracker.duration * 0.05)
            self.wait(tracker.duration * 0.1)
            self.play(Create(SurroundingRectangle(head, color=TARGET_COLOR, buff=0.25, corner_radius=0.15, stroke_width=4)),
                      run_time=tracker.duration * 0.1)
        self.wipe()
        f = tex("0.375", "=", r"\frac{375}{1000}", "=", r"\frac{3}{8}", size=100, colors={0: NUM_COLOR, 4: TARGET_COLOR})
        n = tex(r"\div\,125", size=48, colors={0: MUTED}).next_to(f[3], UP, buff=0.9)
        with self.voiceover(file="s4_13", text="Going back is easy when the decimal stops. Zero point three seven five is "
                            "three hundred seventy-five thousandths. Divide the top and the bottom by one "
                            "hundred twenty-five, and we get three eighths.") as tracker:
            self.wait(tracker.duration * 0.2)
            self.play(FadeIn(f[0]), run_time=tracker.duration * 0.12)
            self.play(FadeIn(f[1:3]), run_time=tracker.duration * 0.2)
            self.wait(tracker.duration * 0.05)
            self.play(FadeIn(n), run_time=tracker.duration * 0.12)
            self.play(FadeIn(f[3:]), run_time=tracker.duration * 0.15)
        self.wipe()

    # ==================================================================== calculating with decimals
    def calculate(self):
        t = Text("add and subtract: points in one column", font_size=42, weight=BOLD).move_to([0, 2.5, 0])
        X = {"u": -1.7, ".": -0.85, "t": 0.0, "h": 2.1}        # columns: units, point, tenths, hundredths

        def row(digits, y, col=WHITE):
            return VGroup(*[Dot([X["."], y - 0.36, 0], radius=0.09, color=ACCENT) if k == "." else
                            Text(d, font_size=84, weight=BOLD, color=col).move_to([X[k], y, 0])
                            for k, d in zip("u.th", digits)])
        r1, r2, r3 = row("2.5", 0.75), row("0.75", -0.65), row("3.25", -2.55, TARGET_COLOR)
        names = VGroup(*[Text(n, font_size=26, color=c).move_to([X[k], 1.65, 0]) for n, k, c in
                         (("units", "u", MUTED), ("tenths", "t", NUM_COLOR), ("hundredths", "h", GOOD))])
        guide = DashedLine([X["."], 1.45, 0], [X["."], -3.1, 0], color=ACCENT, stroke_width=3, dash_length=0.12).set_opacity(0.6)
        plus = tex("+", size=84).move_to([-3.1, -0.65, 0])
        bar = Line([-3.5, -1.6, 0], [2.9, -1.6, 0], stroke_width=5)
        zero = Text("0", font_size=84, weight=BOLD, color=MUTED).move_to([X["h"], 0.75, 0])
        with self.voiceover(file="s4_52", text="Now, let's calculate with decimals. To add or subtract, write the points in one "
                            "column. Then tenths go with tenths, and hundredths go with hundredths.") as tracker:
            self.wait(tracker.duration * 0.2)
            self.play(FadeIn(t), run_time=tracker.duration * 0.12)
            self.wait(tracker.duration * 0.06)
            self.play(Create(guide), run_time=tracker.duration * 0.12)
            self.wait(tracker.duration * 0.06)
            self.play(FadeIn(names[:2]), run_time=tracker.duration * 0.12)
            self.wait(tracker.duration * 0.08)
            self.play(FadeIn(names[2]), run_time=tracker.duration * 0.1)
        with self.voiceover(file="s4_53", text="Two point five, plus zero point seven five. There are no hundredths in two point "
                            "five, so we write a zero there. Then we add as usual, and we get three point two "
                            "five.") as tracker:
            self.play(FadeIn(r1), run_time=tracker.duration * 0.09)
            self.wait(tracker.duration * 0.03)
            self.play(FadeIn(plus), FadeIn(r2), run_time=tracker.duration * 0.1)
            self.wait(tracker.duration * 0.24)
            self.play(FadeIn(zero, scale=1.5), run_time=tracker.duration * 0.09)
            self.wait(tracker.duration * 0.08)
            self.play(Create(bar), run_time=tracker.duration * 0.07)
            self.play(LaggedStart(*[FadeIn(r3[i]) for i in (3, 2, 1, 0)], lag_ratio=0.4), run_time=tracker.duration * 0.2)
        self.wipe()

    # ==================================================================== short: 0.3 x 0.2
    def product(self):
        q = tex(r"0.3 \times 0.2", "=", "0.6", size=130, colors={2: ACCENT}).move_to([0, 0.7, 0])
        small = VGroup(Text("the answer must be", font_size=42), tex("< 0.3", size=66, colors={0: GOOD})).arrange(RIGHT, buff=0.35)
        small.move_to([0, -1.4, 0])
        with self.voiceover(file="s4_54", text="What is zero point three times zero point two? Many people say zero point six, "
                            "because three times two is six. But this can't be right: we take only a small part of zero "
                            "point three, so the answer must be smaller than zero point three.") as tracker:
            self.play(FadeIn(q[0]), run_time=tracker.duration * 0.1)
            self.wait(tracker.duration * 0.1)
            self.play(FadeIn(q[1:]), run_time=tracker.duration * 0.08)
            self.wait(tracker.duration * 0.18)
            self.play(Create(Cross(q[2], stroke_color=ACCENT, stroke_width=7)), run_time=tracker.duration * 0.07)
            self.wait(tracker.duration * 0.2)
            self.play(FadeIn(small), run_time=tracker.duration * 0.08)
        self.wipe(0.4)
        L = VGroup(tex(r"0.3 \times 0.2", "=", r"\frac{3}{10}", r"\times", r"\frac{2}{10}", size=92, colors={2: NUM_COLOR, 4: TARGET_COLOR}),
                   tex(r"\phantom{0.3 \times 0.2}", "=", r"\frac{6}{100}", "=", "0.06", size=92, colors={2: GOOD, 4: GOOD}))
        L.arrange(DOWN, buff=0.7, aligned_edge=LEFT)
        L[1].shift(RIGHT * (L[0][1].get_x() - L[1][1].get_x()))
        with self.voiceover(file="s4_55", text="To find the right answer, let's write them as fractions: three tenths times two tenths. "
                            "We multiply the tops, and we multiply the bottoms, which gives six hundredths, or zero "
                            "point zero six.") as tracker:
            self.play(FadeIn(L[0][0]), run_time=tracker.duration * 0.1)
            self.wait(tracker.duration * 0.12)
            self.play(FadeIn(L[0][1:]), run_time=tracker.duration * 0.15)
            self.wait(tracker.duration * 0.24)
            self.play(FadeIn(L[1][1:3]), run_time=tracker.duration * 0.15)
            self.wait(tracker.duration * 0.05)
            self.play(FadeIn(L[1][3:]), run_time=tracker.duration * 0.12)
        self.wipe(0.4)

        s, c0 = 0.47, np.array([-2.35, 2.3, 0])                # one small square, top left corner of the big one
        cell = lambda w, h: Rectangle(width=w * s, height=h * s, stroke_width=0).move_to(c0 + np.array([w * s / 2, -h * s / 2, 0]))
        big = cell(10, 10).set_stroke(WHITE, 4)
        grid = VGroup(*[Line(c0 + [k * s, 0, 0], c0 + [k * s, -10 * s, 0], color=MUTED, stroke_width=1.5) for k in range(1, 10)],
                      *[Line(c0 + [0, -k * s, 0], c0 + [10 * s, -k * s, 0], color=MUTED, stroke_width=1.5) for k in range(1, 10)])
        wide, tall = cell(3, 10).set_fill(NUM_COLOR, 0.35), cell(10, 2).set_fill(TARGET_COLOR, 0.35)
        both = cell(3, 2).set_fill(GOOD, 1).set_stroke(WHITE, 4)
        lw = tex("0.3", size=54, colors={0: NUM_COLOR}).move_to(c0 + [1.5 * s, 0.35, 0])
        lt = tex("0.2", size=54, colors={0: TARGET_COLOR}).move_to(c0 + [-0.55, -s, 0])
        res = tex("6", r"\text{ out of } 100 =", "0.06", size=62, colors={0: GOOD, 2: GOOD}).move_to([0, -3.1, 0])
        with self.voiceover(file="s4_56", text="Here is the picture. Cut a square into one hundred small squares. Take three tenths of "
                            "the width, and two tenths of the height. They share six small squares, out of one "
                            "hundred.") as tracker:
            self.play(FadeIn(big), run_time=tracker.duration * 0.1)
            self.play(FadeIn(grid), run_time=tracker.duration * 0.17)
            self.wait(tracker.duration * 0.09)
            self.play(FadeIn(wide), FadeIn(lw), run_time=tracker.duration * 0.1)
            self.wait(tracker.duration * 0.06)
            self.play(FadeIn(tall), FadeIn(lt), run_time=tracker.duration * 0.1)
            self.wait(tracker.duration * 0.06)
            self.play(FadeIn(both), run_time=tracker.duration * 0.1)
            self.play(FadeIn(res), run_time=tracker.duration * 0.12)
        self.wipe(0.4)
        r = VGroup(tex(r"3 \times 2 = 6", size=84),
                   tex("0.3", r"\times", "0.2", "=", "0.06", size=110, colors={0: NUM_COLOR, 2: TARGET_COLOR, 4: GOOD}))
        r[0].move_to([0, 2.0, 0])
        r[1].move_to([0, 0.1, 0])
        n = VGroup(*[Text(t, font_size=34, color=c).next_to(r[1][i], DOWN, buff=0.45) for t, i, c in
                     (("1 digit", 0, NUM_COLOR), ("1 digit", 2, TARGET_COLOR), ("2 digits", 4, GOOD))])
        n.add(Text("digits after the point: 1 + 1 = 2", font_size=40, weight=BOLD).move_to([0, -2.3, 0]))
        with self.voiceover(file="s4_57", text="So here is the rule. Multiply without the points: three times two is six. Then count "
                            "the digits after the points. One, and one, so the answer has two digits after the "
                            "point.") as tracker:
            self.wait(tracker.duration * 0.12)
            self.play(FadeIn(r[0]), run_time=tracker.duration * 0.15)
            self.wait(tracker.duration * 0.12)
            self.play(FadeIn(r[1][:3]), run_time=tracker.duration * 0.12)
            self.play(FadeIn(n[0]), run_time=tracker.duration * 0.08)
            self.play(FadeIn(n[1]), run_time=tracker.duration * 0.08)
            self.play(FadeIn(r[1][3:]), FadeIn(n[2:]), run_time=tracker.duration * 0.15)
        self.wipe()

    def divide(self):
        t = Text("divide: make the second number whole", font_size=42, weight=BOLD).move_to([0, 2.5, 0])
        e = tex(r"1.2 \div 0.4", "=", r"\frac{1.2 \times 10}{0.4 \times 10}", "=", r"\frac{12}{4}", "=", "3", size=92,
                colors={4: GOOD, 6: TARGET_COLOR})
        e.move_to([0, 0, 0])
        with self.voiceover(file="s4_58", text="To divide, make the second number whole. For one point two divided by zero point four, "
                            "multiply both numbers by ten. The value stays the same, like with equivalent fractions. So it "
                            "is twelve divided by four, which is three.") as tracker:
            self.play(FadeIn(t), run_time=tracker.duration * 0.1)
            self.wait(tracker.duration * 0.06)
            self.play(FadeIn(e[0]), run_time=tracker.duration * 0.12)
            self.wait(tracker.duration * 0.06)
            self.play(FadeIn(e[1:3]), run_time=tracker.duration * 0.14)
            self.wait(tracker.duration * 0.22)
            self.play(FadeIn(e[3:5]), run_time=tracker.duration * 0.12)
            self.play(FadeIn(e[5:]), run_time=tracker.duration * 0.1)
        self.wipe()

    # ==================================================================== rounding decimals
    def rounding(self):
        q = self.ask("How many digits do we keep?")
        w = VGroup(node("decimal places", NUM_COLOR, 5.0, 1.1, 40), node("significant figures", GOOD, 5.0, 1.1, 40))\
            .arrange(RIGHT, buff=0.8).move_to([0, -1.2, 0])
        with self.voiceover(file="s4_14", text="Some decimals are very long. So how many digits do we keep? There are two ways to "
                            "round: decimal places, and significant figures.") as tracker:
            self.wait(tracker.duration * 0.2)
            self.play(FadeIn(q), run_time=tracker.duration * 0.15)
            self.play(up(q, 1.4, 0.65), run_time=tracker.duration * 0.12)
            self.wait(tracker.duration * 0.1)
            self.play(FadeIn(w[0]), run_time=tracker.duration * 0.12)
            self.play(FadeIn(w[1]), run_time=tracker.duration * 0.12)
        self.wipe()

        t = Text("decimal places", font_size=48, weight=BOLD, color=NUM_COLOR).move_to([0, 2.5, 0])
        rule = VGroup(Text("next digit: 5 or more", font_size=40), MathTex(r"\to", font_size=60),
                      Text("round up", font_size=40, weight=BOLD, color=GOOD)).arrange(RIGHT, buff=0.35).move_to([0, 0.8, 0])
        rule2 = VGroup(Text("next digit: 4 or less", font_size=40), MathTex(r"\to", font_size=60),
                       Text("keep it", font_size=40, weight=BOLD, color=TARGET_COLOR)).arrange(RIGHT, buff=0.35).move_to([0, -0.7, 0])
        rule2.align_to(rule, LEFT)
        with self.voiceover(file="s4_15", text="For decimal places, count the digits after the point. Then look at the next digit. "
                            "If it is five or more, round up. If it is less than five, keep the digits as they are.") as tracker:
            self.play(FadeIn(t), run_time=tracker.duration * 0.15)
            self.wait(tracker.duration * 0.25)
            self.play(FadeIn(rule), run_time=tracker.duration * 0.2)
            self.play(FadeIn(rule2), run_time=tracker.duration * 0.2)
        self.play(FadeOut(rule), FadeOut(rule2), run_time=0.4)
        pi_ = tex(r"\pi =", "3.", "1", "4", "1", "5", "9", r"\ldots", size=100).move_to([0, 1.1, 0])
        c2 = SurroundingRectangle(pi_[4], color=ACCENT, buff=0.12, corner_radius=0.08, stroke_width=5)
        c4 = SurroundingRectangle(pi_[6], color=ACCENT, buff=0.12, corner_radius=0.08, stroke_width=5)
        r2 = tex(r"\text{2 decimal places:}\quad", "3.14", size=66, colors={0: MUTED, 1: NUM_COLOR}).move_to([0, -0.7, 0])
        r4 = tex(r"\text{4 decimal places:}\quad", "3.1416", size=66, colors={0: MUTED, 1: NUM_COLOR}).move_to([0, -2.0, 0])
        r4.align_to(r2, LEFT)
        with self.voiceover(file="s4_16", text="Take pi: three point one four one five nine, and so on. To two decimal places, "
                            "the next digit is one. So we get three point one four. To four decimal places, "
                            "the next digit is nine. So we round up, and we get three point one four one "
                            "six.") as tracker:
            self.play(FadeIn(pi_), run_time=tracker.duration * 0.2)
            self.wait(tracker.duration * 0.05)
            self.play(Create(c2), run_time=tracker.duration * 0.12)
            self.play(FadeIn(r2), run_time=tracker.duration * 0.12)
            self.wait(tracker.duration * 0.06)
            self.play(ReplacementTransform(c2, c4), run_time=tracker.duration * 0.12)
            self.wait(tracker.duration * 0.06)
            self.play(FadeIn(r4), run_time=tracker.duration * 0.12)
        self.wipe()

        t = Text("significant figures", font_size=48, weight=BOLD, color=GOOD).move_to([0, 2.5, 0])
        n1 = tex("0.00", "4", "5", "6", "7", size=120, colors={0: MUTED}).move_to([0, 0.7, 0])
        with self.voiceover(file="s4_17", text="For significant figures, start counting at the first digit that is not zero. The "
                            "zeros before it only show the position.") as tracker:
            self.play(FadeIn(t), FadeIn(n1), run_time=tracker.duration * 0.25)
            self.play(n1[1].animate.set_color(GOOD), n1[2].animate.set_color(NUM_COLOR), n1[3].animate.set_color(TARGET_COLOR),
                      n1[4].animate.set_color(PURPLE), run_time=tracker.duration * 0.25)
        c = SurroundingRectangle(n1[3], color=ACCENT, buff=0.12, corner_radius=0.08, stroke_width=5)
        r = tex(r"\text{2 significant figures:}\quad", "0.0046", size=66, colors={0: MUTED, 1: GOOD}).move_to([0, -1.4, 0])
        with self.voiceover(file="s4_18", text="To two significant figures, we keep four and five. The next digit is six, so "
                            "we round up, and we get zero point zero zero four six.") as tracker:
            self.wait(tracker.duration * 0.3)
            self.play(Create(c), run_time=tracker.duration * 0.15)
            self.wait(tracker.duration * 0.12)
            self.play(FadeIn(r), run_time=tracker.duration * 0.25)
        self.wipe()
        g = tex("48", r"\,273", r"\;\to\;", "48", r"\,000", size=110, colors={0: GOOD, 3: GOOD, 4: MUTED}).move_to([0, 0.6, 0])
        s = Text("2 significant figures", font_size=40, color=MUTED).move_to([0, -1.2, 0])
        with self.voiceover(file="s4_19", text="It works for big numbers too. Forty-eight thousand, two hundred seventy-three, to two "
                            "significant figures, is forty-eight thousand. The zeros keep the other digits in their "
                            "place.") as tracker:
            self.play(FadeIn(g[:2]), run_time=tracker.duration * 0.3)
            self.play(FadeIn(s), run_time=tracker.duration * 0.12)
            self.play(FadeIn(g[2:]), run_time=tracker.duration * 0.2)
        self.wipe()

        e = tex("2.5", "=", "2.50", size=110).move_to([0, 1.5, 0])
        i = VGroup(tex(r"2.5\,\mathrm{m}", r"\text{to the nearest } 10\,\mathrm{cm}", size=62, colors={0: NUM_COLOR}),
                   tex(r"2.50\,\mathrm{m}", r"\text{to the nearest } 1\,\mathrm{cm}", size=62, colors={0: GOOD})).arrange(DOWN, buff=0.6, aligned_edge=LEFT)
        for m in i:                                            # the two texts start at the same place
            m[1].shift(RIGHT * (i[1][0].get_right()[0] + 0.7 - m[1].get_left()[0]))
        i.move_to([0, -1.2, 0])
        with self.voiceover(file="s4_20", text="And what about a zero at the end? Two point five and two point five zero are the same "
                            "number. But when we measure something, that zero gives us information. Two point five metres "
                            "is measured to the nearest ten centimetres, but two point five zero metres is measured to the "
                            "nearest centimetre, so it is more precise.") as tracker:
            self.wait(tracker.duration * 0.1)
            self.play(FadeIn(e), run_time=tracker.duration * 0.12)
            self.wait(tracker.duration * 0.25)
            self.play(FadeIn(i[0]), run_time=tracker.duration * 0.1)
            self.wait(tracker.duration * 0.14)
            self.play(FadeIn(i[1]), run_time=tracker.duration * 0.1)
        self.wipe()
        t = Text("never round twice", font_size=46, weight=BOLD, color=ACCENT).move_to([0, 2.4, 0])
        ok = tex("2.446", r"\;\to\;", "2.4", size=86, colors={2: GOOD}).move_to([0, 0.7, 0])
        no = tex("2.446", r"\;\to\;", "2.45", r"\;\to\;", "2.5", size=86, colors={4: ACCENT}).move_to([0, -1.3, 0])
        with self.voiceover(file="s4_21", text="One warning: never round twice. Two point four four six, to one decimal place, is two "
                            "point four. If you round to two point four five first, and then again, you get two point five. "
                            "That is wrong.") as tracker:
            self.play(FadeIn(t), run_time=tracker.duration * 0.15)
            self.play(FadeIn(ok), run_time=tracker.duration * 0.25)
            self.wait(tracker.duration * 0.08)
            self.play(FadeIn(no), run_time=tracker.duration * 0.25)
            self.wait(tracker.duration * 0.08)
            self.play(Create(Cross(no[4], stroke_color=ACCENT, stroke_width=6)), run_time=tracker.duration * 0.1)
        self.wipe()

    # ==================================================================== short: why decimals repeat
    def why_repeat(self):
        e = VGroup(tex(r"\frac{5}{8} = 0.625", size=80, colors={0: NUM_COLOR}), tex(r"\frac{7}{11} = 0.636363\ldots", size=80,
                   colors={0: GOOD})).arrange(DOWN, buff=0.9)
        with self.voiceover(file="s4_22", text="We saw that five eighths stops after three digits. But seven elevenths goes on forever, and "
                            "the same two digits come back again and again.") as tracker:
            self.play(FadeIn(e[0]), run_time=tracker.duration * 0.3)
            self.play(FadeIn(e[1]), run_time=tracker.duration * 0.3)
        self.wipe()
        q = self.ask("Why do some fractions", "repeat forever?")
        with self.voiceover(file="s4_23", text="Why do some fractions repeat forever?") as tracker:
            self.play(FadeIn(q), run_time=tracker.duration * 0.4)
        self.wipe(0.4)

        rem, dig = [1, 3, 2, 6, 4, 5], "142857"
        C, rad = np.array([-3.2, -0.45, 0]), 2.1
        pos = [C + rad * np.array([np.cos(PI / 2 - TAU * k / 6), np.sin(PI / 2 - TAU * k / 6), 0]) for k in range(6)]
        balls = [VGroup(Circle(radius=0.42, stroke_color=NUM_COLOR, stroke_width=4, fill_color=CARD, fill_opacity=1),
                        Text(str(r), font_size=38, weight=BOLD)).move_to(p) for r, p in zip(rem, pos)]
        arrows = [Arrow(pos[k], pos[(k + 1) % 6], buff=0.5, color=TARGET_COLOR if k == 5 else MUTED, stroke_width=5,
                        max_tip_length_to_length_ratio=0.18) for k in range(6)]
        lab = Text("remainders", font_size=34, color=MUTED).move_to(C)
        div = tex(r"1 \div 7 =", "0.", *dig, size=64).move_to([3.4, 1.8, 0])
        for m in div[2:]:
            m.set_color(GOOD)
        work = VGroup(tex(r"10 \div 7 = 1", r"\;\text{ r }3", size=52, colors={1: NUM_COLOR}),
                      tex(r"30 \div 7 = 4", r"\;\text{ r }2", size=52, colors={1: NUM_COLOR}),
                      tex(r"\ldots", size=52)).arrange(DOWN, buff=0.4).move_to([3.4, -0.5, 0])
        with self.voiceover(file="s4_24", text="Let's divide one by seven, and watch the remainders. Ten divided by seven is one, "
                            "remainder three. Thirty divided by seven is four, remainder two. Then six, four, five, and one "
                            "again.") as tracker:
            self.play(FadeIn(div[:2]), FadeIn(balls[0]), FadeIn(lab), run_time=tracker.duration * 0.18)
            self.wait(tracker.duration * 0.08)
            for k, w in ((0, 0.14), (1, 0.14)):
                self.play(FadeIn(work[k]), GrowArrow(arrows[k]), FadeIn(balls[k + 1]), FadeIn(div[2 + k]),
                          run_time=tracker.duration * w)
                self.wait(tracker.duration * 0.05)
            self.play(FadeIn(work[2]), run_time=tracker.duration * 0.02)
            for k in range(2, 6):
                extra = [FadeIn(balls[k + 1])] if k < 5 else []
                self.play(GrowArrow(arrows[k]), FadeIn(div[2 + k]), *extra, run_time=tracker.duration * 0.06)
        rep = tex("0.", "142857", "142857", r"\ldots", size=64, colors={1: GOOD, 2: TARGET_COLOR}).move_to([3.4, -0.4, 0])
        with self.voiceover(file="s4_25", text="We are back at the start. So the same digits must come again, forever: one, four, "
                            "two, eight, five, seven.") as tracker:
            self.play(balls[0][0].animate.set_stroke(TARGET_COLOR, 9), FadeOut(work), run_time=tracker.duration * 0.2)
            self.wait(tracker.duration * 0.15)
            self.play(FadeIn(rep), run_time=tracker.duration * 0.35)
        self.wipe(0.4)
        p = VGroup(Text("dividing by 7", font_size=42), Text("only 6 remainders: 1 2 3 4 5 6", font_size=46, weight=BOLD, color=NUM_COLOR),
                   Text("one must come back", font_size=46, weight=BOLD, color=TARGET_COLOR),
                   Text("the pigeonhole principle", font_size=40, color=MUTED)).arrange(DOWN, buff=0.55)
        with self.voiceover(file="s4_26", text="When we divide by seven, and it does not stop, there are only six possible "
                            "remainders. So sooner or later, one must come back. This idea is called the pigeonhole "
                            "principle.") as tracker:
            self.play(FadeIn(p[0]), run_time=tracker.duration * 0.12)
            self.wait(tracker.duration * 0.12)
            self.play(FadeIn(p[1]), run_time=tracker.duration * 0.15)
            self.wait(tracker.duration * 0.08)
            self.play(FadeIn(p[2]), run_time=tracker.duration * 0.15)
            self.wait(tracker.duration * 0.05)
            self.play(FadeIn(p[3]), run_time=tracker.duration * 0.12)
        self.wipe()

        n = VGroup(tex(r"0.3333\ldots", "=", r"0.\dot{3}", size=84, colors={2: TARGET_COLOR}),
                   tex(r"0.272727\ldots", "=", r"0.\dot{2}\dot{7}", size=84, colors={2: TARGET_COLOR}),
                   tex(r"0.\overline{27}", r"\quad\text{in some books}", size=60, colors={1: MUTED})).arrange(DOWN, buff=0.65)
        with self.voiceover(file="s4_27", text="To write a repeating decimal, put a dot over the digit that repeats. For a group of "
                            "digits, put a dot over the first and the last one. Some books use a line instead.") as tracker:
            self.play(FadeIn(n[0]), run_time=tracker.duration * 0.25)
            self.wait(tracker.duration * 0.12)
            self.play(FadeIn(n[1]), run_time=tracker.duration * 0.25)
            self.wait(tracker.duration * 0.08)
            self.play(FadeIn(n[2]), run_time=tracker.duration * 0.15)
        self.wipe()
        t = tex(r"10 = 2 \cdot 5", size=84, colors={0: TARGET_COLOR}).move_to([0, 2.3, 0])
        s = VGroup(tex(r"\frac{3}{8}", r"\quad 8 = 2 \cdot 2 \cdot 2", size=66, colors={0: GOOD}),
                   tex(r"\frac{3}{11}", r"\quad 11 \text{ is prime}", size=66, colors={0: ACCENT})).arrange(DOWN, buff=0.6, aligned_edge=LEFT)
        s.move_to([-1.4, -0.7, 0])
        v = [Text(x, font_size=42, weight=BOLD, color=c).move_to([4.3, m.get_y(), 0]) for x, c, m in
             (("stops", GOOD, s[0]), ("repeats", ACCENT, s[1]))]
        with self.voiceover(file="s4_28", text="And when does a decimal stop? In lowest terms, only when the denominator is made of twos "
                            "and fives. That is because ten is two times five. So three eighths stops, but three elevenths "
                            "repeats.") as tracker:
            self.wait(tracker.duration * 0.3)
            self.play(FadeIn(t), run_time=tracker.duration * 0.2)
            self.wait(tracker.duration * 0.08)
            self.play(FadeIn(s[0]), FadeIn(v[0]), run_time=tracker.duration * 0.15)
            self.play(FadeIn(s[1]), FadeIn(v[1]), run_time=tracker.duration * 0.15)
        self.wipe()

    # ==================================================================== short: repeating decimal -> fraction
    def to_fraction(self):
        q = tex(r"0.272727\ldots", "=", r"\frac{\;?\;}{\;?\;}", size=120, colors={0: NUM_COLOR, 2: ACCENT})
        with self.voiceover(file="s4_29", text="How do we turn a repeating decimal into a fraction? Take zero point two seven, two "
                            "seven, forever.") as tracker:
            self.play(FadeIn(q), run_time=tracker.duration * 0.4)
        self.wipe(0.4)
        a = tex(r"100\,x", "=", "27.", r"2727\ldots", size=88, colors={3: ACCENT}).move_to([0, 1.9, 0])
        b = tex(r"x", "=", "0.", r"2727\ldots", size=88, colors={3: ACCENT}).move_to([0, 0.6, 0])
        b.shift(RIGHT * (a[1].get_x() - b[1].get_x()))
        with self.voiceover(file="s4_30", text="Call this number x. Two digits repeat, so multiply by one hundred. One hundred x is "
                            "twenty-seven point two seven, two seven, forever.") as tracker:
            self.play(FadeIn(b), run_time=tracker.duration * 0.2)
            self.wait(tracker.duration * 0.22)
            self.play(FadeIn(a), run_time=tracker.duration * 0.25)
        ln = Line([-3.8, -0.2, 0], [3.8, -0.2, 0], color=MUTED, stroke_width=4)
        minus = tex("-", size=88).move_to([-3.6, 0.6, 0])
        c = tex(r"99\,x", "=", "27", size=88, colors={2: TARGET_COLOR}).move_to([0, -1.0, 0])
        c.shift(RIGHT * (a[1].get_x() - c[1].get_x()))
        with self.voiceover(file="s4_31", text="Now subtract x. The endless tails are the same, so they disappear. Ninety-nine x is "
                            "twenty-seven.") as tracker:
            self.play(FadeIn(minus), Create(ln), run_time=tracker.duration * 0.2)
            self.wait(tracker.duration * 0.1)
            self.play(a[3].animate.set_opacity(0.2), b[3].animate.set_opacity(0.2), run_time=tracker.duration * 0.2)
            self.play(FadeIn(c), run_time=tracker.duration * 0.25)
        self.wipe(0.4)
        d = tex("x", "=", r"\frac{27}{99}", "=", r"\frac{3}{11}", size=130, colors={4: TARGET_COLOR})
        with self.voiceover(file="s4_32", text="So x is twenty-seven over ninety-nine. Divide both by nine, and we get three "
                            "elevenths.") as tracker:
            self.play(FadeIn(d[:3]), run_time=tracker.duration * 0.35)
            self.play(FadeIn(d[3:]), run_time=tracker.duration * 0.35)
        self.wipe()
        L = VGroup(tex(r"x = 0.1666\ldots", size=66), tex(r"100\,x", "=", r"16.666\ldots", size=66, colors={2: ACCENT}),
                   tex(r"10\,x", "=", r"1.666\ldots", size=66, colors={2: ACCENT}), tex(r"90\,x", "=", "15", size=66, colors={2: TARGET_COLOR}),
                   tex("x", "=", r"\frac{15}{90} = \frac{1}{6}", size=66, colors={2: TARGET_COLOR}))
        L.arrange(DOWN, buff=0.4).move_to([0, -0.35, 0])
        for m in L[2:]:
            m.shift(RIGHT * (L[1][1].get_x() - m[1].get_x()))
        with self.voiceover(file="s4_33", text="Sometimes only a part repeats, like zero point one, six six six. Then use two powers of "
                            "ten. One hundred x minus ten x is ninety x. The tails disappear again, and ninety x is fifteen. So "
                            "x is one sixth.") as tracker:
            self.wait(tracker.duration * 0.05)
            self.play(FadeIn(L[0]), run_time=tracker.duration * 0.18)
            self.wait(tracker.duration * 0.1)
            self.play(FadeIn(L[1]), FadeIn(L[2]), run_time=tracker.duration * 0.18)
            self.wait(tracker.duration * 0.12)
            self.play(FadeIn(L[3]), run_time=tracker.duration * 0.12)
            self.play(FadeIn(L[4]), run_time=tracker.duration * 0.14)
        self.wipe()

    # ==================================================================== short: 0.999... = 1
    def nines(self):
        q = tex(r"0.9999\ldots", "=", "1", r"\;?", size=140, colors={0: NUM_COLOR, 3: ACCENT})
        with self.voiceover(file="s4_34", text="Is zero point nine, nine, nine, forever, equal to one?") as tracker:
            self.play(FadeIn(q), run_time=tracker.duration * 0.5)
        self.wipe(0.4)
        L = VGroup(tex(r"10\,x", "=", r"9.999\ldots", size=84), tex("x", "=", r"0.999\ldots", size=84),
                   tex(r"9\,x", "=", "9", size=84), tex("x", "=", "1", size=96, colors={0: TARGET_COLOR, 2: TARGET_COLOR}))
        for k, m in enumerate(L):
            m.move_to([0, 2.0 - 1.35 * k, 0])
            m.shift(RIGHT * (-0.6 - m[1].get_x()))
        with self.voiceover(file="s4_35", text="Call it x. Ten x is nine point nine, nine, nine, forever. Now subtract x: the tails "
                            "disappear. Nine x is nine. So x is exactly one.") as tracker:
            self.play(FadeIn(L[1]), run_time=tracker.duration * 0.12)
            self.wait(tracker.duration * 0.03)
            self.play(FadeIn(L[0]), run_time=tracker.duration * 0.2)
            self.wait(tracker.duration * 0.15)
            self.play(FadeIn(L[2]), run_time=tracker.duration * 0.15)
            self.play(FadeIn(L[3]), run_time=tracker.duration * 0.15)
        self.wipe(0.4)
        t = VGroup(tex(r"\frac{1}{3}", "=", r"0.333\ldots", size=66), tex(r"3 \times \frac{1}{3}", "=", r"0.999\ldots", size=66,
                   colors={2: NUM_COLOR}), tex("1", "=", r"0.999\ldots", size=66, colors={0: TARGET_COLOR, 2: TARGET_COLOR}))
        for k, m in enumerate(t):
            m.move_to([0, 1.8 - 1.85 * k, 0])
            m.shift(RIGHT * (-0.4 - m[1].get_x()))
        with self.voiceover(file="s4_36", text="Here is another way to see it. One third is zero point three, three, three, forever. "
                            "Multiply both sides by three. On the left, we get one. On the right, zero point nine, nine, "
                            "nine.") as tracker:
            self.wait(tracker.duration * 0.15)
            self.play(FadeIn(t[0]), run_time=tracker.duration * 0.2)
            self.wait(tracker.duration * 0.1)
            self.play(FadeIn(t[1]), run_time=tracker.duration * 0.2)
            self.play(FadeIn(t[2]), run_time=tracker.duration * 0.2)
        self.wipe(0.4)
        r = VGroup(tex(r"0.999\ldots", "=", "1", size=130, colors={0: NUM_COLOR, 2: TARGET_COLOR}),
                   Text("one number, written in two ways", font_size=44, weight=BOLD)).arrange(DOWN, buff=0.8)
        with self.voiceover(file="s4_37", text="So it is not almost one. It is one. The same number, written in two ways.") as tracker:
            self.play(FadeIn(r[0]), run_time=tracker.duration * 0.35)
            self.play(FadeIn(r[1]), run_time=tracker.duration * 0.3)
        self.wipe()

    # ==================================================================== short: irrational numbers
    def irrational(self):
        s = VGroup(node("fraction", GOOD, 3.6, 1.2, 44), MathTex(r"\to", font_size=80),
                   node("stops or repeats", NUM_COLOR, 5.4, 1.2, 44)).arrange(RIGHT, buff=0.5)
        with self.voiceover(file="s4_38", text="So every fraction gives a decimal that stops or repeats. And every decimal that stops or "
                            "repeats is a fraction.") as tracker:
            self.play(FadeIn(s), run_time=tracker.duration * 0.35)
            self.wait(tracker.duration * 0.15)
            self.play(Transform(s[1], MathTex(r"\leftrightarrow", font_size=80).move_to(s[1])), run_time=tracker.duration * 0.2)
        self.wipe()
        q = self.ask("Does every endless decimal repeat?", size=56)
        with self.voiceover(file="s4_39", text="Does every endless decimal repeat?") as tracker:
            self.play(FadeIn(q), run_time=tracker.duration * 0.4)
        self.wipe(0.4)

        u, o = 2.1, np.array([-3.0, -0.5, 0])
        sq = Square(u, stroke_color=NUM_COLOR, stroke_width=6, fill_color=NUM_COLOR, fill_opacity=0.35).move_to(o + np.array([u / 2, u / 2, 0]))
        A, B, D = o + [0, 0, 0], o + [u, u, 0], o + [u, 0, 0]
        P, Q = o + [2 * u, 0, 0], o + [u, -u, 0]
        # the square on the diagonal A-B has corners A, B, P, Q and centre D: four halves of the small square
        halves = VGroup(*[Polygon(D, a, b, stroke_color=TARGET_COLOR, stroke_width=4, fill_color=TARGET_COLOR, fill_opacity=0.3)
                          for a, b in ((A, B), (B, P), (P, Q), (Q, A))])
        one = VGroup(tex("1", size=56).move_to(o + [-0.3, u / 2, 0]), tex("1", size=56).move_to(o + [u / 2, u + 0.35, 0]))
        diag = Line(A, B, color=ACCENT, stroke_width=8).set_z_index(3)
        info = VGroup(tex(r"\text{area} = 4 \times \tfrac{1}{2} =", "2", size=54, colors={1: TARGET_COLOR}),
                      tex(r"d \times d = 2", size=54, colors={0: ACCENT}),
                      tex(r"d =", r"\sqrt{2}", r"= 1.41421\ldots", size=54, colors={1: ACCENT})).arrange(DOWN, buff=0.6).move_to([3.9, -0.2, 0])
        fig = VGroup(sq, halves, one, diag)
        fig.shift(LEFT * 1.6 + UP * 0.35)
        with self.voiceover(file="s4_40", text="Draw a square with sides of one. Now build a bigger square on its diagonal. It is made of "
                            "four halves of the first square. So its area is two.") as tracker:
            self.play(FadeIn(sq), FadeIn(one), run_time=tracker.duration * 0.2)
            self.play(Create(diag), run_time=tracker.duration * 0.15)
            self.play(LaggedStart(*[FadeIn(h) for h in halves], lag_ratio=0.5), run_time=tracker.duration * 0.3)
            self.play(FadeIn(info[0]), run_time=tracker.duration * 0.2)
        with self.voiceover(file="s4_41", text="So the diagonal is a number that, times itself, gives two. We call it the "
                            "square root of two. It is one point four one four two one, and so on.") as tracker:
            self.play(FadeIn(info[1]), run_time=tracker.duration * 0.25)
            self.wait(tracker.duration * 0.1)
            self.play(FadeIn(info[2]), run_time=tracker.duration * 0.3)
            self.play(FadeIn(Text("more about this diagonal: Trigonometry series", font_size=30, color=MUTED).move_to([0, -3.4, 0])),
                      run_time=tracker.duration * 0.1)
        self.wipe(0.4)
        q = tex(r"\sqrt{2}", "=", r"\frac{a}{b}", r"\;?", size=110, colors={0: ACCENT, 3: ACCENT}).move_to([0, 0.3, 0])
        S = VGroup(tex(r"\sqrt{2}", "=", r"\frac{a}{b}", size=76, colors={0: ACCENT}),
                   tex(r"\sqrt{2} \times b", "=", "a", size=76),
                   tex(r"\sqrt{2} \times b \times \sqrt{2} \times b", "=", r"a \times a", size=76),
                   tex(r"2 \times b \times b", "=", r"a \times a", size=76, colors={0: TARGET_COLOR, 2: NUM_COLOR}))
        for m, y in zip(S, (2.1, 0.55, -0.85, -2.25)):
            m.move_to([0, y, 0])
            m.shift(RIGHT * (0.9 - m[1].get_x()))
        why = VGroup(*[tex(t, size=46, colors={0: MUTED}).move_to([5.0, y, 0]) for t, y in
                       ((r"\times\, b", 0.55), (r"\text{times itself}", -0.85), (r"\sqrt{2} \times \sqrt{2} = 2", -2.25))])
        with self.voiceover(file="s4_42", text="Can the square root of two be a fraction, a over b? Let's suppose it can. First, multiply both "
                            "sides by b. Then multiply each side by itself. The square root of two times itself is two, so we "
                            "get two times b times b equals a times a.") as tracker:
            self.play(FadeIn(q), run_time=tracker.duration * 0.1)
            self.wait(tracker.duration * 0.14)
            self.play(FadeOut(q[3]), ReplacementTransform(q[:3], S[0]), run_time=tracker.duration * 0.07)
            self.wait(tracker.duration * 0.03)
            self.play(FadeIn(S[1]), FadeIn(why[0]), run_time=tracker.duration * 0.08)
            self.wait(tracker.duration * 0.07)
            self.play(FadeIn(S[2]), FadeIn(why[1]), run_time=tracker.duration * 0.09)
            self.wait(tracker.duration * 0.08)
            self.play(FadeIn(S[3]), FadeIn(why[2]), run_time=tracker.duration * 0.1)
        self.wipe(0.4)

        two = lambda k: {n: ACCENT for n in k}                 # the 2s are red, the other parts white
        e1 = tex("12", "=", "2", r"\cdot", "2", r"\cdot 3", size=68, colors=two((2, 4)))
        e2 = tex(r"12 \times 12", "=", "2", r"\cdot", "2", r"\cdot 3", r"\;\cdot\;", "2", r"\cdot", "2", r"\cdot 3", size=68,
                 colors=two((2, 4, 7, 9)))
        for m, y in ((e1, 1.9), (e2, 0.3)):
            m.move_to([0, y, 0])
            m.shift(RIGHT * (-3.4 - m[1].get_x()))
        n1, n2 = (Text(t, font_size=40, weight=BOLD, color=ACCENT).move_to([4.8, m.get_y(), 0]) for t, m in (("two 2s", e1), ("four 2s", e2)))
        g = VGroup(tex(r"a \times a", size=72, colors={0: NUM_COLOR}), MathTex(r"\to", font_size=66),
                   Text("always an even number of 2s", font_size=42, weight=BOLD, color=NUM_COLOR)).arrange(RIGHT, buff=0.4).move_to([0, -1.9, 0])
        with self.voiceover(file="s4_43", text="Now, let's count how many twos are inside each side. Take twelve, for example: it is made of two "
                            "twos and a three. In twelve times twelve, everything comes twice, so there are four twos. It is "
                            "the same for any number: times itself, the twos come in pairs, so their number is always "
                            "even.") as tracker:
            self.wait(tracker.duration * 0.2)
            self.play(FadeIn(e1), run_time=tracker.duration * 0.08)
            self.play(FadeIn(n1), run_time=tracker.duration * 0.05)
            self.wait(tracker.duration * 0.1)
            self.play(FadeIn(e2), run_time=tracker.duration * 0.08)
            self.wait(tracker.duration * 0.05)
            self.play(FadeIn(n2), run_time=tracker.duration * 0.05)
            self.wait(tracker.duration * 0.1)
            self.play(FadeIn(g), run_time=tracker.duration * 0.12)
        self.wipe(0.4)

        E = tex("2", r"\times", r"b \times b", "=", r"a \times a", size=110, colors={0: ACCENT, 2: TARGET_COLOR, 4: NUM_COLOR}).move_to([0, 1.6, 0])

        def under(part, text, col):
            br = Brace(part, DOWN, buff=0.2, color=col)
            return VGroup(br, Text(text, font_size=34, weight=BOLD, color=col).next_to(br, DOWN, buff=0.2))
        ua, ub = under(E[4], "even", NUM_COLOR), under(E[2], "even", TARGET_COLOR)
        u2 = under(E[0], "one more", ACCENT)
        odd = VGroup(Text("odd number of 2s", font_size=42, weight=BOLD, color=ACCENT), MathTex(r"\neq", font_size=80),
                     Text("even number of 2s", font_size=42, weight=BOLD, color=NUM_COLOR)).arrange(RIGHT, buff=0.5).move_to([0, -1.3, 0])
        with self.voiceover(file="s4_65", text="So a times a has an even number of twos, and b times b too. But on the left, there is one more "
                            "two in front, and an even number plus one is odd.") as tracker:
            self.play(FadeIn(E), run_time=tracker.duration * 0.1)
            self.wait(tracker.duration * 0.05)
            self.play(FadeIn(ua), run_time=tracker.duration * 0.09)
            self.wait(tracker.duration * 0.12)
            self.play(FadeIn(ub), run_time=tracker.duration * 0.09)
            self.wait(tracker.duration * 0.12)
            self.play(FadeIn(u2), run_time=tracker.duration * 0.09)
            self.wait(tracker.duration * 0.1)
            self.play(FadeIn(odd[0]), run_time=tracker.duration * 0.09)
        z = VGroup(tex(r"\sqrt{2} \neq \frac{a}{b}", size=100, colors={0: ACCENT}), Text("irrational", font_size=64, weight=BOLD, color=TARGET_COLOR),
                   Text("never stops, never repeats", font_size=42)).arrange(DOWN, buff=0.55)
        fta = node("Fundamental theorem of arithmetic", TARGET_COLOR, 9.2, 1.0, 40).move_to([0, -2.8, 0])
        # the theorem is named here, where it is used, with the way back to its explanation
        with self.voiceover(file="s4_44", text="The two sides are equal, so they are the same number. But a number can't have an odd and an "
                            "even number of twos at the same time, because two is a prime, and every number is built from "
                            "primes in only one way. This is the fundamental theorem of arithmetic. We explained it in video "
                            "one point two, so if it's not clear, I recommend that you go back and watch it.") as tracker:
            self.wait(tracker.duration * 0.2)
            self.play(FadeIn(odd[1:]), run_time=tracker.duration * 0.07)
            self.wait(tracker.duration * 0.28)
            self.play(FadeIn(fta), run_time=tracker.duration * 0.07)
            self.wait(tracker.duration * 0.08)
            self.play(FadeIn(self.see("Primes", "1.2"), shift=LEFT * 0.3), run_time=tracker.duration * 0.06)
        self.wipe(0.4)
        with self.voiceover(file="s4_66", text="So no fraction can be the square root of two. Its decimal never stops and never repeats, and "
                            "we call it irrational.") as tracker:
            self.play(FadeIn(z[0]), run_time=tracker.duration * 0.2)
            self.wait(tracker.duration * 0.15)
            self.play(FadeIn(z[2]), run_time=tracker.duration * 0.2)
            self.wait(tracker.duration * 0.1)
            self.play(FadeIn(z[1]), run_time=tracker.duration * 0.15)
        self.wipe()

    # ==================================================================== real numbers
    def real_numbers(self):
        n = VGroup(tex(r"\sqrt{2}", r"= 1.41421\ldots", size=84, colors={0: ACCENT}), tex(r"\pi", r"= 3.14159\ldots", size=84, colors={0: ACCENT}),
                   tex(r"e", r"= 2.71828\ldots", size=84, colors={0: ACCENT})).arrange(DOWN, buff=0.6, aligned_edge=RIGHT)
        with self.voiceover(file="s4_46", text="Pi is irrational too, and so is the number e, which we will meet later. We can never write all "
                            "their digits, so in calculations we round them.") as tracker:
            self.play(FadeIn(n[0]), run_time=tracker.duration * 0.12)
            self.play(FadeIn(n[1]), run_time=tracker.duration * 0.15)
            self.play(FadeIn(n[2]), run_time=tracker.duration * 0.2)
        self.wipe()

        def area(w, h, col, name, x, y, ex=None):
            r = RoundedRectangle(width=w, height=h, corner_radius=0.3, stroke_color=col, stroke_width=4, fill_color=col, fill_opacity=0.08).move_to([x, y, 0])
            g = VGroup(r, Text(name, font_size=30, weight=BOLD, color=col).move_to([x, y + h / 2 - 0.35, 0]))
            if ex:
                g.add(ex)
            return g
        N = area(3.0, 1.5, TARGET_COLOR, "natural", -3.1, -1.35, tex(r"0,\,1,\,7", size=46).move_to([-3.1, -1.6, 0]))
        Z = area(4.5, 2.85, NUM_COLOR, "integers", -3.1, -0.85, tex(r"-5,\,-2", size=46).move_to([-3.1, -0.25, 0]))
        Qs = area(6.9, 4.25, GOOD, "rational", -2.5, -0.4, tex(r"\tfrac{3}{8}", size=60).move_to([0.05, -0.9, 0]))
        I = area(4.0, 4.25, ACCENT, "irrational", 3.4, -0.4, tex(r"\sqrt{2},\;\pi,\;e", size=60).move_to([3.4, -0.6, 0]))
        Rl = Text("real numbers", font_size=46, weight=BOLD).move_to([0, 2.55, 0])
        Rb = RoundedRectangle(width=12.6, height=6.4, corner_radius=0.3, stroke_color=WHITE, stroke_width=4).move_to([0, -0.02, 0])
        with self.voiceover(file="s4_47", text="Now we can see the whole family. Natural numbers, inside the integers, inside the rational "
                            "numbers. Next to them, the irrational numbers. Together, they are the real numbers, and they fill the "
                            "whole number line.") as tracker:
            self.play(FadeOut(self.header), run_time=tracker.duration * 0.08)
            self.play(FadeIn(N), run_time=tracker.duration * 0.12)
            self.play(FadeIn(Z), run_time=tracker.duration * 0.1)
            self.play(FadeIn(Qs), run_time=tracker.duration * 0.12)
            self.wait(tracker.duration * 0.05)
            self.play(FadeIn(I), run_time=tracker.duration * 0.15)
            self.play(FadeIn(Rl), Create(Rb), run_time=tracker.duration * 0.18)
        self.header = None
        self.wipe()

    # ==================================================================== revision map
    def revision(self):
        """Everything from this video on one page (also the PNG for the students)."""
        r = RevisionMap(4)
        with self.voiceover(file="s4_59", text="Now, let's revise everything on one page. After the point come tenths, hundredths, and "
                            "thousandths. To compare two decimals, start from the left.") as tracker:
            self.play(FadeIn(r.root, scale=0.8), run_time=tracker.duration * 0.16)
            self.show_cards(r, tracker, ((0.14, 0), (0.22, 1)))
        with self.voiceover(file="s4_60", text="To add, write the points in one column. To multiply, count the digits after the points. "
                            "And to round, look at the next digit: five or more, round up.") as tracker:
            self.show_cards(r, tracker, ((0.02, 2), (0.42, 3)))
        with self.voiceover(file="s4_61", text="A decimal stops when the denominator, in lowest terms, has only twos and fives. If it "
                            "repeats, multiply by a power of ten, and subtract.") as tracker:
            self.show_cards(r, tracker, ((0.02, 4), (0.42, 5)))
        with self.voiceover(file="s4_62", text="Rational and irrational numbers together are the real numbers. And remember the common "
                            "mistakes: a longer decimal is not always bigger, and never round twice.") as tracker:
            self.show_cards(r, tracker, ((0.02, 6), (0.33, 7)))
        with self.voiceover(file="s4_63", text="This map is also an image that you can download. The link is in the "
                            "description.") as tracker:
            self.play(r.root[0].animate.set_stroke(TARGET_COLOR, 6), run_time=tracker.duration * 0.3)
        self.wait(2)
        self.wipe()

    # ==================================================================== back to the map
    def recap(self):
        m = ArithmeticMap(done=3)
        with self.voiceover(file="s4_48", text="Back to our map. Remember: a decimal that stops or repeats is always a fraction. If it never "
                            "stops and never repeats, it is irrational.") as tracker:
            self.play(FadeIn(m.shown), run_time=tracker.duration * 0.15)
            self.play(*m.light(3), run_time=tracker.duration * 0.12)
            self.play(Write(m.rules[3]), run_time=tracker.duration * 0.3)
        self.play(FadeOut(m.shown), FadeOut(m.rules[3]), run_time=0.5)
        e = VGroup(tex(r"2 + 2 + 2 + 2", "=", r"4 \times 2", size=84, colors={2: GOOD}),
                   tex(r"2 \times 2 \times 2 \times 2", "=", r"\;?", size=84, colors={2: ACCENT})).arrange(DOWN, buff=0.8).move_to([0, 0.8, 0])
        a = Text("powers", font_size=54, weight=BOLD, color=PURPLE).move_to([0, -2.1, 0])
        with self.voiceover(file="s4_49", text="We saw that repeated addition gives multiplication. But what does repeated multiplication give? To "
                            "answer that, we need powers, which we will see in the next video.") as tracker:
            self.play(FadeIn(e[0]), run_time=tracker.duration * 0.25)
            self.wait(tracker.duration * 0.12)
            self.play(FadeIn(e[1]), run_time=tracker.duration * 0.25)
            self.wait(tracker.duration * 0.12)
            self.play(FadeIn(a, shift=UP * 0.2), run_time=tracker.duration * 0.12)
        # stays on screen for YouTube's end screen
        self.play(FadeIn(Text("next video: Arithmetic 1.5", font_size=34, color=MUTED).move_to([0, -2.9, 0])), run_time=0.5)
        like, sub = self.like_subscribe()
        with self.voiceover(file="s4_64", text="If decimals are clearer for you now, hit the like button. And if you want to continue "
                            "with powers and roots, subscribe, and we will learn them together.") as tracker:
            self.play(e.animate.scale(0.85).move_to([0, 0.45, 0]), run_time=tracker.duration * 0.12)   # room for the signs
            self.wait(tracker.duration * 0.16)
            self.play(FadeIn(like, scale=0.8), run_time=tracker.duration * 0.08)
            self.wait(tracker.duration * 0.26)
            self.play(FadeIn(sub, scale=0.8), run_time=tracker.duration * 0.08)
        self.wait(6)
        self.wipe(0.6)
