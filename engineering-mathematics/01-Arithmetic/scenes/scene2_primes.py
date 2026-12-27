"""
Episode 1 - Arithmetic | Scene 2: Factors and primes

Render from the project root (Manim-Videos/):
    make scene SERIES=engmath EP=01 S=2          # quick preview, 480p
    make scene SERIES=engmath EP=01 S=2 Q=h      # final quality, 1080p60
"""
from manim import *
from manim_voiceover import VoiceoverScene

from style import *
from voice import RecordedVoice
from arith import *

PRIME_COLOR = {2: NUM_COLOR, 3: GOOD, 5: PURPLE}


def ball(n, pos, r=0.42, prime=None):
    """A number in a circle; primes are coloured and filled."""
    c = PRIME_COLOR.get(n, MUTED) if prime is None or prime else MUTED
    g = VGroup(Circle(radius=r, stroke_color=c, stroke_width=5, fill_color=CARD, fill_opacity=1).set_z_index(1),
               Text(str(n), font_size=40, weight=BOLD, color=WHITE if c == MUTED else c).set_z_index(2))
    return g.move_to(pos)


def tree(levels, shift):
    """levels = {name: (number, x, y, parent)}; returns (balls, lines) in order."""
    balls, lines = {}, {}
    for k, (n, x, y, parent) in levels.items():
        balls[k] = ball(n, np.array([x, y, 0]) + shift)
        if parent:
            lines[k] = Line(balls[parent].get_center(), balls[k].get_center(), color=MUTED, stroke_width=4).set_z_index(0)
    return balls, lines


class Venn:
    """48 and 60 as two circles of primes. The shared primes are in the middle."""

    def __init__(self, y=-0.45):
        c = np.array([0, y, 0])
        self.a = Circle(radius=2.3, stroke_color=TARGET_COLOR, stroke_width=5, fill_color=TARGET_COLOR,
                        fill_opacity=0.08).move_to(c + LEFT * 1.6)
        self.b = Circle(radius=2.3, stroke_color=ORANGE, stroke_width=5, fill_color=ORANGE,
                        fill_opacity=0.08).move_to(c + RIGHT * 1.6)
        self.na = Text("48", font_size=56, weight=BOLD, color=TARGET_COLOR).move_to(c + LEFT * 4.8 + UP * 1.5)
        self.nb = Text("60", font_size=56, weight=BOLD, color=ORANGE).move_to(c + RIGHT * 4.8 + UP * 1.5)
        self.left = VGroup(ball(2, c + [-2.6, 0.65, 0]), ball(2, c + [-2.6, -0.65, 0]))
        self.mid = VGroup(ball(2, c + [0, 1.05, 0]), ball(2, c), ball(3, c + [0, -1.05, 0]))
        self.right = VGroup(ball(5, c + [2.6, 0, 0]))
        self.frame = VGroup(self.a, self.b, self.na, self.nb)
        self.all = VGroup(self.frame, self.left, self.mid, self.right)


