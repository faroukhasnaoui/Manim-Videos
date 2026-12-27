"""
Episode 1 - Arithmetic | Scene 1: Integers

Render from the project root (Manim-Videos/):
    make scene SERIES=engmath EP=01 S=1          # quick preview, 480p
    make scene SERIES=engmath EP=01 S=1 Q=h      # final quality, 1080p60
"""
from manim import *
from manim_voiceover import VoiceoverScene

from style import *
from voice import RecordedVoice
from arith import *


class Integers(Lesson, VoiceoverScene):
    def construct(self):
        self.camera.background_color = BG
        self.set_speech_service(RecordedVoice())
        self.header = section_header("1 · Integers")
        self.place_value()
        self.line()
        self.add_subtract()
        self.signs()
        self.order()
        self.laws()
        self.rounding()
        self.revision()
        self.recap()

    # ==================================================================== place value
    def place_value(self):
        title = Text("1  Integers", font_size=84, weight=BOLD, color=TARGET_COLOR)
        with self.voiceover(file="s1_01", text="Part one. Integers.") as tracker:
            self.play(FadeIn(title, scale=0.9), run_time=tracker.duration * 0.8)
        self.play(FadeOut(title), FadeIn(self.header), run_time=0.5)

        digits = VGroup(*[Text(str(d), font_size=60, weight=BOLD, color=NUM_COLOR) for d in range(10)])
        digits.arrange(RIGHT, buff=0.65)
        with self.voiceover(file="s1_02", text="We write every number with only ten digits, from zero to "
                            "nine.") as tracker:
            self.play(LaggedStart(*[FadeIn(d, shift=UP * 0.2) for d in digits], lag_ratio=0.2),
                      run_time=tracker.duration * 0.8)
        self.wipe()

        q = self.ask("How can ten digits", "write any number?")
        with self.voiceover(file="s1_03", text="But how can ten digits write any number? The answer is "
                            "position.") as tracker:
            self.play(FadeIn(q), run_time=tracker.duration * 0.3)
            self.wait(tracker.duration * 0.6)
        self.wipe()

        cols = [TARGET_COLOR, NUM_COLOR, GOOD]
        names = VGroup(*[Text(t, font_size=36, color=MUTED).move_to([x, 2.2, 0]) for t, x in
                         (("hundreds", -3.8), ("tens", 0), ("units", 3.8))])

        def digit(d, x, c):
            return Text(d, font_size=130, weight=BOLD, color=c).move_to([x, 0.8, 0])

        def worth(vals):
            g = VGroup(*[Text(v, font_size=54, color=c).move_to([x, -0.9, 0])
                         for v, x, c in zip(vals, (-3.8, 0, 3.8), cols)])
            return g
        pluses = VGroup(*[Text("+", font_size=54, color=MUTED).move_to([x, -0.9, 0]) for x in (-1.9, 1.9)])
        d1 = VGroup(*[digit(d, x, c) for d, x, c in zip("347", (-3.8, 0, 3.8), cols)])
        w1 = worth(("300", "40", "7"))
        with self.voiceover(file="s1_04", text="Take three hundred forty-seven. The three stands for three hundreds. "
                            "The four, for four tens. And the seven, for seven units.") as tracker:
            self.play(FadeIn(d1), run_time=tracker.duration * 0.2)
            for k in range(3):
                extra = [FadeIn(pluses[k - 1])] if k else []
                self.play(FadeIn(names[k]), FadeIn(w1[k], shift=DOWN * 0.3), *extra, run_time=tracker.duration * 0.22)

        w2 = worth(("700", "40", "3"))
        name = Text("place value", font_size=52, weight=BOLD, color=TARGET_COLOR).move_to([0, -2.6, 0])
        with self.voiceover(file="s1_05", text="Same digits, another order, another number. In seven hundred "
                            "forty-three, the seven is now worth seven hundred. This is called place value.") as tracker:
            self.play(d1[2].animate(path_arc=PI / 2).move_to([-3.8, 0.8, 0]).set_color(cols[0]),
                      d1[0].animate(path_arc=PI / 2).move_to([3.8, 0.8, 0]).set_color(cols[2]),
                      FadeOut(w1[0]), FadeOut(w1[2]), run_time=tracker.duration * 0.25)
            self.play(FadeIn(w2[0]), FadeIn(w2[2]), run_time=tracker.duration * 0.2)
            self.wait(tracker.duration * 0.2)
            self.play(FadeIn(name), run_time=tracker.duration * 0.2)
        self.wipe()

    # ==================================================================== number line
    def line(self):
        nat = number_line(0, 8, 11, 0)
        label = Text("natural numbers", font_size=46, weight=BOLD, color=NUM_COLOR).move_to([0, 2.3, 0])
        with self.voiceover(file="s1_06", text="Zero, one, two, three, and so on. These are the natural numbers. We "
                            "can place them on a line, with equal steps.") as tracker:
            self.play(Create(nat), run_time=tracker.duration * 0.55)
            self.play(FadeIn(label), run_time=tracker.duration * 0.15)

        a, b = Dot(nat.n2p(4), radius=0.16, color=NUM_COLOR), Dot(nat.n2p(7), radius=0.16, color=TARGET_COLOR)
        arrow = Arrow(nat.n2p(1) + UP * 0.8, nat.n2p(7) + UP * 0.8, buff=0, color=MUTED, stroke_width=5)
        big = Text("bigger", font_size=32, color=MUTED).next_to(arrow, UP, buff=0.12)
        cmp1 = VGroup(tex("7", ">", "4", colors={0: TARGET_COLOR, 2: NUM_COLOR}),
                      tex("4", "<", "7", colors={2: TARGET_COLOR, 0: NUM_COLOR})).arrange(RIGHT, buff=2).move_to([0, -2.0, 0])
        with self.voiceover(file="s1_07", text="Going right, the numbers get bigger. So seven is greater than four, "
                            "and four is less than seven.") as tracker:
            self.play(FadeOut(label), GrowArrow(arrow), FadeIn(big), run_time=tracker.duration * 0.3)
            self.play(FadeIn(a), FadeIn(b), FadeIn(cmp1[0]), run_time=tracker.duration * 0.25)
            self.play(FadeIn(cmp1[1]), run_time=tracker.duration * 0.25)
        self.wipe()

        q = self.ask("What is below zero?")
        ex = VGroup(tex(r"-5\,^\circ\mathrm{C}", size=76, colors={0: NUM_COLOR}),
                    Text("floor −2", font_size=56, color=TARGET_COLOR)).arrange(RIGHT, buff=2.2).move_to([0, -0.6, 0])
        with self.voiceover(file="s1_08", text="But what is below zero? Think of a temperature of minus five degrees, "
                            "or a floor under the ground.") as tracker:
            self.play(FadeIn(q), run_time=tracker.duration * 0.2)
            self.play(up(q, 1.8, 0.65), run_time=tracker.duration * 0.12)
            self.play(FadeIn(ex[0]), run_time=tracker.duration * 0.25)
            self.play(FadeIn(ex[1]), run_time=tracker.duration * 0.25)
        self.wipe()

        full = number_line(-7, 7, 12.6, 0)
        neg = Line(full.n2p(0), full.n2p(-7), color=ACCENT, stroke_width=7)
        pos = Line(full.n2p(0), full.n2p(7), color=NUM_COLOR, stroke_width=7)
        zero = Dot(full.n2p(0), radius=0.15, color=WHITE)
        tags = VGroup(Text("negative", font_size=38, color=ACCENT).move_to([-3.5, 1.0, 0]),
                      Text("positive", font_size=38, color=NUM_COLOR).move_to([3.5, 1.0, 0]))
        whole = Text("integers", font_size=54, weight=BOLD, color=TARGET_COLOR).move_to([0, 2.2, 0])
        with self.voiceover(file="s1_09", text="We extend the line to the left. These are the negative numbers. "
                            "Together with zero and the positive whole numbers, they are the integers.") as tracker:
            self.play(FadeIn(full), run_time=tracker.duration * 0.15)
            self.play(Create(neg), FadeIn(tags[0]), run_time=tracker.duration * 0.25)
            self.play(Create(pos), FadeIn(tags[1]), FadeIn(zero), run_time=tracker.duration * 0.25)
            self.play(FadeIn(whole), run_time=tracker.duration * 0.15)

        p, r = Dot(full.n2p(-6), radius=0.18, color=ACCENT), Dot(full.n2p(-2), radius=0.18, color=TARGET_COLOR)
        cmp2 = tex("-2", ">", "-6", size=84, colors={0: TARGET_COLOR, 2: ACCENT}).move_to([0, -2.0, 0])
        with self.voiceover(file="s1_10", text="The rule does not change: further right is bigger. So minus two is "
                            "greater than minus six, even if six looks bigger than two.") as tracker:
            self.play(FadeOut(whole), FadeOut(tags), run_time=tracker.duration * 0.1)
            self.play(FadeIn(p, scale=2), FadeIn(r, scale=2), run_time=tracker.duration * 0.3)
            self.play(Write(cmp2), run_time=tracker.duration * 0.3)
        self.wipe()

    # ==================================================================== + and -
    def add_subtract(self):
        ln = number_line(-5, 9, 12.6, -0.8)
        dot = Dot(ln.n2p(2), radius=0.17, color=WHITE)
        h1, h2 = hop(ln, 2, 5, GOOD), hop(ln, 2, -4, ACCENT)
        e1 = tex("2", "+", "3", "=", "5", colors={2: GOOD}).move_to([0, 2.2, 0])
        e2 = tex("2", "-", "6", "=", "-4", colors={2: ACCENT}).move_to([0, 2.2, 0])
        with self.voiceover(file="s1_11", text="To add, we move right. Two plus three: start at two, move three steps right, "
                            "and we get five.") as tracker:
            self.play(FadeIn(ln), FadeIn(e1[:3]), run_time=tracker.duration * 0.25)
            self.play(FadeIn(dot, scale=2), run_time=tracker.duration * 0.15)
            self.play(Create(h1), dot.animate.move_to(ln.n2p(5)), run_time=tracker.duration * 0.35)
            self.play(FadeIn(e1[3:]), run_time=tracker.duration * 0.12)
        with self.voiceover(file="s1_12", text="To subtract, we move left. Two minus six: start at two, move six steps left, "
                            "and we land on minus four.") as tracker:
            self.play(FadeOut(e1), FadeOut(h1), run_time=tracker.duration * 0.1)
            self.play(FadeIn(e2[:3]), dot.animate.move_to(ln.n2p(2)), run_time=tracker.duration * 0.2)
            self.play(Create(h2), dot.animate.move_to(ln.n2p(-4)), run_time=tracker.duration * 0.4)
            self.play(FadeIn(e2[3:]), run_time=tracker.duration * 0.12)
        self.wipe()

        q = self.ask("What does it mean", "to add a negative number?")
        with self.voiceover(file="s1_13", text="Now, what does it mean to add a negative number?") as tracker:
            self.play(FadeIn(q), run_time=tracker.duration * 0.5)
        self.wipe()

        def money(y, parts, colors, note, color):
            m = tex(*parts, size=80, colors=colors).move_to([0, y, 0])
            t = Text(note, font_size=34, color=color).next_to(m, DOWN, buff=0.3)
            return m, t
        m1, t1 = money(1.5, ("5", "+", "(-3)", "=", "5", "-", "3", "=", "2"), {2: ACCENT, 5: ACCENT, 6: ACCENT},
                       "adding a debt = losing money", ACCENT)
        m2, t2 = money(-1.2, ("5", "-", "(-3)", "=", "5", "+", "3", "=", "8"), {1: GOOD, 2: GOOD, 5: GOOD, 6: GOOD},
                       "removing a debt = gaining money", GOOD)
        with self.voiceover(file="s1_14", text="Think of money. Adding a debt of three is the same as losing three. So five "
                            "plus minus three is five minus three, which is two.") as tracker:
            self.play(FadeIn(m1[:3]), FadeIn(t1), run_time=tracker.duration * 0.3)
            self.wait(tracker.duration * 0.15)
            self.play(Write(m1[3:7]), run_time=tracker.duration * 0.3)
            self.play(FadeIn(m1[7:]), run_time=tracker.duration * 0.1)
        with self.voiceover(file="s1_15", text="And subtracting a negative number? Taking away a debt of three is like gaining "
                            "three. So five minus minus three is five plus three, which equals eight.") as tracker:
            self.play(FadeIn(m2[:3]), run_time=tracker.duration * 0.15)
            self.play(FadeIn(t2), run_time=tracker.duration * 0.25)
            self.wait(tracker.duration * 0.05)
            self.play(Write(m2[3:7]), run_time=tracker.duration * 0.3)
            self.play(FadeIn(m2[7:]), run_time=tracker.duration * 0.1)
        self.wipe()

        ln = number_line(-5, 5, 11.5, -1.6)
        dot = Dot(ln.n2p(-3), radius=0.17, color=WHITE)
        h = hop(ln, -3, 2, GOOD)
        e = tex("-3", "-", "(-5)", "=", "-3", "+", "5", "=", "2", size=80,
                colors={1: GOOD, 2: GOOD, 5: GOOD, 6: GOOD, 8: TARGET_COLOR}).move_to([0, 1.9, 0])
        with self.voiceover(file="s1_16", text="Let's do one together. Minus three, minus minus five. Minus minus becomes "
                            "plus. Start at minus three, move five steps right, and we arrive at two.") as tracker:
            self.play(FadeIn(e[:3]), run_time=tracker.duration * 0.3)
            self.play(Write(e[3:7]), run_time=tracker.duration * 0.2)
            self.play(FadeIn(ln), FadeIn(dot), run_time=tracker.duration * 0.12)
            self.play(Create(h), dot.animate.move_to(ln.n2p(2)), run_time=tracker.duration * 0.22)
            self.play(FadeIn(e[7:]), run_time=tracker.duration * 0.08)
        self.wipe()

        bad = tex("5 - - 3", size=90, colors={0: ACCENT}).move_to([-3.2, 0, 0])
        ok = tex("5 - (-3)", size=90, colors={0: GOOD}).move_to([3.2, 0, 0])
        cross = Cross(bad, stroke_color=ACCENT, stroke_width=6)
        with self.voiceover(file="s1_17", text="Notice the brackets. We never write two signs side by side. We put "
                            "brackets around the negative number.") as tracker:
            self.play(FadeIn(bad), run_time=tracker.duration * 0.25)
            self.play(Create(cross), run_time=tracker.duration * 0.2)
            self.play(FadeIn(ok), run_time=tracker.duration * 0.25)
        self.wipe()

    # ==================================================================== signs
    def signs(self):
        e = tex(r"3 \times 4", "=", "4 + 4 + 4", "=", "12", size=76, colors={4: TARGET_COLOR}).move_to([0, 1.2, 0])
        f = tex(r"3 \times (-4)", "=", "-4 - 4 - 4", "=", "-12", size=76, colors={4: ACCENT}).move_to([0, -1.0, 0])
        with self.voiceover(file="s1_18", text="Multiplication is repeated addition. Three times four is four plus four plus "
                            "four, which is twelve.") as tracker:
            self.play(FadeIn(e[0]), run_time=tracker.duration * 0.35)
            self.play(Write(e[1:3]), run_time=tracker.duration * 0.35)
            self.play(FadeIn(e[3:]), run_time=tracker.duration * 0.12)
        with self.voiceover(file="s1_19", text="So three times minus four is three debts of four, and that makes minus twelve. "
                            "Positive times negative gives negative.") as tracker:
            self.play(FadeIn(f[0]), run_time=tracker.duration * 0.2)
            self.play(Write(f[1:3]), run_time=tracker.duration * 0.25)
            self.play(FadeIn(f[3:]), run_time=tracker.duration * 0.12)
        self.wipe()

        # ---- short: minus times minus
        q = self.ask("Why does minus times minus", "give plus?")
        with self.voiceover(file="s1_20", text="Why does minus times minus give plus?") as tracker:
            self.play(FadeIn(q), run_time=tracker.duration * 0.5)
        self.play(FadeOut(q), run_time=0.4)
        rows = VGroup()
        for k, a in enumerate((3, 2, 1, 0, -1, -2)):
            v = -2 * a
            left = str(a) if a >= 0 else f"({a})"
            r = tex(left, r"\times", "(-2)", "=", f"+{v}" if v > 0 else str(v), size=62,
                    colors={0: NUM_COLOR, 4: ACCENT if v < 0 else GOOD if v > 0 else WHITE})
            r.move_to([0, 2.35 - 0.92 * k, 0])
            r.shift(RIGHT * (0 - r[3].get_x()))
            rows.add(r)
        with self.voiceover(file="s1_21", text="Follow this pattern. Three times minus two is minus six. Two times minus two "
                            "is minus four. One times minus two is minus two. And zero times minus two is "
                            "zero.") as tracker:
            self.wait(tracker.duration * 0.12)
            for k in range(4):
                self.play(FadeIn(rows[k], shift=DOWN * 0.15), run_time=tracker.duration * 0.12)
                self.wait(tracker.duration * 0.08)
        down = VGroup(*[Text("−1", font_size=34, color=NUM_COLOR).move_to([-4.3, 1.89 - 0.92 * k, 0]) for k in range(5)])
        plus = VGroup(*[Text("+2", font_size=34, color=GOOD).move_to([2.7, 1.89 - 0.92 * k, 0]) for k in range(5)])
        with self.voiceover(file="s1_22", text="Each time, the first number goes down by one, and the answer goes up "
                            "by two.") as tracker:
            self.play(LaggedStart(*[FadeIn(d) for d in down[:3]], lag_ratio=0.4), run_time=tracker.duration * 0.45)
            self.play(LaggedStart(*[FadeIn(d) for d in plus[:3]], lag_ratio=0.4), run_time=tracker.duration * 0.4)
        with self.voiceover(file="s1_23", text="Let's continue. Minus one times minus two must be plus two. And minus two "
                            "times minus two must be plus four. The pattern leaves no other choice.") as tracker:
            self.play(FadeIn(down[3]), FadeIn(plus[3]), FadeIn(rows[4][:4]), run_time=tracker.duration * 0.2)
            self.play(FadeIn(rows[4][4], scale=1.6), run_time=tracker.duration * 0.12)
            self.play(FadeIn(down[4]), FadeIn(plus[4]), FadeIn(rows[5][:4]), run_time=tracker.duration * 0.2)
            self.play(FadeIn(rows[5][4], scale=1.6), run_time=tracker.duration * 0.12)
        self.wipe(0.4)
        same = VGroup(Text("same signs", font_size=54, weight=BOLD), MathTex(r"\to", font_size=70),
                      Text("positive", font_size=54, weight=BOLD, color=GOOD)).arrange(RIGHT, buff=0.5)
        diff = VGroup(Text("different signs", font_size=54, weight=BOLD), MathTex(r"\to", font_size=70),
                      Text("negative", font_size=54, weight=BOLD, color=ACCENT)).arrange(RIGHT, buff=0.5)
        VGroup(same, diff).arrange(DOWN, buff=1.0)
        with self.voiceover(file="s1_24", text="So here is the rule. Same signs, the answer is positive. Different "
                            "signs, the answer is negative.") as tracker:
            self.wait(tracker.duration * 0.15)
            self.play(FadeIn(same), run_time=tracker.duration * 0.25)
            self.wait(tracker.duration * 0.1)
            self.play(FadeIn(diff), run_time=tracker.duration * 0.25)
        self.wipe()

        d1 = tex(r"(-12) \div (-4)", "=", "3", size=76, colors={2: GOOD}).move_to([0, 1.7, 0])
        chk = tex(r"\text{because}\quad 3 \times (-4) = -12", size=50, colors={0: MUTED}).move_to([0, 0.5, 0])
        d2 = tex(r"(-12) \div 4", "=", "-3", size=76, colors={2: ACCENT}).move_to([0, -1.5, 0])
        with self.voiceover(file="s1_25", text="Division follows the same rule, because it undoes multiplication. "
                            "Minus twelve divided by minus four is three, because three times minus four is minus "
                            "twelve. And minus twelve divided by four is minus three.") as tracker:
            self.wait(tracker.duration * 0.2)
            self.play(FadeIn(d1), run_time=tracker.duration * 0.2)
            self.play(FadeIn(chk), run_time=tracker.duration * 0.2)
            self.wait(tracker.duration * 0.1)
            self.play(FadeIn(d2), run_time=tracker.duration * 0.15)
        self.wipe()

        z = tex(r"12 \div 0", "=", r"\;?", size=90, colors={2: ACCENT}).move_to([0, 1.2, 0])
        z2 = tex(r"?", r"\times 0 = 12", size=70, colors={0: ACCENT}).move_to([0, -0.4, 0])
        no = Text("no number works", font_size=44, weight=BOLD, color=ACCENT).move_to([0, -1.9, 0])
        with self.voiceover(file="s1_26", text="One warning. We can never divide by zero. Twelve divided by zero would "
                            "need a number that, times zero, gives twelve. No number does that.") as tracker:
            self.play(FadeIn(z), run_time=tracker.duration * 0.3)
            self.wait(tracker.duration * 0.1)
            self.play(FadeIn(z2), run_time=tracker.duration * 0.3)
            self.play(FadeIn(no), run_time=tracker.duration * 0.15)
        self.wipe()

    # ==================================================================== order of operations
    def order(self):
        ops = VGroup(*[node(MathTex(s, font_size=90, color=c), c, 1.7, 1.7) for s, c in
                       (("+", TARGET_COLOR), ("-", ACCENT), (r"\times", NUM_COLOR), (r"\div", GOOD))])
        ops.arrange(RIGHT, buff=0.7)
        with self.voiceover(file="s1_27", text="We can now add, subtract, multiply, and divide.") as tracker:
            self.play(LaggedStart(*[FadeIn(o) for o in ops], lag_ratio=0.4), run_time=tracker.duration * 0.8)
        self.wipe()

        # ---- short: order of operations
        e = tex("2", "+", "3", r"\times", "4", "=", r"\;?", size=110, colors={6: ACCENT}).move_to([0, 1.2, 0])
        two = VGroup(Text("20", font_size=80, weight=BOLD), Text("or", font_size=44, color=MUTED),
                     Text("14", font_size=80, weight=BOLD)).arrange(RIGHT, buff=0.8).move_to([0, -1.2, 0])
        with self.voiceover(file="s1_28", text="What is two plus three times four? Twenty, or fourteen?") as tracker:
            self.play(FadeIn(e), run_time=tracker.duration * 0.4)
            self.play(FadeIn(two), run_time=tracker.duration * 0.3)
        with self.voiceover(file="s1_29", text="If everyone chooses their own order, everyone gets a different answer. "
                            "So we all agree on one order.") as tracker:
            self.wait(tracker.duration * 0.6)
            self.play(FadeOut(e), FadeOut(two), run_time=tracker.duration * 0.2)
        steps = VGroup(*[VGroup(Text(str(k + 1), font_size=50, weight=BOLD, color=c),
                                node(MathTex(s, font_size=64), c, 3.4, 1.15), Text(note, font_size=34, color=MUTED))
                         for k, (s, c, note) in enumerate(((r"(\quad)", TARGET_COLOR, "brackets"),
                                                           (r"\times \quad \div", NUM_COLOR, "left to right"),
                                                           (r"+ \quad -", GOOD, "left to right")))])
        for k, s in enumerate(steps):
            s[1].move_to([-0.6, 1.7 - 1.7 * k, 0])
            s[0].next_to(s[1], LEFT, buff=0.6)
            s[2].next_to(s[1], RIGHT, buff=0.6)
        with self.voiceover(file="s1_30", text="First, brackets. Then, multiplication and division, from left to right. "
                            "Then, addition and subtraction, from left to right.") as tracker:
            for s in steps:
                self.play(FadeIn(s, shift=DOWN * 0.2), run_time=tracker.duration * 0.15)
                self.wait(tracker.duration * 0.15)
        self.wipe(0.4)
        a = tex("2", "+", r"3 \times 4", size=100, colors={2: NUM_COLOR}).move_to([0, 2.0, 0])
        b = tex("2", "+", "12", size=100, colors={2: NUM_COLOR}).move_to([0, 0.3, 0])
        c = tex("14", size=110, colors={0: TARGET_COLOR}).move_to([0, -1.5, 0])
        with self.voiceover(file="s1_31", text="So we do three times four first, which is twelve. Then we add two, and we get "
                            "fourteen.") as tracker:
            self.play(FadeIn(a), run_time=tracker.duration * 0.25)
            self.play(TransformFromCopy(a, b), run_time=tracker.duration * 0.25)
            self.play(TransformFromCopy(b, c), run_time=tracker.duration * 0.3)
        self.wipe(0.4)
        a = tex("(2 + 3)", r"\times", "4", size=100, colors={0: TARGET_COLOR}).move_to([0, 2.0, 0])
        b = tex("5", r"\times", "4", size=100, colors={0: TARGET_COLOR}).move_to([0, 0.3, 0])
        c = tex("20", size=110, colors={0: TARGET_COLOR}).move_to([0, -1.5, 0])
        with self.voiceover(file="s1_32", text="And if we really want the addition first, we use brackets. Two plus "
                            "three, in brackets, times four, is twenty.") as tracker:
            self.play(FadeIn(a), run_time=tracker.duration * 0.4)
            self.play(TransformFromCopy(a, b), run_time=tracker.duration * 0.2)
            self.play(TransformFromCopy(b, c), run_time=tracker.duration * 0.2)
        self.wipe()

        def ladder(lines, size=72, top=2.1, gap=1.25):
            return VGroup(*[tex(*p, size=size, colors=col).move_to([0, top - gap * k, 0])
                            for k, (p, col) in enumerate(lines)])
        L = ladder([(("20 -", r"12 \div 4", r"\times 2"), {1: NUM_COLOR}), (("20 -", r"3 \times 2"), {1: NUM_COLOR}),
                    (("20 - 6",), {}), (("14",), {0: TARGET_COLOR})])
        with self.voiceover(file="s1_33", text="A longer one. Twenty minus twelve divided by four, times two. Division "
                            "and multiplication come first, from the left.") as tracker:
            self.play(FadeIn(L[0]), run_time=tracker.duration * 0.4)
        with self.voiceover(file="s1_34", text="Twelve divided by four is three. Three times two is six. Twenty minus "
                            "six is fourteen.") as tracker:
            for k in (1, 2, 3):
                self.play(FadeIn(L[k], shift=DOWN * 0.2), run_time=tracker.duration * 0.15)
                self.wait(tracker.duration * 0.15)
        self.wipe()

        bad = tex("20 - 12 \\div", r"(4 \times 2)", size=76, colors={1: ACCENT}).move_to([0, 1.2, 0])
        x = Text("common mistake", font_size=40, weight=BOLD, color=ACCENT).move_to([0, 2.6, 0])
        rank = node(MathTex(r"\times \quad \div", font_size=64), NUM_COLOR, 3.6, 1.2).move_to([0, -1.0, 0])
        rk = Text("same rank: left to right", font_size=40).next_to(rank, DOWN, buff=0.4)
        cr = Cross(bad, stroke_color=ACCENT, stroke_width=6)
        with self.voiceover(file="s1_35", text="Be careful here. A common mistake is to do four times two first. But "
                            "multiplication and division have the same rank, so we go from left to right.") as tracker:
            self.play(FadeIn(x), FadeIn(bad), run_time=tracker.duration * 0.3)
            self.play(Create(cr), run_time=tracker.duration * 0.12)
            self.play(FadeIn(rank), FadeIn(rk), run_time=tracker.duration * 0.25)
        self.wipe()

        L = ladder([(("2\\,[\\,7 - 3", "(5 - 4)", "\\,]"), {1: TARGET_COLOR}),
                    (("2\\,[\\,7 -", r"3 \times 1", "\\,]"), {1: NUM_COLOR}),
                    (("2", "[\\,7 - 3\\,]"), {1: TARGET_COLOR}), ((r"2 \times 4 =", "8"), {1: TARGET_COLOR})])
        with self.voiceover(file="s1_36", text="When brackets are inside brackets, start with the inner ones. And a "
                            "number written next to a bracket means multiply.") as tracker:
            self.play(FadeIn(L[0]), run_time=tracker.duration * 0.35)
        with self.voiceover(file="s1_37", text="Five minus four is one. Three times one is three. Seven minus three is "
                            "four. And two times four is eight.") as tracker:
            for k in (1, 2, 3):
                self.play(FadeIn(L[k], shift=DOWN * 0.2), run_time=tracker.duration * 0.14)
                self.wait(tracker.duration * 0.13)
        self.wipe()

        fr = tex(r"\frac{18 + 6}{10 - 2}", "=", r"\frac{24}{8}", "=", "3", size=96, colors={4: TARGET_COLOR})
        with self.voiceover(file="s1_38", text="A long fraction line also works like brackets. Do the top, do the "
                            "bottom, then divide. Twenty-four over eight is three.") as tracker:
            self.play(FadeIn(fr[0]), run_time=tracker.duration * 0.3)
            self.wait(tracker.duration * 0.1)
            self.play(FadeIn(fr[1:3]), run_time=tracker.duration * 0.25)
            self.play(FadeIn(fr[3:]), run_time=tracker.duration * 0.15)
        self.wipe()

    # ==================================================================== laws
    def laws(self):
        q = self.ask("Can we ever change the order?")
        with self.voiceover(file="s1_39", text="We know the order. But are we ever allowed to change it?") as tracker:
            self.play(FadeIn(q), run_time=tracker.duration * 0.4)
        self.wipe()

        g = dot_grid(3, 5, 0.8, r=0.22).move_to([0, -0.5, 0])
        l1 = tex(r"3 \times 5", size=80, colors={0: NUM_COLOR}).move_to([0, 2.2, 0])
        l2 = tex(r"3 \times 5", "=", r"5 \times 3", size=80, colors={0: NUM_COLOR, 2: TARGET_COLOR}).move_to([0, 2.5, 0])
        with self.voiceover(file="s1_40", text="Yes, for some operations. Look at three rows of five. Turn it, and we "
                            "have five rows of three. The dots are the same, so three times five equals five times "
                            "three.") as tracker:
            self.wait(tracker.duration * 0.1)
            self.play(FadeIn(g), FadeIn(l1), run_time=tracker.duration * 0.2)
            self.play(Rotate(g, PI / 2), run_time=tracker.duration * 0.25)
            self.play(ReplacementTransform(l1, l2), run_time=tracker.duration * 0.2)
        self.wipe()

        t = Text("Commutative law", font_size=52, weight=BOLD, color=TARGET_COLOR).move_to([0, 2.3, 0])
        r = VGroup(tex("a + b = b + a", size=72), tex(r"a \times b = b \times a", size=72)).arrange(DOWN, buff=0.7)
        r.move_to([0, 0, 0])
        with self.voiceover(file="s1_41", text="This is the commutative law. The order does not matter, for addition and "
                            "for multiplication.") as tracker:
            self.play(FadeIn(t), run_time=tracker.duration * 0.3)
            self.play(FadeIn(r[0]), run_time=tracker.duration * 0.2)
            self.play(FadeIn(r[1]), run_time=tracker.duration * 0.2)
        n = VGroup(tex("7 - 2 = ", "5", size=72, colors={1: GOOD}), tex("2 - 7 = ", "-5", size=72, colors={1: ACCENT}))
        n.arrange(DOWN, buff=0.7)
        with self.voiceover(file="s1_42", text="But not for subtraction or division. Seven minus two is five, and two "
                            "minus seven is minus five.") as tracker:
            self.play(FadeOut(r), run_time=tracker.duration * 0.1)
            self.wait(tracker.duration * 0.15)
            self.play(FadeIn(n[0]), run_time=tracker.duration * 0.2)
            self.play(FadeIn(n[1]), run_time=tracker.duration * 0.2)
        self.wipe()

        t = Text("Associative law", font_size=52, weight=BOLD, color=TARGET_COLOR).move_to([0, 2.5, 0])
        L = VGroup(tex(r"17 \times 4 \times 25", size=72), tex(r"17 \times", r"(4 \times 25)", size=72,
                   colors={1: TARGET_COLOR}), tex(r"17 \times", "100", "=", "1700", size=72, colors={1: TARGET_COLOR}))
        for k, m in enumerate(L):
            m.move_to([0, 1.1 - 1.35 * k, 0])
        with self.voiceover(file="s1_43", text="Next, the associative law. When we only add, or only multiply, we can "
                            "group as we like. Seventeen times four times twenty-five looks hard. But four times "
                            "twenty-five is one hundred. So the answer is one thousand seven hundred.") as tracker:
            self.play(FadeIn(t), run_time=tracker.duration * 0.15)
            self.wait(tracker.duration * 0.2)
            self.play(FadeIn(L[0]), run_time=tracker.duration * 0.12)
            self.wait(tracker.duration * 0.1)
            self.play(FadeIn(L[1]), run_time=tracker.duration * 0.12)
            self.play(FadeIn(L[2]), run_time=tracker.duration * 0.2)
        n = VGroup(tex("10 -", "(5 - 2)", "=", "7", size=72, colors={1: TARGET_COLOR, 3: GOOD}),
                   tex("(10 - 5)", "- 2", "=", "3", size=72, colors={0: TARGET_COLOR, 3: ACCENT})).arrange(DOWN, buff=0.7)
        with self.voiceover(file="s1_44", text="Again, this does not work for subtraction. Ten minus, five minus two, is "
                            "seven. But ten minus five, minus two, is three.") as tracker:
            self.play(FadeOut(L), run_time=tracker.duration * 0.1)
            self.wait(tracker.duration * 0.15)
            self.play(FadeIn(n[0]), run_time=tracker.duration * 0.25)
            self.play(FadeIn(n[1]), run_time=tracker.duration * 0.25)
        d = VGroup(tex("(36 \\div 6)", "\\div 3", "=", "2", size=72, colors={0: TARGET_COLOR, 3: GOOD}),
                   tex("36 \\div", "(6 \\div 3)", "=", "18", size=72, colors={1: TARGET_COLOR, 3: ACCENT})).arrange(DOWN, buff=0.7)
        with self.voiceover(file="s1_59", text="And it does not work for division. Thirty-six divided by six is six, and six "
                            "divided by three is two. But if we do six divided by three first, we get "
                            "thirty-six divided by two, which is eighteen.") as tracker:
            self.play(FadeOut(n), run_time=tracker.duration * 0.08)
            self.wait(tracker.duration * 0.1)
            self.play(FadeIn(d[0]), run_time=tracker.duration * 0.2)
            self.wait(tracker.duration * 0.15)
            self.play(FadeIn(d[1]), run_time=tracker.duration * 0.25)
        self.wipe()

        # ---- short: distributive law
        q = tex(r"6 \times 104", "=", r"\;?", size=110, colors={2: ACCENT})
        with self.voiceover(file="s1_45", text="How can you calculate six times one hundred four in your "
                            "head?") as tracker:
            self.play(FadeIn(q), run_time=tracker.duration * 0.4)
        self.play(q.animate.scale(0.65).move_to([0, 2.6, 0]), run_time=0.4)
        A = Rectangle(width=7.6, height=2.5, stroke_color=NUM_COLOR, stroke_width=4, fill_color=NUM_COLOR, fill_opacity=0.25)
        B = Rectangle(width=2.0, height=2.5, stroke_color=GOOD, stroke_width=4, fill_color=GOOD, fill_opacity=0.25)
        VGroup(A, B).arrange(RIGHT, buff=0).move_to([0.4, -0.5, 0])
        whole = Rectangle(width=9.6, height=2.5, stroke_color=WHITE, stroke_width=4).move_to([0.4, -0.5, 0])
        six = tex("6", size=64).next_to(whole, LEFT, buff=0.3)
        w = tex("104", size=60).next_to(whole, UP, buff=0.2)
        w1, w2 = tex("100", size=60, colors={0: NUM_COLOR}).next_to(A, UP, buff=0.2), \
            tex("4", size=60, colors={0: GOOD}).next_to(B, UP, buff=0.2)
        with self.voiceover(file="s1_46", text="Draw a rectangle. Six high, and one hundred four wide. Cut it in two "
                            "pieces: one hundred, and four.") as tracker:
            self.play(Create(whole), run_time=tracker.duration * 0.2)
            self.play(FadeIn(six), FadeIn(w), run_time=tracker.duration * 0.25)
            self.wait(tracker.duration * 0.1)
            self.play(FadeOut(whole), FadeIn(A), FadeIn(B), FadeOut(w), run_time=tracker.duration * 0.15)
            self.play(FadeIn(w1), FadeIn(w2), run_time=tracker.duration * 0.15)
        a1, a2 = tex("600", size=72).move_to(A), tex("24", size=72).move_to(B)
        s = tex("600", "+", "24", "=", "624", size=80, colors={0: NUM_COLOR, 2: GOOD, 4: TARGET_COLOR}).move_to([0, -2.75, 0])
        with self.voiceover(file="s1_47", text="Six times one hundred is six hundred. Six times four is twenty-four. Together, "
                            "that makes six hundred twenty-four.") as tracker:
            self.play(FadeIn(a1), run_time=tracker.duration * 0.25)
            self.wait(tracker.duration * 0.1)
            self.play(FadeIn(a2), run_time=tracker.duration * 0.2)
            self.play(FadeIn(s), run_time=tracker.duration * 0.25)
        self.wipe(0.4)
        t = Text("Distributive law", font_size=56, weight=BOLD, color=TARGET_COLOR).move_to([0, 1.5, 0])
        r = tex("a", "(", "b", "+", "c", ")", "=", "a", "b", "+", "a", "c", size=104,
                colors={2: NUM_COLOR, 8: NUM_COLOR, 4: GOOD, 11: GOOD}).move_to([0, -0.6, 0])
        with self.voiceover(file="s1_48", text="This is the distributive law. Multiplying a sum is the same as "
                            "multiplying each part, and then adding.") as tracker:
            self.play(FadeIn(t), run_time=tracker.duration * 0.25)
            self.play(Write(r), run_time=tracker.duration * 0.5)
        self.wipe()

        L = VGroup(tex(r"6 \times 98", "=", r"6 \times (100 - 2)", size=76, colors={0: NUM_COLOR}),
                   tex("=", "600", "-", "12", size=76, colors={1: NUM_COLOR, 3: ACCENT}),
                   tex("=", "588", size=76, colors={1: TARGET_COLOR})).arrange(DOWN, buff=0.7)
        for m in L[1:]:
            m.shift(RIGHT * (L[0][1].get_x() - m[0].get_x()))
        L.move_to(ORIGIN)
        with self.voiceover(file="s1_60", text="It works for subtraction too. Six times ninety-eight is six times one hundred, "
                            "minus six times two. Six hundred minus twelve equals five hundred eighty- "
                            "eight.") as tracker:
            self.wait(tracker.duration * 0.12)
            self.play(FadeIn(L[0]), run_time=tracker.duration * 0.25)
            self.wait(tracker.duration * 0.15)
            self.play(FadeIn(L[1]), run_time=tracker.duration * 0.18)
            self.play(FadeIn(L[2]), run_time=tracker.duration * 0.15)
        self.wipe()

        ok = tex(r"\frac{60 + 12}{6}", "=", r"\frac{60}{6} + \frac{12}{6}", "=", "10 + 2 = 12", size=66,
                 colors={0: GOOD}).move_to([0, 1.5, 0])
        no = tex(r"\frac{60}{4 + 6} = 6", r"\neq", r"\frac{60}{4} + \frac{60}{6} = 25", size=66,
                 colors={1: ACCENT}).move_to([0, -1.5, 0])
        with self.voiceover(file="s1_49", text="Division can be shared too, but only when the sum is on top. Sixty plus "
                            "twelve, over six, is ten plus two. When the sum is at the bottom, it does not "
                            "work.") as tracker:
            self.wait(tracker.duration * 0.15)
            self.play(FadeIn(ok[0]), run_time=tracker.duration * 0.2)
            self.play(FadeIn(ok[1:]), run_time=tracker.duration * 0.25)
            self.play(FadeIn(no), run_time=tracker.duration * 0.2)
        self.wipe()

    # ==================================================================== rounding and estimating
    def rounding(self):
        q = self.ask("How do we know", "that a result is right?")
        with self.voiceover(file="s1_50", text="Now we can calculate with integers. But how do we know that a result is "
                            "right?") as tracker:
            self.wait(tracker.duration * 0.35)
            self.play(FadeIn(q), run_time=tracker.duration * 0.3)
        w = VGroup(node("round", NUM_COLOR, 3.2, 1.3, 46), MathTex(r"\to", font_size=80),
                   node("estimate", TARGET_COLOR, 3.6, 1.3, 46)).arrange(RIGHT, buff=0.5)
        self.wipe()
        with self.voiceover(file="s1_51", text="We estimate. And to estimate, we round the numbers first.") as tracker:
            self.play(FadeIn(w[2]), run_time=tracker.duration * 0.3)
            self.play(FadeIn(w[0]), FadeIn(w[1]), run_time=tracker.duration * 0.3)
        self.wipe()

        ln = number_line(60, 70, 12, -0.9)
        ends = VGroup(*[Dot(ln.n2p(v), radius=0.18, color=TARGET_COLOR) for v in (60, 70)])
        mid = DashedLine(ln.n2p(65) + DOWN * 0.25, ln.n2p(65) + UP * 1.7, color=MUTED)
        t = Text("to the nearest 10", font_size=40, color=MUTED).move_to([0, 2.7, 0])

        def pick(v, to, color):
            return Dot(ln.n2p(v), radius=0.18, color=color), hop(ln, v, to, color)
        d, h = pick(67, 70, GOOD)
        lab = tex("67", r"\to", "70", size=64, colors={0: GOOD, 2: TARGET_COLOR}).move_to([4.2, 1.5, 0])
        with self.voiceover(file="s1_52", text="Let's round sixty-seven to the nearest ten. It is between sixty and "
                            "seventy, and closer to seventy. So, seventy.") as tracker:
            self.play(FadeIn(ln), FadeIn(t), FadeIn(d), run_time=tracker.duration * 0.3)
            self.play(FadeIn(ends), FadeIn(mid), run_time=tracker.duration * 0.2)
            self.play(Create(h), FadeIn(lab), run_time=tracker.duration * 0.25)
        d2, h2 = pick(63, 60, NUM_COLOR)
        lab2 = tex("63", r"\to", "60", size=64, colors={0: NUM_COLOR, 2: TARGET_COLOR}).move_to([-4.2, 1.5, 0])
        d3 = Dot(ln.n2p(65), radius=0.18, color=PURPLE)
        lab3 = tex("65", r"\to", "70", size=64, colors={0: PURPLE, 2: TARGET_COLOR}).move_to([0, -2.6, 0])
        with self.voiceover(file="s1_53", text="Sixty-three is closer to sixty. And sixty-five is exactly in the "
                            "middle. There, the usual rule is to round up.") as tracker:
            self.play(FadeIn(d2), Create(h2), FadeIn(lab2), run_time=tracker.duration * 0.3)
            self.wait(tracker.duration * 0.1)
            self.play(FadeIn(d3), run_time=tracker.duration * 0.2)
            self.play(FadeIn(lab3), run_time=tracker.duration * 0.2)
        self.wipe()

        num = tex("2748", size=110).move_to([0, 2.0, 0])
        rows = VGroup(*[VGroup(Text(f"nearest {a}", font_size=42, color=MUTED), Text(b, font_size=52, weight=BOLD, color=c))
                        for a, b, c in (("10", "2750", NUM_COLOR), ("100", "2700", GOOD), ("1000", "3000", TARGET_COLOR))])
        for k, r in enumerate(rows):
            r[0].move_to([0, 0.4 - 1.05 * k, 0]).align_to([-4.2, 0, 0], LEFT)
            r[1].move_to([0, 0.4 - 1.05 * k, 0]).align_to([4.2, 0, 0], RIGHT)
        with self.voiceover(file="s1_54", text="It works the same way for hundreds and thousands. Two thousand seven "
                            "hundred forty-eight becomes two thousand seven hundred fifty, two thousand seven hundred, "
                            "or three thousand.") as tracker:
            self.play(FadeIn(num), run_time=tracker.duration * 0.3)
            for r in rows:
                self.play(FadeIn(r, shift=UP * 0.15), run_time=tracker.duration * 0.12)
                self.wait(tracker.duration * 0.06)
        self.wipe()

        scr = RoundedRectangle(width=6.6, height=1.7, corner_radius=0.2, stroke_color=MUTED, stroke_width=4,
                               fill_color=CARD, fill_opacity=1).move_to([0, 1.6, 0])
        calc = VGroup(scr, tex(r"39 \times 52 =", "208", size=72, colors={1: ACCENT}).move_to(scr))
        with self.voiceover(file="s1_55", text="Now let's use it. A calculator shows that thirty-nine times fifty-two is "
                            "two hundred eight. Is that right?") as tracker:
            self.play(FadeIn(calc), run_time=tracker.duration * 0.4)
        est = tex("40", r"\times", "50", "=", "2000", size=76, colors={0: TARGET_COLOR, 2: TARGET_COLOR}).move_to([0, -0.6, 0])
        real = tex(r"39 \times 52 =", "2028", size=76, colors={1: GOOD}).move_to([0, -2.2, 0])
        cr = Cross(calc[1][1], stroke_color=ACCENT, stroke_width=6).set_z_index(3)
        with self.voiceover(file="s1_56", text="Round both numbers. Forty times fifty is two thousand. So two hundred "
                            "eight must be wrong. We pressed a wrong key. The correct answer is two thousand "
                            "twenty-eight, close to our estimate.") as tracker:
            self.play(FadeIn(est), run_time=tracker.duration * 0.3)
            self.play(Create(cr), run_time=tracker.duration * 0.15)
            self.wait(tracker.duration * 0.1)
            self.play(FadeIn(real), run_time=tracker.duration * 0.2)
        self.wipe()

    # ==================================================================== back to the map
    def revision(self):
        """Everything from this video on one page (also the PNG for the students)."""
        r = RevisionMap(1)

        def show(tracker, times):
            """Cards appear in order; times = (wait before, card number), as fractions of the line."""
            for before, k in times:
                self.wait(tracker.duration * before)
                self.play(Create(r.links[k]), FadeIn(r.cards[k]), run_time=tracker.duration * 0.12)
        with self.voiceover(file="s1_61", text="Now, let's revise everything on one page. We write numbers with place "
                            "value. And on the number line, further right is bigger.") as tracker:
            self.play(FadeOut(self.header), FadeIn(r.root, scale=0.8), run_time=tracker.duration * 0.2)
            show(tracker, ((0.12, 0), (0.12, 1)))
        self.header = None
        with self.voiceover(file="s1_62", text="Adding a negative number is the same as subtracting, and subtracting a "
                            "negative number is the same as adding. When we multiply or divide, same signs give plus, "
                            "and different signs give minus.") as tracker:
            show(tracker, ((0.02, 2), (0.4, 3)))
        with self.voiceover(file="s1_63", text="This is the order of operations. And these three laws help us "
                            "calculate faster: commutative, associative, and distributive.") as tracker:
            show(tracker, ((0.02, 4), (0.14, 5)))
        with self.voiceover(file="s1_64", text="Before you trust a result, round the numbers and estimate. And remember "
                            "the common mistakes: never divide by zero, and with multiplication and division, go from "
                            "left to right.") as tracker:
            show(tracker, ((0.08, 6), (0.18, 7)))
        with self.voiceover(file="s1_65", text="You can download this map as an image. The link is in the "
                            "description.") as tracker:
            self.play(r.root[0].animate.set_stroke(TARGET_COLOR, 6), run_time=tracker.duration * 0.3)
        self.wait(2)
        self.wipe()

    def recap(self):
        m = ArithmeticMap()
        with self.voiceover(file="s1_57", text="Back to our map. For integers, remember the order: brackets first, then "
                            "multiply and divide, then add and subtract.") as tracker:
            self.play(FadeIn(m.shown), run_time=tracker.duration * 0.2)
            self.play(*m.light(0), run_time=tracker.duration * 0.15)
            self.play(Write(m.rules[0]), run_time=tracker.duration * 0.4)
        self.play(FadeOut(m.shown), FadeOut(m.rules[0]), run_time=0.5)

        q = self.ask("What is a number made of?")
        a = Text("factors and primes", font_size=46, color=NUM_COLOR, weight=BOLD).move_to([0, -1.2, 0])
        with self.voiceover(file="s1_58", text="We saw how to multiply numbers to make a bigger one. But can we go "
                            "backwards? What is a number made of? To answer that, we need factors and "
                            "primes, which we will see in the next video.") as tracker:
            self.wait(tracker.duration * 0.35)
            self.play(FadeIn(q), run_time=tracker.duration * 0.2)
            self.wait(tracker.duration * 0.15)
            self.play(FadeIn(a, shift=UP * 0.2), run_time=tracker.duration * 0.15)
        # stays on screen for YouTube's end screen
        self.play(FadeIn(Text("next video: Arithmetic 1.2", font_size=34, color=MUTED).move_to([0, -2.1, 0])),
                  run_time=0.5)
        self.wait(6)
        self.wipe(0.6)