class Primes(Lesson, VoiceoverScene):
    def construct(self):
        self.camera.background_color = BG
        self.set_speech_service(RecordedVoice())
        self.header = section_header("2 · Factors and primes")
        self.intro()
        self.factors()
        self.sieve()
        self.made_of()
        self.method()
        self.one()
        self.hcf()
        self.lcm()
        self.compare()
        self.revision()
        self.recap()

    # ==================================================================== welcome, and the last video
    def intro(self):
        series = Text("Arithmetic 1.2", font_size=44, color=MUTED).move_to([0, 1.2, 0])
        title = Text("Factors and primes", font_size=84, weight=BOLD, color=NUM_COLOR)
        with self.voiceover(file="s2_01", text="Welcome to the Arithmetic series. Today, we are going to explain factors "
                            "and primes.") as tracker:
            self.play(FadeIn(series), run_time=tracker.duration * 0.2)
            self.wait(tracker.duration * 0.25)
            self.play(FadeIn(title, scale=0.9), run_time=tracker.duration * 0.3)
        self.play(FadeOut(title), FadeOut(series), FadeIn(self.header), run_time=0.5)

        last = node("last video: Integers", TARGET_COLOR, 6.4, 1.0, 38).move_to([0, 2.0, 0])
        a = tex(r"3 \times 4", "=", "12", size=88, colors={2: TARGET_COLOR}).move_to([0, 0.2, 0])
        b = tex("12", "=", r"\;?", size=88, colors={0: TARGET_COLOR, 2: ACCENT}).move_to([0, -1.5, 0])
        with self.voiceover(file="s2_46", text="In the last video, we learned how to calculate with integers, and we "
                            "multiplied numbers to make bigger ones. In this video, we go the other way: we take a "
                            "number, and see what it is made of.") as tracker:
            self.play(FadeIn(last), run_time=tracker.duration * 0.12)
            self.wait(tracker.duration * 0.2)
            self.play(FadeIn(a), run_time=tracker.duration * 0.12)
            self.wait(tracker.duration * 0.3)
            self.play(FadeIn(b), run_time=tracker.duration * 0.12)
        self.wipe()

    # ==================================================================== factors
    def factors(self):
        shapes = [dot_grid(1, 12, 0.7, r=0.2), dot_grid(2, 6, 0.7, r=0.2), dot_grid(3, 4, 0.7, r=0.2)]
        labels = [tex(s, size=76, colors={0: TARGET_COLOR}).move_to([0, 2.0, 0]) for s in
                  (r"1 \times 12", r"2 \times 6", r"3 \times 4")]
        for g in shapes:
            g.move_to([0, -0.6, 0])
        with self.voiceover(file="s2_02", text="Take twelve dots. We can arrange them in rectangles: one row of "
                            "twelve, two rows of six, or three rows of four.") as tracker:
            g = shapes[0]
            self.play(FadeIn(g), run_time=tracker.duration * 0.2)
            self.wait(tracker.duration * 0.15)
            self.play(FadeIn(labels[0]), run_time=tracker.duration * 0.1)
            for k in (1, 2):
                self.wait(tracker.duration * 0.05)
                self.play(ReplacementTransform(shapes[k - 1], shapes[k]), FadeOut(labels[k - 1]), FadeIn(labels[k]),
                          run_time=tracker.duration * 0.18)
        self.wipe()

        fs = [1, 2, 3, 4, 6, 12]
        row = VGroup(*[Text(str(v), font_size=64, weight=BOLD, color=TARGET_COLOR) for v in fs]).arrange(RIGHT, buff=1.0)
        t = Text("factors of 12", font_size=48, weight=BOLD).move_to([0, 2.0, 0])
        row.move_to([0, 0.2, 0])
        with self.voiceover(file="s2_03", text="So one, two, three, four, six, and twelve all divide twelve exactly. "
                            "They are the factors of twelve.") as tracker:
            self.play(LaggedStart(*[FadeIn(v, shift=UP * 0.2) for v in row], lag_ratio=0.6),
                      run_time=tracker.duration * 0.5)
            self.wait(tracker.duration * 0.15)
            self.play(FadeIn(t), run_time=tracker.duration * 0.15)

        def arc(i, j, h, c):
            a, b = row[i].get_bottom() + DOWN * 0.15, row[j].get_bottom() + DOWN * 0.15
            return ArcBetweenPoints(a, b, angle=h, color=c, stroke_width=5)
        arcs = [arc(0, 5, PI * 0.55, NUM_COLOR), arc(1, 4, PI * 0.55, GOOD), arc(2, 3, PI * 0.55, PURPLE)]
        rest = tex(r"4 \times 3", size=60, colors={0: MUTED}).move_to([0, -3.0, 0])
        stop = Text("already found: stop", font_size=36, color=MUTED).next_to(rest, RIGHT, buff=0.5)
        with self.voiceover(file="s2_04", text="To find them all, go in pairs. One times twelve, two times six, three "
                            "times four. The next pair would be four times three, and we already have it. So we "
                            "stop.") as tracker:
            self.wait(tracker.duration * 0.15)
            for a in arcs:
                self.play(Create(a), run_time=tracker.duration * 0.12)
            self.wait(tracker.duration * 0.08)
            self.play(FadeIn(rest), run_time=tracker.duration * 0.12)
            self.play(FadeIn(stop), run_time=tracker.duration * 0.12)
        self.wipe()

        g = dot_grid(1, 7, 0.9, color=GOOD, r=0.25).move_to([0, 0.2, 0])
        l = tex(r"1 \times 7", size=76, colors={0: GOOD}).move_to([0, 1.8, 0])
        with self.voiceover(file="s2_05", text="Now try seven dots. Only one rectangle works: one row of "
                            "seven.") as tracker:
            self.play(FadeIn(g), run_time=tracker.duration * 0.3)
            self.wait(tracker.duration * 0.2)
            self.play(FadeIn(l), run_time=tracker.duration * 0.25)
        p = Text("7 is a prime number", font_size=52, weight=BOLD, color=GOOD).move_to([0, -1.3, 0])
        d = Text("exactly two factors: 1 and itself", font_size=40).move_to([0, -2.3, 0])
        with self.voiceover(file="s2_06", text="A number with exactly two factors, one and itself, is called a prime "
                            "number.") as tracker:
            self.play(FadeIn(d), run_time=tracker.duration * 0.35)
            self.wait(tracker.duration * 0.15)
            self.play(FadeIn(p), run_time=tracker.duration * 0.25)
        self.wipe()

    # ==================================================================== finding primes
    def sieve(self):
        cells = {}
        for n in range(1, 31):
            r, c = divmod(n - 1, 10)
            pos = [1.22 * (c - 4.5), 1.1 - 1.3 * r, 0]
            box = RoundedRectangle(width=1.05, height=1.05, corner_radius=0.12, stroke_color=MUTED, stroke_width=2,
                                   fill_color=CARD, fill_opacity=1)
            cells[n] = VGroup(box, Text(str(n), font_size=38, weight=BOLD)).move_to(pos)
        grid = VGroup(*cells.values())
        cap = Text("find the primes", font_size=42, weight=BOLD).move_to([0, 2.55, 0])

        def drop(ns, color):
            return [a for n in ns for a in (cells[n][1].animate.set_opacity(0.18),
                                            cells[n][0].animate.set_stroke(color, 2, 0.45))]

        def keep(n, color):
            return [cells[n][0].animate.set_stroke(color, 6), cells[n][1].animate.set_color(color)]
        with self.voiceover(file="s2_07", text="Here are the numbers from one to thirty. Let's find the primes. First, "
                            "remove one. It has only one factor.") as tracker:
            self.play(FadeIn(grid), run_time=tracker.duration * 0.3)
            self.play(FadeIn(cap), run_time=tracker.duration * 0.15)
            self.wait(tracker.duration * 0.12)
            self.play(*drop([1], MUTED), run_time=tracker.duration * 0.15)
        m2 = [n for n in range(4, 31, 2)]
        m3 = [n for n in range(9, 31, 3) if n % 2]
        m5 = [25]
        with self.voiceover(file="s2_08", text="Keep two, and remove its other multiples. Keep three, and do the same. "
                            "Then five. We can stop here, because seven times seven is already more than "
                            "thirty.") as tracker:
            for n, ms, w in ((2, m2, 0.16), (3, m3, 0.16), (5, m5, 0.1)):
                self.play(*keep(n, PRIME_COLOR[n]), run_time=tracker.duration * 0.06)
                self.play(*drop(ms, PRIME_COLOR[n]), run_time=tracker.duration * w)
        left = [n for n in range(7, 31) if all(n % k for k in (2, 3, 5))]
        with self.voiceover(file="s2_09", text="The numbers left are prime. Two, three, five, seven, eleven, thirteen, "
                            "seventeen, nineteen, twenty-three, and twenty-nine.") as tracker:
            self.wait(tracker.duration * 0.3)
            self.play(LaggedStart(*[AnimationGroup(*keep(n, TARGET_COLOR)) for n in left], lag_ratio=0.7),
                      run_time=tracker.duration * 0.6)
        self.wipe()

    # ==================================================================== short: what is a number made of
    def made_of(self):
        q = self.ask("What is 60 made of?", size=66)
        with self.voiceover(file="s2_10", text="What is the number sixty made of?") as tracker:
            self.play(FadeIn(q), run_time=tracker.duration * 0.4)
        self.play(FadeOut(q), run_time=0.4)

        sh = np.array([-3.4, 0.1, 0])
        b1, l1 = tree({"r": (60, 0, 1.9, None), "a": (6, -1.4, 0.4, "r"), "b": (10, 1.4, 0.4, "r"),
                       "a1": (2, -2.1, -1.1, "a"), "a2": (3, -0.7, -1.1, "a"), "b1": (2, 0.7, -1.1, "b"),
                       "b2": (5, 2.1, -1.1, "b")}, sh)

        def grow(balls, lines, keys):
            return [Create(lines[k]) for k in keys] + [FadeIn(balls[k], scale=0.7) for k in keys]
        with self.voiceover(file="s2_11", text="Let's split it. Sixty is six times ten. Six is two times three. Ten is "
                            "two times five.") as tracker:
            self.play(FadeIn(b1["r"]), run_time=tracker.duration * 0.15)
            self.wait(tracker.duration * 0.08)
            for keys in (("a", "b"), ("a1", "a2"), ("b1", "b2")):
                self.play(*grow(b1, l1, keys), run_time=tracker.duration * 0.15)
                self.wait(tracker.duration * 0.07)
        res = tex("60", "=", "2", r"\cdot", "2", r"\cdot", "3", r"\cdot", "5", size=84,
                  colors={2: NUM_COLOR, 4: NUM_COLOR, 6: GOOD, 8: PURPLE}).move_to([0, -2.75, 0])
        with self.voiceover(file="s2_12", text="Now every branch ends in a prime number, so we stop. Sixty is two times "
                            "two times three times five.") as tracker:
            self.wait(tracker.duration * 0.4)
            self.play(FadeIn(res[:2]), *[TransformFromCopy(b1[k][1], res[i]) for k, i in
                                         (("a1", 2), ("b1", 4), ("a2", 6), ("b2", 8))],
                      *[FadeIn(res[i]) for i in (3, 5, 7)], run_time=tracker.duration * 0.4)
        b2, l2 = tree({"r": (60, 0, 1.9, None), "a": (4, -1.4, 0.4, "r"), "b": (15, 1.4, 0.4, "r"),
                       "a1": (2, -2.1, -1.1, "a"), "a2": (2, -0.7, -1.1, "a"), "b1": (3, 0.7, -1.1, "b"),
                       "b2": (5, 2.1, -1.1, "b")}, np.array([3.4, 0.1, 0]))
        with self.voiceover(file="s2_13", text="What if we start differently? Sixty is also four times fifteen. Four is "
                            "two times two, and fifteen is three times five, which gives us the same primes.") as tracker:
            self.play(FadeIn(b2["r"]), run_time=tracker.duration * 0.15)
            self.wait(tracker.duration * 0.05)
            for keys in (("a", "b"), ("a1", "a2"), ("b1", "b2")):
                self.play(*grow(b2, l2, keys), run_time=tracker.duration * 0.14)
                self.wait(tracker.duration * 0.05)
            self.play(Circumscribe(res, color=TARGET_COLOR), run_time=tracker.duration * 0.15)
        self.wipe(0.4)
        t = VGroup(Text("Every whole number above 1", font_size=48, weight=BOLD),
                   Text("is built from primes in only one way", font_size=48, weight=BOLD, color=TARGET_COLOR),
                   Text("Fundamental theorem of arithmetic", font_size=36, color=MUTED)).arrange(DOWN, buff=0.45)
        with self.voiceover(file="s2_14", text="This always happens. Every whole number above one is built from primes, "
                            "in only one way. This is the fundamental theorem of arithmetic.") as tracker:
            self.wait(tracker.duration * 0.1)
            self.play(FadeIn(t[0]), run_time=tracker.duration * 0.2)
            self.play(FadeIn(t[1]), run_time=tracker.duration * 0.2)
            self.wait(tracker.duration * 0.15)
            self.play(FadeIn(t[2]), run_time=tracker.duration * 0.15)
        self.wipe()

    # ==================================================================== the division method
    def method(self):
        rule = VGroup(node("smallest prime first", NUM_COLOR, 8.2, 1.1, 42),
                      node("as many times as possible", GOOD, 8.2, 1.1, 42),
                      node("then the next prime", PURPLE, 8.2, 1.1, 42)).arrange(DOWN, buff=0.55)
        with self.voiceover(file="s2_15", text="For big numbers, here is a method that always works. Divide by the "
                            "smallest prime, as many times as you can. Then go to the next prime.") as tracker:
            self.wait(tracker.duration * 0.3)
            for r in rule:
                self.play(FadeIn(r, shift=DOWN * 0.2), run_time=tracker.duration * 0.12)
                self.wait(tracker.duration * 0.08)
        self.wipe()

        vals, ps = [360, 180, 90, 45, 15, 5, 1], [2, 2, 2, 3, 3, 5]
        y0, dy, x0 = 2.45, 0.83, -2.6
        L = [Text(str(p), font_size=44, weight=BOLD, color=PRIME_COLOR[p]).move_to([x0 - 0.7, y0 - dy * k, 0])
             for k, p in enumerate(ps)]
        R = [Text(str(v), font_size=44).move_to([x0 + 0.9, y0 - dy * k, 0]) for k, v in enumerate(vals)]
        bar = Line([x0, y0 + 0.4, 0], [x0, y0 - dy * 5 - 0.4, 0], color=MUTED, stroke_width=4)

        def step(k):
            return [FadeIn(L[k], shift=RIGHT * 0.15), FadeIn(R[k + 1], shift=DOWN * 0.2)]
        with self.voiceover(file="s2_16", text="Take three hundred sixty. Divide by two, and we get one hundred eighty. By two "
                            "again, we get ninety. And once more, we get forty-five.") as tracker:
            self.play(FadeIn(R[0]), Create(bar), run_time=tracker.duration * 0.2)
            for k in range(3):
                self.play(*step(k), run_time=tracker.duration * 0.12)
                self.wait(tracker.duration * 0.12)
        with self.voiceover(file="s2_17", text="Forty-five is odd, so we go to three, which gives fifteen. Three again gives "
                            "five. And five divided by five is one. We are finished.") as tracker:
            self.wait(tracker.duration * 0.18)
            for k in range(3, 6):
                self.play(*step(k), run_time=tracker.duration * 0.1)
                self.wait(tracker.duration * 0.12)
        e1 = tex("360 =", r"2 \cdot 2 \cdot 2", r"\cdot", r"3 \cdot 3", r"\cdot", "5", size=58,
                 colors={1: NUM_COLOR, 3: GOOD, 5: PURPLE}).move_to([3.1, 0.9, 0])
        e2 = tex("360 =", "2^3", r"\cdot", "3^2", r"\cdot", "5", size=76,
                 colors={1: NUM_COLOR, 3: GOOD, 5: PURPLE}).move_to([3.1, -0.8, 0])
        with self.voiceover(file="s2_18", text="So three hundred sixty is two times two times two, times three times "
                            "three, times five. We write it shorter with powers. The small number says how many times. "
                            "We will study them later in this course.") as tracker:
            self.play(FadeIn(e1), run_time=tracker.duration * 0.3)
            self.wait(tracker.duration * 0.12)
            self.play(TransformFromCopy(e1, e2), run_time=tracker.duration * 0.2)
        self.wipe()

    # ==================================================================== short: why 1 is not prime
    def one(self):
        t = Text("one number, one list of primes", font_size=48, weight=BOLD)
        with self.voiceover(file="s2_19", text="We saw that every number has only one list of primes. And this explains "
                            "something strange.") as tracker:
            self.play(FadeIn(t), run_time=tracker.duration * 0.4)
        self.wipe()
        q = self.ask("Why is 1 not a prime number?", size=60)
        with self.voiceover(file="s2_20", text="Why is one not a prime number?") as tracker:
            self.play(FadeIn(q), run_time=tracker.duration * 0.4)
        self.play(up(q, 2.5, 0.6), run_time=0.4)
        rows = VGroup(tex("6 =", r"2 \cdot 3", size=72, colors={1: TARGET_COLOR}),
                      tex("6 =", r"1 \cdot{}", r"2 \cdot 3", size=72, colors={1: ACCENT, 2: TARGET_COLOR}),
                      tex("6 =", r"1 \cdot 1 \cdot{}", r"2 \cdot 3", size=72, colors={1: ACCENT, 2: TARGET_COLOR}),
                      tex("6 =", r"1 \cdot 1 \cdot 1 \cdot 1 \cdots", size=72, colors={1: ACCENT}))
        rows.arrange(DOWN, buff=0.5, aligned_edge=LEFT).move_to([0, -0.6, 0])
        with self.voiceover(file="s2_21", text="Suppose it was prime. Then six is two times three. But also one times two "
                            "times three. And one times one times two times three. It never ends.") as tracker:
            self.wait(tracker.duration * 0.12)
            for k, r in enumerate(rows):
                self.play(FadeIn(r, shift=DOWN * 0.15), run_time=tracker.duration * 0.12)
                self.wait(tracker.duration * 0.09)
        self.wipe(0.4)
        r = VGroup(Text("1 is not prime", font_size=60, weight=BOLD, color=ACCENT),
                   tex("6 =", r"2 \cdot 3", size=84, colors={1: TARGET_COLOR}),
                   Text("only one answer", font_size=44, weight=BOLD, color=GOOD)).arrange(DOWN, buff=0.6)
        with self.voiceover(file="s2_22", text="Then a number would have many lists of primes, not one. So we say that "
                            "one is not prime. Now six has only one answer: two times three.") as tracker:
            self.wait(tracker.duration * 0.3)
            self.play(FadeIn(r[0]), run_time=tracker.duration * 0.2)
            self.wait(tracker.duration * 0.08)
            self.play(FadeIn(r[1]), FadeIn(r[2]), run_time=tracker.duration * 0.2)
        self.wipe()

    # ==================================================================== short: HCF
    def hcf(self):
        t = Text("Now let's compare two numbers", font_size=52, weight=BOLD)
        with self.voiceover(file="s2_23", text="Now that we can open a number, and see its primes, we can compare two "
                            "numbers.") as tracker:
            self.play(FadeIn(t), run_time=tracker.duration * 0.4)
        self.wipe()

        x0, u = -5.2, 0.165
        c1 = Line([x0, 1.0, 0], [x0 + 48 * u, 1.0, 0], color=TARGET_COLOR, stroke_width=22)
        c2 = Line([x0, -0.8, 0], [x0 + 60 * u, -0.8, 0], color=ORANGE, stroke_width=22)
        n1 = tex(r"48\,\mathrm{m}", size=56, colors={0: TARGET_COLOR}).next_to(c1, UP, buff=0.3)
        n2 = tex(r"60\,\mathrm{m}", size=56, colors={0: ORANGE}).next_to(c2, UP, buff=0.3)
        ask = Text("longest equal piece?", font_size=46, weight=BOLD).move_to([0, -2.4, 0])
        with self.voiceover(file="s2_24", text="You have two cables, forty-eight metres and sixty metres long. You want to "
                            "cut both into equal pieces, with nothing left over. What is the longest piece you can "
                            "make?") as tracker:
            self.play(Create(c1), FadeIn(n1), run_time=tracker.duration * 0.2)
            self.play(Create(c2), FadeIn(n2), run_time=tracker.duration * 0.15)
            self.wait(tracker.duration * 0.33)
            self.play(FadeIn(ask), run_time=tracker.duration * 0.15)
        cables = VGroup(c1, c2, n1, n2)
        self.play(FadeOut(cables), FadeOut(ask), run_time=0.4)
        h = VGroup(Text("Highest common factor", font_size=56, weight=BOLD, color=TARGET_COLOR),
                   Text("the biggest number that divides both", font_size=42)).arrange(DOWN, buff=0.5)
        with self.voiceover(file="s2_25", text="The length must divide forty-eight, and also sixty. So we need the biggest "
                            "factor that they share: the highest common factor, or H C F.") as tracker:
            self.wait(tracker.duration * 0.3)
            self.play(FadeIn(h[1]), run_time=tracker.duration * 0.2)
            self.wait(tracker.duration * 0.12)
            self.play(FadeIn(h[0]), run_time=tracker.duration * 0.15)
        self.wipe(0.4)

        f1 = tex("48", "=", "2", r"\cdot", "2", r"\cdot", "2", r"\cdot", "2", r"\cdot", "3", size=76,
                 colors={0: TARGET_COLOR, 2: NUM_COLOR, 4: NUM_COLOR, 6: NUM_COLOR, 8: NUM_COLOR, 10: GOOD}).move_to([0, 1.0, 0])
        f2 = tex("60", "=", "2", r"\cdot", "2", r"\cdot", "3", r"\cdot", "5", size=76,
                 colors={0: ORANGE, 2: NUM_COLOR, 4: NUM_COLOR, 6: GOOD, 8: PURPLE}).move_to([0, -1.0, 0]).align_to(f1, LEFT)
        with self.voiceover(file="s2_26", text="Open both numbers. Forty-eight is two times two times two times two times "
                            "three. Sixty is two times two times three times five.") as tracker:
            self.wait(tracker.duration * 0.12)
            self.play(Write(f1), run_time=tracker.duration * 0.35)
            self.wait(tracker.duration * 0.05)
            self.play(Write(f2), run_time=tracker.duration * 0.3)
        self.wipe(0.4)
        v = Venn()
        with self.voiceover(file="s2_27", text="Put the primes in two circles. The ones they share go in the middle: two, "
                            "two, and three.") as tracker:
            self.play(FadeIn(v.frame), run_time=tracker.duration * 0.2)
            self.play(FadeIn(v.left), FadeIn(v.right), run_time=tracker.duration * 0.2)
            self.wait(tracker.duration * 0.12)
            for b in v.mid:
                self.play(FadeIn(b, scale=1.6), run_time=tracker.duration * 0.12)
        r = tex(r"\text{HCF} =", r"2 \cdot 2 \cdot 3", "=", "12", size=64, colors={3: TARGET_COLOR}).move_to([0, 2.75, 0])
        with self.voiceover(file="s2_28", text="Multiply the middle. Two times two times three is twelve.") as tracker:
            self.play(v.left.animate.set_opacity(0.2), v.right.animate.set_opacity(0.2), run_time=tracker.duration * 0.25)
            self.play(FadeIn(r), run_time=tracker.duration * 0.35)
        self.wipe(0.4)

        def cut(line, n):
            a, b = line.get_start(), line.get_end()
            return VGroup(*[Line(a + (b - a) * (k / n) + RIGHT * 0.05, a + (b - a) * ((k + 1) / n) - RIGHT * 0.05,
                                 color=line.get_color(), stroke_width=22) for k in range(n)])
        p1, p2 = cut(c1, 4), cut(c2, 5)
        tag = VGroup(*[tex("12", size=44).next_to(s, DOWN, buff=0.22) for s in (*p1, *p2)])
        k1, k2 = (Text(t, font_size=38, weight=BOLD).move_to([5.7, y, 0]) for t, y in (("× 4", 1.0), ("× 5", -0.8)))
        ans = tex(r"12\,\mathrm{m}\text{ pieces}", size=64, colors={0: TARGET_COLOR}).move_to([0, -2.5, 0])
        with self.voiceover(file="s2_29", text="So each piece is twelve metres. We get four pieces from the first cable, "
                            "and five from the second. Nothing is left over.") as tracker:
            self.play(FadeIn(p1), FadeIn(p2), FadeIn(tag), FadeIn(ans), run_time=tracker.duration * 0.3)
            self.play(FadeIn(k1), run_time=tracker.duration * 0.2)
            self.play(FadeIn(k2), run_time=tracker.duration * 0.2)
        self.wipe()

    # ==================================================================== short: LCM
    def lcm(self):
        def lamp(x, color, text):
            c = Circle(radius=0.75, stroke_color=color, stroke_width=6, fill_color=color, fill_opacity=0.15).move_to([x, 0.8, 0])
            return VGroup(c, tex(text, size=52, colors={0: color}).next_to(c, DOWN, buff=0.4))
        t = VGroup(node("biggest shared factor", MUTED, 8.2, 1.1, 42),
                   node("next: smallest shared multiple", TARGET_COLOR, 8.2, 1.1, 42)).arrange(DOWN, buff=0.6)
        with self.voiceover(file="s2_47", text="We found the biggest factor that two numbers share. Now, let's see the "
                            "next idea: the smallest multiple that they share.") as tracker:
            self.play(FadeIn(t[0]), run_time=tracker.duration * 0.2)
            self.wait(tracker.duration * 0.3)
            self.play(FadeIn(t[1], shift=DOWN * 0.2), run_time=tracker.duration * 0.2)
        self.wipe()

        A, B = lamp(-2.8, TARGET_COLOR, r"\text{every }48\,\mathrm{s}"), lamp(2.8, ORANGE, r"\text{every }60\,\mathrm{s}")
        ask = Text("When do they blink together again?", font_size=46, weight=BOLD).move_to([0, -2.4, 0])
        with self.voiceover(file="s2_30", text="Two lights blink together now. One blinks every forty-eight seconds, the "
                            "other every sixty seconds. When will they blink together again?") as tracker:
            self.play(FadeIn(A[0]), FadeIn(B[0]), run_time=tracker.duration * 0.12)
            self.play(A[0].animate(rate_func=there_and_back).set_fill(opacity=1),
                      B[0].animate(rate_func=there_and_back).set_fill(opacity=1), run_time=tracker.duration * 0.12)
            self.play(FadeIn(A[1]), run_time=tracker.duration * 0.2)
            self.play(FadeIn(B[1]), run_time=tracker.duration * 0.2)
            self.play(FadeIn(ask), run_time=tracker.duration * 0.15)
        self.wipe(0.4)
        h = VGroup(Text("Lowest common multiple", font_size=56, weight=BOLD, color=TARGET_COLOR),
                   Text("the smallest number that both divide", font_size=42)).arrange(DOWN, buff=0.5)
        with self.voiceover(file="s2_31", text="We need a time that is a multiple of forty-eight, and also of sixty. The "
                            "smallest one is the lowest common multiple, or L C M.") as tracker:
            self.wait(tracker.duration * 0.3)
            self.play(FadeIn(h[1]), run_time=tracker.duration * 0.2)
            self.wait(tracker.duration * 0.1)
            self.play(FadeIn(h[0]), run_time=tracker.duration * 0.15)
        self.wipe(0.4)

        v = Venn()
        with self.voiceover(file="s2_32", text="Put the primes of both numbers in two circles again, with the shared ones "
                            "in the middle. This time, multiply everything you see.") as tracker:
            self.play(FadeIn(v.all), run_time=tracker.duration * 0.3)
            self.wait(tracker.duration * 0.3)
            self.play(*[b[0].animate(rate_func=there_and_back).set_stroke(width=12) for g in (v.left, v.mid, v.right) for b in g],
                      run_time=tracker.duration * 0.25)
        r = tex(r"\text{LCM} =", r"2 \cdot 2", r"\cdot", r"2 \cdot 2 \cdot 3", r"\cdot", "5", "=", "240", size=60,
                colors={1: TARGET_COLOR, 5: ORANGE, 7: TARGET_COLOR}).move_to([0, 2.75, 0])
        with self.voiceover(file="s2_33", text="Two times two on the left. Two times two times three in the middle. And five "
                            "on the right. All together, that makes two hundred forty.") as tracker:
            for part, w in ((r[:2], 0.2), (r[2:4], 0.22), (r[4:6], 0.15), (r[6:], 0.15)):
                self.play(FadeIn(part), run_time=tracker.duration * w)
                self.wait(tracker.duration * 0.04)
        self.wipe(0.4)

        line = NumberLine(x_range=[0, 240, 60], length=11.4, color=MUTED).move_to([0, 0, 0])

        def ticks(step, color, up_):
            g = VGroup()
            for s in range(0, 241, step):
                p = line.n2p(s) + (UP if up_ else DOWN) * 0.55
                g.add(VGroup(Dot(p, radius=0.15, color=color),
                             tex(str(s), size=38).next_to(p, UP if up_ else DOWN, buff=0.28)))
            return g
        ta, tb = ticks(48, TARGET_COLOR, True), ticks(60, ORANGE, False)
        ring = RoundedRectangle(width=1.1, height=3.3, corner_radius=0.3, color=GOOD, stroke_width=5).move_to(line.n2p(240))
        ans = tex(r"240\,\mathrm{s} = 4\,\mathrm{min}", size=68, colors={0: GOOD}).move_to([0, -2.7, 0])
        with self.voiceover(file="s2_34", text="So they blink together again after two hundred forty seconds. That is four "
                            "minutes.") as tracker:
            self.play(FadeIn(line), LaggedStart(*[FadeIn(t) for t in ta], lag_ratio=0.3),
                      LaggedStart(*[FadeIn(t) for t in tb], lag_ratio=0.3), run_time=tracker.duration * 0.45)
            self.play(Create(ring), run_time=tracker.duration * 0.15)
            self.play(FadeIn(ans), run_time=tracker.duration * 0.2)
        self.wipe()

    # ==================================================================== HCF and LCM together
    def compare(self):
        v = Venn()
        with self.voiceover(file="s2_35", text="But why do we count the middle only once? Because the result needs four "
                            "twos for forty-eight. Those four already include the two twos that sixty needs.") as tracker:
            self.play(FadeIn(v.all), run_time=tracker.duration * 0.15)
            self.wait(tracker.duration * 0.2)
            twos = VGroup(*v.left, v.mid[0], v.mid[1])
            self.play(v.mid[2].animate.set_opacity(0.2), v.right.animate.set_opacity(0.2),
                      *[b[0].animate.set_stroke(TARGET_COLOR, 9) for b in twos], run_time=tracker.duration * 0.2)
            self.wait(tracker.duration * 0.12)
            self.play(v.left.animate.set_opacity(0.2), *[b[0].animate.set_stroke(ORANGE, 9) for b in (v.mid[0], v.mid[1])],
                      run_time=tracker.duration * 0.2)
        self.wipe()

        c = VGroup(tex(r"\text{HCF} \times \text{LCM}", "=", r"\text{product of the two numbers}", size=56,
                       colors={0: TARGET_COLOR}),
                   tex(r"12 \times 240", "=", "2880", size=72, colors={2: GOOD}),
                   tex(r"48 \times 60", "=", "2880", size=72, colors={2: GOOD})).arrange(DOWN, buff=0.75)
        with self.voiceover(file="s2_36", text="Here is a useful check. The H C F times the L C M equals the product of the "
                            "two numbers. Twelve times two hundred forty is two thousand eight hundred eighty. And "
                            "forty-eight times sixty is the same.") as tracker:
            self.wait(tracker.duration * 0.1)
            self.play(FadeIn(c[0]), run_time=tracker.duration * 0.25)
            self.wait(tracker.duration * 0.08)
            self.play(FadeIn(c[1]), run_time=tracker.duration * 0.2)
            self.wait(tracker.duration * 0.08)
            self.play(FadeIn(c[2]), run_time=tracker.duration * 0.15)
        self.wipe()

        mist = Text("don't mix them", font_size=42, weight=BOLD, color=ACCENT).move_to([0, 2.5, 0])
        cards = VGroup(*[VGroup(node(h, col, 3.0, 1.0, 44), tex(m, size=60), Text(n, font_size=34, color=MUTED))
                         .arrange(DOWN, buff=0.45) for h, col, m, n in
                         (("HCF", NUM_COLOR, r"12 \le 48", "divides both: small"),
                          ("LCM", TARGET_COLOR, r"240 \ge 60", "multiple of both: big"))]).arrange(RIGHT, buff=1.8)
        cards.move_to([0, -0.4, 0])
        with self.voiceover(file="s2_37", text="A common mistake is to mix them. The H C F divides both numbers, so it is "
                            "never bigger than the smaller one. The L C M is a multiple of both, so it is never smaller "
                            "than the bigger one.") as tracker:
            self.play(FadeIn(mist), run_time=tracker.duration * 0.15)
            self.play(FadeIn(cards[0]), run_time=tracker.duration * 0.2)
            self.wait(tracker.duration * 0.2)
            self.play(FadeIn(cards[1]), run_time=tracker.duration * 0.2)
        self.wipe()

        s = VGroup(tex("8 =", r"2 \cdot 2 \cdot 2", size=72, colors={1: NUM_COLOR}),
                   tex("15 =", r"3 \cdot 5", size=72, colors={1: GOOD})).arrange(RIGHT, buff=1.8).move_to([0, 1.6, 0])
        s2 = VGroup(tex(r"\text{HCF} =", "1", size=72, colors={1: TARGET_COLOR}),
                    tex(r"\text{LCM} = 8 \times 15 =", "120", size=72, colors={1: TARGET_COLOR})).arrange(DOWN, buff=0.7)
        s2.move_to([0, -1.2, 0])
        with self.voiceover(file="s2_38", text="And sometimes, two numbers share no prime at all, like eight and fifteen. Then "
                            "the H C F is one, and the L C M is simply the product, which is one hundred "
                            "twenty.") as tracker:
            self.wait(tracker.duration * 0.15)
            self.play(FadeIn(s), run_time=tracker.duration * 0.25)
            self.wait(tracker.duration * 0.05)
            self.play(FadeIn(s2[0]), run_time=tracker.duration * 0.15)
            self.play(FadeIn(s2[1]), run_time=tracker.duration * 0.2)
        self.wipe()

    # ==================================================================== revision map
    def revision(self):
        """Everything from this video on one page (also the PNG for the students)."""
        r = RevisionMap(2)
        with self.voiceover(file="s2_41", text="Now, let's revise everything on one page. Factors divide a number "
                            "exactly, and we find them in pairs. A prime number has exactly two factors: one and "
                            "itself.") as tracker:
            self.play(FadeOut(self.header), FadeIn(r.root, scale=0.8), run_time=tracker.duration * 0.18)
            self.show_cards(r, tracker, ((0.08, 0), (0.22, 1)))
        self.header = None
        with self.voiceover(file="s2_42", text="Every whole number above one is built from primes, in only one way. To find "
                            "them, divide by the smallest prime as many times as you can, then go to the next "
                            "one.") as tracker:
            self.show_cards(r, tracker, ((0.05, 2), (0.3, 3)))
        with self.voiceover(file="s2_43", text="For the H C F, multiply the primes that both numbers share. For the L C M, "
                            "multiply all the primes, but count the shared ones only once.") as tracker:
            self.show_cards(r, tracker, ((0.02, 4), (0.3, 5)))
        with self.voiceover(file="s2_44", text="To check your work, multiply the H C F by the L C M. You must get the "
                            "product of the two numbers. And remember the common mistakes: one is not a prime number, "
                            "and don't mix the H C F with the L C M.") as tracker:
            self.show_cards(r, tracker, ((0.05, 6), (0.36, 7)))
        with self.voiceover(file="s2_45", text="You can download this map as an image. The link is in the "
                            "description.") as tracker:
            self.play(r.root[0].animate.set_stroke(TARGET_COLOR, 6), run_time=tracker.duration * 0.3)
        self.wait(2)
        self.wipe()

    # ==================================================================== back to the map
    def recap(self):
        m = ArithmeticMap(done=1)
        with self.voiceover(file="s2_39", text="Back to our map. Remember: every number is built from primes, in only one "
                            "way. The shared primes give the H C F, and all of them give the L C M.") as tracker:
            self.play(FadeIn(m.shown), run_time=tracker.duration * 0.15)
            self.play(*m.light(1), run_time=tracker.duration * 0.12)
            self.play(Write(m.rules[1]), run_time=tracker.duration * 0.3)
        self.play(FadeOut(m.shown), FadeOut(m.rules[1]), run_time=0.5)

        e = VGroup(tex(r"12 \div 4", "=", "3", size=84, colors={2: GOOD}),
                   tex(r"3 \div 4", "=", r"\;?", size=84, colors={2: ACCENT})).arrange(DOWN, buff=0.7).move_to([0, 0.8, 0])
        a = Text("fractions", font_size=54, color=GOOD, weight=BOLD).move_to([0, -2.0, 0])
        with self.voiceover(file="s2_40", text="We saw that twelve divided by four is three. But what is three divided by "
                            "four? No integer works. To answer that, we need fractions, which we will see "
                            "in the next video.") as tracker:
            self.play(FadeIn(e[0]), run_time=tracker.duration * 0.25)
            self.wait(tracker.duration * 0.05)
            self.play(FadeIn(e[1]), run_time=tracker.duration * 0.2)
            self.wait(tracker.duration * 0.2)
            self.play(FadeIn(a, shift=UP * 0.2), run_time=tracker.duration * 0.15)
        # stays on screen for YouTube's end screen
        self.play(FadeIn(Text("next video: Arithmetic 1.3", font_size=34, color=MUTED).move_to([0, -2.9, 0])),
                  run_time=0.5)
        self.wait(6)
        self.wipe(0.6)
