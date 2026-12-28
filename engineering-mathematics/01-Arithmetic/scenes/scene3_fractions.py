"""
Episode 1 - Arithmetic | Scene 3: Fractions, ratios and percentages

Render from the project root (Manim-Videos/):
    make scene SERIES=engmath EP=01 S=3          # quick preview, 480p
    make scene SERIES=engmath EP=01 S=3 Q=h      # final quality, 1080p60
"""
from manim import *
from manim_voiceover import VoiceoverScene

from style import *
from voice import RecordedVoice
from arith import *


def bar(n, k, width=9.0, height=1.1, color=GOOD, y=0.0, x=0.0):
    """One whole cut into n equal parts, with the first k coloured."""
    w = width / n
    return VGroup(*[Rectangle(width=w, height=height, stroke_color=WHITE, stroke_width=3, fill_color=color,
                              fill_opacity=0.75 if i < k else 0.0).move_to([x - width / 2 + w * (i + 0.5), y, 0])
                    for i in range(n)])


def frac(a, b, size=84, color=WHITE):
    return MathTex(r"\frac{%s}{%s}" % (a, b), font_size=size, color=color)


class Fractions(Lesson, VoiceoverScene):
    def construct(self):
        self.camera.background_color = BG
        self.set_speech_service(RecordedVoice())
        self.header = section_header("3 · Fractions")
        self.intro()
        self.meaning()
        self.equivalent()
        self.multiply()
        self.divide()
        self.add_subtract()
        self.ratios()
        self.percentages()
        self.trap()
        self.revision()
        self.recap()

    # ==================================================================== welcome, and the last video
    def intro(self):
        series = Text("Arithmetic 1.3", font_size=44, color=MUTED).move_to([0, 1.3, 0])
        title = VGroup(Text("Fractions", font_size=84, weight=BOLD, color=GOOD),
                       Text("ratios and percentages", font_size=48, color=MUTED)).arrange(DOWN, buff=0.4)
        title.move_to([0, -0.4, 0])
        with self.voiceover(file="s3_01", text="Welcome to the Arithmetic series. Today, we are going to explain fractions, "
                            "ratios, and percentages.") as tracker:
            self.play(FadeIn(series), run_time=tracker.duration * 0.18)
            self.wait(tracker.duration * 0.27)
            self.play(FadeIn(title[0], scale=0.9), run_time=tracker.duration * 0.2)
            self.play(FadeIn(title[1]), run_time=tracker.duration * 0.15)
        self.play(FadeOut(title), FadeOut(series), FadeIn(self.header), run_time=0.5)

        last = node("last video: Factors and primes", NUM_COLOR, 8.4, 1.0, 38).move_to([0, 2.0, 0])
        rows = VGroup(*[VGroup(node(n, c, 2.2, 0.95, 42), Text("→", font_size=48, color=MUTED), Text(t, font_size=44))
                        .arrange(RIGHT, buff=0.5) for n, c, t in
                        (("HCF", TARGET_COLOR, "to simplify fractions"), ("LCM", ORANGE, "to add fractions"))])
        rows.arrange(DOWN, buff=0.6, aligned_edge=LEFT).move_to([0, -0.7, 0])
        with self.voiceover(file="s3_54", text="In the last video, we opened numbers into their primes, and found the highest "
                            "common factor and the lowest common multiple. In this video, we use both of them to "
                            "calculate with fractions.") as tracker:
            self.play(FadeIn(last), run_time=tracker.duration * 0.1)
            self.wait(tracker.duration * 0.18)
            self.play(FadeIn(rows[0][0]), run_time=tracker.duration * 0.1)
            self.wait(tracker.duration * 0.06)
            self.play(FadeIn(rows[1][0]), run_time=tracker.duration * 0.1)
            self.wait(tracker.duration * 0.12)
            self.play(FadeIn(rows[0][1:]), FadeIn(rows[1][1:]), run_time=tracker.duration * 0.12)
        self.wipe()

    # ==================================================================== what a fraction is
    def meaning(self):
        cols = [NUM_COLOR, TARGET_COLOR, GOOD, PURPLE]
        ys = [1.7, 0.4, -0.9]
        whole = VGroup(*[Rectangle(width=6.4, height=0.9, stroke_color=WHITE, stroke_width=3, fill_color=ORANGE,
                                   fill_opacity=0.35).move_to([0, y, 0]) for y in ys])
        people = VGroup(*[Circle(radius=0.32, stroke_width=0, fill_color=c, fill_opacity=1).move_to([-2.4 + 1.6 * i, -2.6, 0])
                          for i, c in enumerate(cols)])
        with self.voiceover(file="s3_02", text="Three divided by four. Imagine three bars of chocolate, shared by four "
                            "people.") as tracker:
            self.wait(tracker.duration * 0.25)
            self.play(LaggedStart(*[FadeIn(w) for w in whole], lag_ratio=0.3), run_time=tracker.duration * 0.3)
            self.play(LaggedStart(*[FadeIn(p, scale=0.5) for p in people], lag_ratio=0.3), run_time=tracker.duration * 0.25)
        parts = VGroup(*[VGroup(*[Rectangle(width=1.6, height=0.9, stroke_color=WHITE, stroke_width=3, fill_color=c,
                                            fill_opacity=0.75).move_to([-2.4 + 1.6 * i, y, 0]) for i, c in enumerate(cols)])
                         for y in ys])
        ans = tex(r"3 \div 4 =", r"\frac{3}{4}", size=70, colors={1: TARGET_COLOR}).move_to([5.0, 0.4, 0])
        with self.voiceover(file="s3_03", text="Cut each bar into four equal parts. Each person takes one part from each "
                            "bar. So each person gets three quarters of a bar.") as tracker:
            self.play(FadeOut(whole), FadeIn(parts), run_time=tracker.duration * 0.25)
            self.wait(tracker.duration * 0.15)
            self.play(*[p[1].animate(rate_func=there_and_back).scale(1.12) for p in parts], run_time=tracker.duration * 0.25)
            self.play(FadeIn(ans), run_time=tracker.duration * 0.2)
        self.wipe()

        f = frac(3, 4, 190)
        f[0][0].set_color(TARGET_COLOR)
        f[0][2].set_color(NUM_COLOR)
        with self.voiceover(file="s3_04", text="Three divided by four is the fraction three over four. A fraction is "
                            "simply a division.") as tracker:
            self.play(FadeIn(f), run_time=tracker.duration * 0.4)
        num = VGroup(Text("numerator", font_size=46, weight=BOLD, color=TARGET_COLOR),
                     Text("how many parts we take", font_size=32, color=MUTED)).arrange(DOWN, buff=0.15)
        den = VGroup(Text("denominator", font_size=46, weight=BOLD, color=NUM_COLOR),
                     Text("equal parts in one whole", font_size=32, color=MUTED)).arrange(DOWN, buff=0.15)
        num.move_to([3.4, 0.95, 0])
        den.move_to([3.4, -0.95, 0])
        with self.voiceover(file="s3_05", text="The number at the bottom is the denominator. It says how many equal parts "
                            "make one whole. The number at the top is the numerator. It says how many parts we "
                            "take.") as tracker:
            self.play(f.animate.shift(LEFT * 2.8), run_time=tracker.duration * 0.1)
            self.play(FadeIn(den), run_time=tracker.duration * 0.15)
            self.wait(tracker.duration * 0.28)
            self.play(FadeIn(num), run_time=tracker.duration * 0.15)
        self.wipe()

        r = VGroup(Text("Rational numbers", font_size=56, weight=BOLD, color=TARGET_COLOR),
                   tex(r"\frac{a}{b}", r"\qquad a,\,b \text{ integers},\quad b \neq 0", size=64, colors={0: GOOD}),
                   tex(r"\frac{3}{4} \qquad -\frac{5}{2} \qquad 7 = \frac{7}{1}", size=64)).arrange(DOWN, buff=0.65)
        with self.voiceover(file="s3_06", text="Every number that we can write as a fraction of two integers is called a "
                            "rational number. Integers too, because seven is seven over one.") as tracker:
            self.play(FadeIn(r[1]), run_time=tracker.duration * 0.3)
            self.play(FadeIn(r[0]), run_time=tracker.duration * 0.2)
            self.wait(tracker.duration * 0.05)
            self.play(FadeIn(r[2]), run_time=tracker.duration * 0.2)
        self.wipe()

        b1 = bar(4, 3, 3.4, 0.9, NUM_COLOR, 0.2, -3.7)
        b2 = VGroup(bar(4, 4, 3.4, 0.9, ORANGE, 0.2, 3.7), bar(4, 3, 3.4, 0.9, ORANGE, -1.0, 3.7))
        l1 = VGroup(frac(3, 4, 76), Text("proper", font_size=42, weight=BOLD, color=NUM_COLOR)).arrange(RIGHT, buff=0.5).move_to([-3.7, 2.1, 0])
        l2 = VGroup(frac(7, 4, 76), Text("improper", font_size=42, weight=BOLD, color=ORANGE)).arrange(RIGHT, buff=0.5).move_to([3.7, 2.1, 0])
        s1, s2 = Text("less than 1", font_size=36, color=MUTED).move_to([-3.7, -2.2, 0]), \
            Text("more than 1", font_size=36, color=MUTED).move_to([3.7, -2.2, 0])
        with self.voiceover(file="s3_07", text="If the top is smaller than the bottom, the fraction is proper: it is less "
                            "than one. If the top is bigger, the fraction is improper: it is more than one.") as tracker:
            self.play(FadeIn(l1), FadeIn(b1), run_time=tracker.duration * 0.25)
            self.play(FadeIn(s1), run_time=tracker.duration * 0.12)
            self.wait(tracker.duration * 0.12)
            self.play(FadeIn(l2), FadeIn(b2), run_time=tracker.duration * 0.25)
            self.play(FadeIn(s2), run_time=tracker.duration * 0.12)
        self.wipe()

        m = tex(r"\frac{7}{4}", "=", r"\frac{4}{4}", "+", r"\frac{3}{4}", "=", r"1\,\frac{3}{4}", size=88,
                colors={0: ORANGE, 6: TARGET_COLOR}).move_to([0, 1.3, 0])
        bb = VGroup(bar(4, 4, 4.2, 0.9, ORANGE, -0.9, -2.5), bar(4, 3, 4.2, 0.9, ORANGE, -0.9, 2.5))
        with self.voiceover(file="s3_08", text="Seven quarters is four quarters, plus three quarters. That is one whole, and "
                            "three quarters. We call this a mixed number.") as tracker:
            self.play(FadeIn(m[0]), FadeIn(bb), run_time=tracker.duration * 0.2)
            self.play(FadeIn(m[1:5]), run_time=tracker.duration * 0.25)
            self.play(FadeIn(m[5:]), run_time=tracker.duration * 0.25)
        back = tex(r"1\,\frac{3}{4}", "=", r"\frac{1 \times 4 + 3}{4}", "=", r"\frac{7}{4}", size=88,
                   colors={0: TARGET_COLOR, 4: ORANGE})
        self.wipe(0.4)
        with self.voiceover(file="s3_09", text="To go back, multiply the whole number by the denominator, and add the "
                            "numerator. One times four, plus three, is seven, so we get seven quarters.") as tracker:
            self.play(FadeIn(back[0]), run_time=tracker.duration * 0.2)
            self.wait(tracker.duration * 0.15)
            self.play(FadeIn(back[1:3]), run_time=tracker.duration * 0.3)
            self.play(FadeIn(back[3:]), run_time=tracker.duration * 0.2)
        self.wipe()

        n = tex(r"-\frac{3}{4}", "=", r"\frac{-3}{4}", "=", r"\frac{3}{-4}", size=100)
        for i in (0, 2, 4):
            n[i].set_color(ACCENT)
        with self.voiceover(file="s3_10", text="In a negative fraction, the minus sign can be in front, at the top, or at "
                            "the bottom. The value is the same.") as tracker:
            self.wait(tracker.duration * 0.15)
            self.play(FadeIn(n[0]), run_time=tracker.duration * 0.15)
            self.play(FadeIn(n[1:3]), run_time=tracker.duration * 0.2)
            self.play(FadeIn(n[3:]), run_time=tracker.duration * 0.2)
        self.wipe()

    # ==================================================================== equivalent fractions
    def equivalent(self):
        q = self.ask("Can two different fractions", "be the same number?")
        with self.voiceover(file="s3_11", text="But can two different fractions be the same number?") as tracker:
            self.play(FadeIn(q), run_time=tracker.duration * 0.4)
        self.wipe()
        data = [(3, 2), (6, 4), (12, 8)]
        bars = [bar(n, k, 10.5, 1.5, GOOD, -0.9) for n, k in data]
        labs = [frac(k, n, 100) for n, k in data]
        row = VGroup(labs[0], MathTex("=", font_size=80), labs[1], MathTex("=", font_size=80), labs[2])
        row.arrange(RIGHT, buff=0.6).move_to([0, 1.5, 0])
        with self.voiceover(file="s3_12", text="Look at this bar. Two thirds are coloured. Now cut each third in two, and we "
                            "have four sixths. Cut each part again, and we have eight twelfths. The "
                            "coloured part never changed.") as tracker:
            self.play(FadeIn(bars[0]), FadeIn(labs[0]), run_time=tracker.duration * 0.2)
            self.wait(tracker.duration * 0.08)
            self.play(FadeIn(bars[1]), FadeOut(bars[0]), FadeIn(row[1:3]), run_time=tracker.duration * 0.2)
            self.wait(tracker.duration * 0.05)
            self.play(FadeIn(bars[2]), FadeOut(bars[1]), FadeIn(row[3:]), run_time=tracker.duration * 0.2)
        self.wipe(0.4)
        e = tex(r"\frac{2}{3}", "=", r"\frac{2 \times 2}{3 \times 2}", "=", r"\frac{4}{6}", size=100,
                colors={2: GOOD}).move_to([0, 0.6, 0])
        t = Text("equivalent fractions", font_size=52, weight=BOLD, color=TARGET_COLOR).move_to([0, -1.7, 0])
        with self.voiceover(file="s3_13", text="When we multiply the top and the bottom by the same number, we multiply by "
                            "one. So the value stays the same. These are equivalent fractions.") as tracker:
            self.play(FadeIn(e[:3]), run_time=tracker.duration * 0.35)
            self.play(FadeIn(e[3:]), run_time=tracker.duration * 0.15)
            self.wait(tracker.duration * 0.15)
            self.play(FadeIn(t), run_time=tracker.duration * 0.2)
        self.wipe()

        g = tex(r"\frac{84}{120}", size=130)
        with self.voiceover(file="s3_14", text="We can also go the other way: divide the top and the bottom by the same "
                            "number, to make the fraction simpler. Take eighty-four over one hundred twenty.") as tracker:
            self.wait(tracker.duration * 0.55)
            self.play(FadeIn(g), run_time=tracker.duration * 0.25)
        p = VGroup(tex("84 =", r"2 \cdot 2 \cdot 3", r"\cdot\, 7", size=62, colors={1: TARGET_COLOR}),
                   tex("120 =", r"2 \cdot 2 \cdot 3", r"\cdot\, 2 \cdot 5", size=62, colors={1: TARGET_COLOR}),
                   tex(r"\text{HCF} =", "12", size=62, colors={1: TARGET_COLOR})).arrange(DOWN, buff=0.55, aligned_edge=LEFT)
        p.move_to([2.2, 0, 0])
        with self.voiceover(file="s3_15", text="What is the biggest number that divides both? In the last video, we learned to "
                            "find it: the highest common factor. Here, it is twelve.") as tracker:
            self.play(g.animate.scale(0.8).move_to([-4.0, 0, 0]), run_time=tracker.duration * 0.15)
            self.wait(tracker.duration * 0.2)
            self.play(FadeIn(p[0]), FadeIn(p[1]), FadeIn(self.see("HCF", "1.2"), shift=LEFT * 0.3),
                      run_time=tracker.duration * 0.3)
            self.play(FadeIn(p[2]), run_time=tracker.duration * 0.15)
        self.wipe(0.4)
        s = tex(r"\frac{84}{120}", "=", r"\frac{84 \div 12}{120 \div 12}", "=", r"\frac{7}{10}", size=96,
                colors={4: TARGET_COLOR}).move_to([0, 0.6, 0])
        t = Text("lowest terms", font_size=52, weight=BOLD, color=TARGET_COLOR).move_to([0, -1.7, 0])
        with self.voiceover(file="s3_16", text="Eighty-four divided by twelve is seven. One hundred twenty divided by twelve "
                            "is ten. So the fraction is seven tenths. It cannot be simpler. We call this "
                            "lowest terms.") as tracker:
            self.play(FadeIn(s[:3]), run_time=tracker.duration * 0.35)
            self.play(FadeIn(s[3:]), run_time=tracker.duration * 0.2)
            self.wait(tracker.duration * 0.15)
            self.play(FadeIn(t), run_time=tracker.duration * 0.15)
        self.wipe()

    # ==================================================================== multiplication
    def multiply(self):
        o = VGroup(Text("of", font_size=80, weight=BOLD, color=TARGET_COLOR), MathTex(r"\to", font_size=90),
                   MathTex(r"\times", font_size=120, color=TARGET_COLOR)).arrange(RIGHT, buff=0.7).move_to([0, 1.3, 0])
        h = tex(r"\frac{1}{2}\text{ of }\frac{1}{2}", "=", r"\frac{1}{2} \times \frac{1}{2}", "=", r"\frac{1}{4}", size=72,
                colors={4: GOOD}).move_to([0, -1.2, 0])
        with self.voiceover(file="s3_17", text="Now, multiplication. In mathematics, the word of means multiply. Half of a "
                            "half is a quarter.") as tracker:
            self.wait(tracker.duration * 0.2)
            self.play(FadeIn(o), run_time=tracker.duration * 0.25)
            self.wait(tracker.duration * 0.05)
            self.play(FadeIn(h), run_time=tracker.duration * 0.25)
        self.wipe()

        W, H, cx, cy = 5.6, 4.2, -2.9, -0.5
        cw, rh = W / 5, H / 3
        square = Rectangle(width=W, height=H, stroke_color=WHITE, stroke_width=4).move_to([cx, cy, 0])
        vl = VGroup(*[Line([cx - W / 2 + cw * i, cy - H / 2, 0], [cx - W / 2 + cw * i, cy + H / 2, 0], stroke_width=3)
                      for i in range(1, 5)])
        hl = VGroup(*[Line([cx - W / 2, cy - H / 2 + rh * i, 0], [cx + W / 2, cy - H / 2 + rh * i, 0], stroke_width=3)
                      for i in range(1, 3)])
        blue = Rectangle(width=4 * cw, height=H, stroke_width=0, fill_color=NUM_COLOR, fill_opacity=0.4)\
            .move_to([cx - cw / 2, cy, 0])
        both = Rectangle(width=4 * cw, height=2 * rh, stroke_color=TARGET_COLOR, stroke_width=7, fill_color=TARGET_COLOR,
                         fill_opacity=0.5).move_to([cx - cw / 2, cy + rh / 2, 0])
        lab = tex(r"\frac{2}{3}", r"\text{ of }", r"\frac{4}{5}", size=76, colors={0: TARGET_COLOR, 2: NUM_COLOR}).move_to([3.6, 1.95, 0])
        with self.voiceover(file="s3_18", text="What is two thirds of four fifths? Draw one whole. Cut it into five columns, "
                            "and colour four.") as tracker:
            self.play(FadeIn(lab), run_time=tracker.duration * 0.25)
            self.play(Create(square), run_time=tracker.duration * 0.2)
            self.play(Create(vl), run_time=tracker.duration * 0.2)
            self.play(FadeIn(blue), run_time=tracker.duration * 0.2)
        cnt = VGroup(Text("15 small pieces", font_size=38), Text("8 in both", font_size=38, color=TARGET_COLOR))\
            .arrange(DOWN, buff=0.35).move_to([3.6, -0.05, 0])
        with self.voiceover(file="s3_19", text="Now cut it into three rows, and keep two of them. We have fifteen small "
                            "pieces, and eight are in both.") as tracker:
            self.play(Create(hl), run_time=tracker.duration * 0.2)
            self.play(FadeIn(both), run_time=tracker.duration * 0.2)
            self.play(FadeIn(cnt[0]), run_time=tracker.duration * 0.2)
            self.play(FadeIn(cnt[1]), run_time=tracker.duration * 0.2)
        r = tex(r"\frac{2 \times 4}{3 \times 5}", "=", r"\frac{8}{15}", size=80, colors={2: TARGET_COLOR}).move_to([3.6, -2.1, 0])
        with self.voiceover(file="s3_20", text="So the answer is eight fifteenths. The rule is simple: multiply the tops, and "
                            "multiply the bottoms.") as tracker:
            self.play(FadeIn(r[2]), run_time=tracker.duration * 0.25)
            self.wait(tracker.duration * 0.15)
            self.play(FadeIn(r[:2]), run_time=tracker.duration * 0.3)
        self.wipe()

        a = tex(r"\frac{4}{9}", r"\times", r"\frac{3}{8}", size=100).move_to([0, 1.5, 0])
        b = tex(r"\frac{4 \times 3}{9 \times 8}", "=", r"\frac{1 \times 1}{3 \times 2}", "=", r"\frac{1}{6}", size=88,
                colors={2: GOOD, 4: TARGET_COLOR}).move_to([0, -1.2, 0])
        with self.voiceover(file="s3_21", text="And simplify before you multiply: the numbers stay small. Four ninths times "
                            "three eighths. Four and eight are both divisible by four. Three and nine, by three. We get "
                            "one sixth.") as tracker:
            self.wait(tracker.duration * 0.22)
            self.play(FadeIn(a), run_time=tracker.duration * 0.15)
            self.wait(tracker.duration * 0.05)
            self.play(FadeIn(b[0]), run_time=tracker.duration * 0.12)
            self.play(FadeIn(b[1:3]), run_time=tracker.duration * 0.2)
            self.play(FadeIn(b[3:]), run_time=tracker.duration * 0.12)
        self.wipe()

    # ==================================================================== short: division
    def divide(self):
        t = tex(r"\frac{a}{b} \div \frac{c}{d}", "=", r"\frac{a}{b} \times \frac{d}{c}", size=96, colors={2: TARGET_COLOR})
        with self.voiceover(file="s3_22", text="Multiplying was easy. For division, there is a famous rule: flip the second "
                            "fraction, and multiply.") as tracker:
            self.wait(tracker.duration * 0.35)
            self.play(FadeIn(t), run_time=tracker.duration * 0.35)
        self.wipe()
        q = self.ask("Why do we flip a fraction", "when we divide by it?")
        with self.voiceover(file="s3_23", text="Why do we flip a fraction when we divide by it?") as tracker:
            self.play(FadeIn(q), run_time=tracker.duration * 0.4)
        self.wipe(0.4)

        def three(fills, op=0.75):
            g = VGroup()
            for j in range(3):
                for i in range(4):
                    c = fills[4 * j + i]
                    g.add(Rectangle(width=0.88, height=1.2, stroke_color=WHITE, stroke_width=2, fill_color=c,
                                    fill_opacity=op).move_to([-5.55 + 3.85 * j + 0.88 * i + 0.38, -0.4, 0]))
            return g
        solid = VGroup(*[Rectangle(width=3.52, height=1.2, stroke_color=WHITE, stroke_width=4, fill_color=NUM_COLOR,
                                   fill_opacity=0.4).move_to([-3.85 + 3.85 * j, -0.4, 0]) for j in range(3)])
        quarters = three([NUM_COLOR] * 12)
        e1 = tex(r"3 \div \frac{1}{4}", "=", r"3 \times 4", "=", "12", size=76, colors={4: TARGET_COLOR}).move_to([0, 1.9, 0])
        with self.voiceover(file="s3_24", text="Dividing asks: how many times does it fit? How many quarters fit in three? "
                            "Each whole has four quarters. So three times four, which is twelve.") as tracker:
            self.play(FadeIn(solid), run_time=tracker.duration * 0.15)
            self.wait(tracker.duration * 0.1)
            self.play(FadeIn(e1[0]), run_time=tracker.duration * 0.12)
            self.wait(tracker.duration * 0.05)
            self.play(FadeOut(solid), FadeIn(quarters), run_time=tracker.duration * 0.2)
            self.play(FadeIn(e1[1:]), run_time=tracker.duration * 0.2)
        k = VGroup(tex(r"\div \frac{1}{4}", size=64, colors={0: NUM_COLOR}), Text("is the same as", font_size=38, color=MUTED),
                   tex(r"\times\, 4", size=72, colors={0: TARGET_COLOR})).arrange(RIGHT, buff=0.5).move_to([0, -2.4, 0])
        with self.voiceover(file="s3_25", text="So dividing by one quarter is the same as multiplying by four.") as tracker:
            self.play(FadeIn(k), run_time=tracker.duration * 0.5)
        self.wipe(0.4)
        cs = [GOOD, ORANGE, PURPLE, TARGET_COLOR]
        big = three([cs[i // 3] for i in range(12)], 1.0)
        e2 = tex(r"3 \div \frac{3}{4}", "=", r"12 \div 3", "=", "4", size=76, colors={4: TARGET_COLOR}).move_to([0, 1.9, 0])
        with self.voiceover(file="s3_26", text="Now, how many pieces of three quarters fit in three? These pieces are three "
                            "times bigger, so three times fewer fit. Twelve divided by three is four.") as tracker:
            self.play(FadeIn(e2[0]), FadeIn(quarters), run_time=tracker.duration * 0.2)
            self.wait(tracker.duration * 0.12)
            self.play(LaggedStart(*[AnimationGroup(*[FadeIn(big[3 * i + j]) for j in range(3)]) for i in range(4)],
                                  lag_ratio=0.6), run_time=tracker.duration * 0.35)
            self.play(FadeIn(e2[1:]), run_time=tracker.duration * 0.18)
        self.wipe(0.4)
        w = VGroup(tex(r"3 \div \frac{3}{4}", "=", r"3 \times 4 \div 3", size=80, colors={0: NUM_COLOR}),
                   tex(r"3 \div \frac{3}{4}", "=", r"3 \times \frac{4}{3}", "=", "4", size=80,
                       colors={0: NUM_COLOR, 2: TARGET_COLOR})).arrange(DOWN, buff=0.9)
        with self.voiceover(file="s3_27", text="We multiplied by four, and divided by three. That is the same as multiplying "
                            "by four thirds. The fraction is flipped. That is why the rule works.") as tracker:
            self.play(FadeIn(w[0]), run_time=tracker.duration * 0.25)
            self.wait(tracker.duration * 0.12)
            self.play(FadeIn(w[1]), run_time=tracker.duration * 0.25)
        self.wipe()

        t = Text("reciprocal", font_size=56, weight=BOLD, color=TARGET_COLOR).move_to([0, 2.2, 0])
        r = VGroup(tex(r"\frac{3}{4}", r"\;\to\;", r"\frac{4}{3}", size=88, colors={2: GOOD}),
                   tex(r"5 = \frac{5}{1}", r"\;\to\;", r"\frac{1}{5}", size=88, colors={2: GOOD})).arrange(RIGHT, buff=1.8)
        r.move_to([0, -0.3, 0])
        with self.voiceover(file="s3_28", text="The flipped fraction is called the reciprocal. The reciprocal of three "
                            "quarters is four thirds. The reciprocal of five is one fifth.") as tracker:
            self.play(FadeIn(t), run_time=tracker.duration * 0.25)
            self.play(FadeIn(r[0]), run_time=tracker.duration * 0.25)
            self.wait(tracker.duration * 0.1)
            self.play(FadeIn(r[1]), run_time=tracker.duration * 0.2)
        self.wipe()
        x = tex(r"\frac{2}{5} \div", r"\frac{3}{7}", "=", r"\frac{2}{5} \times", r"\frac{7}{3}", "=", r"\frac{14}{15}", size=96,
                colors={1: NUM_COLOR, 4: NUM_COLOR, 6: TARGET_COLOR})
        with self.voiceover(file="s3_29", text="An example. Two fifths divided by three sevenths. Keep the first, flip the "
                            "second, and multiply. That gives fourteen fifteenths.") as tracker:
            self.wait(tracker.duration * 0.12)
            self.play(FadeIn(x[:2]), run_time=tracker.duration * 0.25)
            self.play(FadeIn(x[2:5]), run_time=tracker.duration * 0.3)
            self.play(FadeIn(x[5:]), run_time=tracker.duration * 0.15)
        self.wipe()

    # ==================================================================== addition and subtraction
    def add_subtract(self):
        t = VGroup(MathTex("+", font_size=150, color=TARGET_COLOR), MathTex("-", font_size=150, color=ACCENT)).arrange(RIGHT, buff=1.5)
        with self.voiceover(file="s3_30", text="Now, addition and subtraction. They look easy, but it is also easy to make a "
                            "mistake here.") as tracker:
            self.play(FadeIn(t), run_time=tracker.duration * 0.4)
        self.wipe()

        # ---- short: common denominator
        e = tex(r"\frac{1}{2}", "+", r"\frac{1}{3}", "=", r"\frac{2}{5}", r"\;?", size=130,
                colors={0: NUM_COLOR, 2: GOOD, 4: ACCENT, 5: ACCENT})
        with self.voiceover(file="s3_31", text="Is one half plus one third equal to two fifths?") as tracker:
            self.play(FadeIn(e), run_time=tracker.duration * 0.5)
        self.play(e.animate.scale(0.55).move_to([0, 2.5, 0]), run_time=0.4)
        hb, fb = bar(2, 1, 8.5, 1.0, NUM_COLOR, 0.7, 1.0), bar(5, 2, 8.5, 1.0, ACCENT, -1.1, 1.0)
        lh, lf = frac(1, 2, 60, NUM_COLOR).move_to([-4.3, 0.7, 0]), frac(2, 5, 60, ACCENT).move_to([-4.3, -1.1, 0])
        dash = DashedLine([1.0, 1.5, 0], [1.0, -1.9, 0], color=TARGET_COLOR, stroke_width=5)
        with self.voiceover(file="s3_32", text="Let's check. Two fifths is less than one half. But we started with one half, "
                            "and added something. So it cannot be right.") as tracker:
            self.play(FadeIn(hb), FadeIn(lh), run_time=tracker.duration * 0.15)
            self.play(FadeIn(fb), FadeIn(lf), run_time=tracker.duration * 0.15)
            self.play(Create(dash), run_time=tracker.duration * 0.15)
            self.wait(tracker.duration * 0.25)
            self.play(Create(Cross(e[4], stroke_color=ACCENT, stroke_width=6)), run_time=tracker.duration * 0.15)
        self.wipe(0.4)
        h1, t1 = bar(2, 1, 8.5, 1.1, NUM_COLOR, 1.3, 1.0), bar(3, 1, 8.5, 1.1, GOOD, -0.9, 1.0)
        a1, a2 = frac(1, 2, 72, NUM_COLOR).move_to([-4.5, 1.3, 0]), frac(1, 3, 72, GOOD).move_to([-4.5, -0.9, 0])
        with self.voiceover(file="s3_33", text="The problem is the size of the pieces. A half and a third are different "
                            "pieces, so we cannot count them together.") as tracker:
            self.play(FadeIn(h1), FadeIn(a1), run_time=tracker.duration * 0.3)
            self.play(FadeIn(t1), FadeIn(a2), run_time=tracker.duration * 0.3)
        h2, t2 = bar(6, 3, 8.5, 1.1, NUM_COLOR, 1.3, 1.0), bar(6, 2, 8.5, 1.1, GOOD, -0.9, 1.0)
        b1, b2 = frac(3, 6, 72, NUM_COLOR).move_to(a1), frac(2, 6, 72, GOOD).move_to(a2)
        r = tex(r"\frac{3}{6}", "+", r"\frac{2}{6}", "=", r"\frac{5}{6}", size=72, colors={0: NUM_COLOR, 2: GOOD, 4: TARGET_COLOR})
        r.move_to([0, -2.75, 0])
        with self.voiceover(file="s3_34", text="So cut both into sixths. One half is three sixths. One third is two sixths. "
                            "Now the pieces are equal, and we can count them, which gives five sixths.") as tracker:
            self.wait(tracker.duration * 0.12)
            self.play(FadeOut(h1), FadeIn(h2), FadeOut(a1), FadeIn(b1), run_time=tracker.duration * 0.18)
            self.play(FadeOut(t1), FadeIn(t2), FadeOut(a2), FadeIn(b2), run_time=tracker.duration * 0.18)
            self.wait(tracker.duration * 0.15)
            self.play(FadeIn(r), run_time=tracker.duration * 0.25)
        self.wipe()

        c = VGroup(Text("best common denominator", font_size=40, weight=BOLD), MathTex("=", font_size=80),
                   Text("LCM", font_size=54, weight=BOLD, color=TARGET_COLOR)).arrange(RIGHT, buff=0.4)
        with self.voiceover(file="s3_35", text="The best common denominator is the lowest common multiple of the two "
                            "denominators. We learned to find it in the last video. For more "
                            "explanation, go to video one point two.") as tracker:
            self.play(FadeIn(c), run_time=tracker.duration * 0.3)
            self.wait(tracker.duration * 0.2)
            self.play(FadeIn(self.see("LCM", "1.2"), shift=LEFT * 0.3), run_time=tracker.duration * 0.1)
        self.wipe()
        L = VGroup(tex(r"\frac{5}{12} - \frac{3}{8}", size=80),
                   tex(r"\text{LCM of }12\text{ and }8 =", "24", size=54, colors={1: TARGET_COLOR}),
                   tex(r"\frac{5 \times 2}{12 \times 2} - \frac{3 \times 3}{8 \times 3}", "=", r"\frac{10}{24} - \frac{9}{24}", "=",
                       r"\frac{1}{24}", size=76, colors={4: TARGET_COLOR})).arrange(DOWN, buff=0.6).move_to([0, -0.3, 0])
        with self.voiceover(file="s3_36", text="Five twelfths minus three eighths. The L C M of twelve and eight is "
                            "twenty-four. Ten over twenty-four, minus nine over twenty-four, is one over "
                            "twenty-four.") as tracker:
            self.play(FadeIn(L[0]), run_time=tracker.duration * 0.2)
            self.play(FadeIn(L[1]), run_time=tracker.duration * 0.2)
            self.play(FadeIn(L[2][0]), run_time=tracker.duration * 0.15)
            self.play(FadeIn(L[2][1:3]), run_time=tracker.duration * 0.2)
            self.play(FadeIn(L[2][3:]), run_time=tracker.duration * 0.12)
        self.wipe()
        L = VGroup(tex(r"1\,\frac{1}{2} + \frac{2}{3}", "=", r"\frac{3}{2} + \frac{2}{3}", size=84),
                   tex("=", r"\frac{9}{6} + \frac{4}{6}", "=", r"\frac{13}{6}", "=", r"2\,\frac{1}{6}", size=84,
                       colors={5: TARGET_COLOR})).arrange(DOWN, buff=0.9)
        with self.voiceover(file="s3_37", text="With mixed numbers, first change them to improper fractions. One and a half, "
                            "plus two thirds, is three halves plus two thirds. Nine sixths plus four sixths "
                            "is thirteen sixths, which is two and one sixth.") as tracker:
            self.wait(tracker.duration * 0.22)
            self.play(FadeIn(L[0][0]), run_time=tracker.duration * 0.13)
            self.play(FadeIn(L[0][1:]), run_time=tracker.duration * 0.15)
            self.play(FadeIn(L[1][:2]), run_time=tracker.duration * 0.15)
            self.play(FadeIn(L[1][2:4]), run_time=tracker.duration * 0.12)
            self.play(FadeIn(L[1][4:]), run_time=tracker.duration * 0.1)
        self.wipe()

    # ==================================================================== ratios
    def ratios(self):
        q = self.ask("How do we compare", "the parts with each other?")
        a = Text("with a ratio", font_size=48, weight=BOLD, color=TARGET_COLOR).move_to([0, -1.9, 0])
        with self.voiceover(file="s3_38", text="A fraction compares a part with the whole. But how do we compare the parts "
                            "with each other? We use a ratio.") as tracker:
            self.wait(tracker.duration * 0.3)
            self.play(FadeIn(q), run_time=tracker.duration * 0.25)
            self.wait(tracker.duration * 0.12)
            self.play(FadeIn(a), run_time=tracker.duration * 0.15)
        self.wipe()

        cols = [MUTED, TARGET_COLOR, NUM_COLOR]
        blocks = VGroup(*[Square(1.35, stroke_color=BG, stroke_width=4, fill_color=cols[c], fill_opacity=0.85)
                          for c in (0, 1, 1, 2, 2, 2)]).arrange(RIGHT, buff=0.06).move_to([0, 0, 0])
        groups = [VGroup(blocks[0]), VGroup(*blocks[1:3]), VGroup(*blocks[3:])]
        names = [Text(n, font_size=38, color=WHITE if i == 0 else cols[i]).next_to(g, DOWN, buff=0.3)
                 for i, (n, g) in enumerate(zip(("cement", "sand", "gravel"), groups))]
        ratio = tex("1", ":", "2", ":", "3", size=110, colors={2: TARGET_COLOR, 4: NUM_COLOR}).move_to([0, 2.0, 0])
        with self.voiceover(file="s3_39", text="For example, we can mix concrete with one part of cement, two parts of sand, "
                            "and three parts of gravel. We write one to two to three.") as tracker:
            self.wait(tracker.duration * 0.2)
            for g, n in zip(groups, names):
                self.play(FadeIn(g, shift=UP * 0.2), FadeIn(n), run_time=tracker.duration * 0.15)
            self.play(FadeIn(ratio), run_time=tracker.duration * 0.2)
        kg = VGroup(*[Text("5", font_size=48, weight=BOLD, color=BG).move_to(b) for b in blocks])
        calc = tex(r"30 \div (1 + 2 + 3) = 30 \div 6 =", r"5\,\mathrm{kg}", size=60, colors={1: GOOD}).move_to([0, -2.5, 0])
        with self.voiceover(file="s3_40", text="How much do we need for thirty kilograms? One plus two plus three is six "
                            "parts. Thirty divided by six is five kilograms for each part.") as tracker:
            self.wait(tracker.duration * 0.35)
            self.play(FadeIn(calc), run_time=tracker.duration * 0.25)
            self.play(FadeIn(kg), run_time=tracker.duration * 0.2)
        res = tex("5", "+", "10", "+", "15", "=", r"30\,\mathrm{kg}", size=66,
                  colors={2: TARGET_COLOR, 4: NUM_COLOR, 6: GOOD}).move_to(calc)
        with self.voiceover(file="s3_41", text="So, five kilograms of cement, ten of sand, and fifteen of gravel. Together, "
                            "that makes thirty.") as tracker:
            self.play(FadeOut(calc), run_time=tracker.duration * 0.1)
            self.play(FadeIn(res[:5]), run_time=tracker.duration * 0.4)
            self.play(FadeIn(res[5:]), run_time=tracker.duration * 0.25)
        self.wipe()

        tb = VGroup(tex(r"\frac{1}{2}\,A", r"\qquad", r"\frac{3}{10}\,B", r"\qquad", r"\frac{1}{5}\,C", size=80),
                    tex(r"\frac{5}{10}", r"\qquad", r"\frac{3}{10}", r"\qquad", r"\frac{2}{10}", size=80),
                    tex("5", ":", "3", ":", "2", size=100)).arrange(DOWN, buff=0.6)
        for m in tb:
            m[0].set_color(NUM_COLOR)
            m[2].set_color(TARGET_COLOR)
            m[4].set_color(GOOD)
        for i in (0, 2, 4):
            tb[1][i].set_x(tb[0][i].get_x())
        with self.voiceover(file="s3_42", text="We can also start from fractions. A mixture is one half A, three tenths B, and "
                            "one fifth C. Write them with the same denominator: five tenths, three tenths, and two tenths. "
                            "The ratio is five to three to two.") as tracker:
            self.wait(tracker.duration * 0.12)
            self.play(FadeIn(tb[0]), run_time=tracker.duration * 0.2)
            self.wait(tracker.duration * 0.15)
            self.play(FadeIn(tb[1]), run_time=tracker.duration * 0.2)
            self.wait(tracker.duration * 0.05)
            self.play(FadeIn(tb[2]), run_time=tracker.duration * 0.15)
        self.wipe()

    # ==================================================================== short: percentages
    def percentages(self):
        f = tex(r"\frac{\;\;\;\;}{100}", size=150, colors={0: TARGET_COLOR})
        with self.voiceover(file="s3_43", text="There is one denominator that people use everywhere: one hundred.") as tracker:
            self.wait(tracker.duration * 0.45)
            self.play(FadeIn(f), run_time=tracker.duration * 0.3)
        self.wipe()

        s = 0.5
        grid = VGroup(*[Square(s, stroke_color=MUTED, stroke_width=1.5, fill_color=TARGET_COLOR, fill_opacity=0)
                        .move_to([-3.4 + s * (c - 4.5), -0.35 + s * (4.5 - r), 0]) for c in range(10) for r in range(10)])
        quarter = VGroup(*[g for i, g in enumerate(grid) if i // 10 < 5 and i % 10 < 5])
        e = VGroup(tex(r"25\%", size=100, colors={0: TARGET_COLOR}), tex(r"= \frac{25}{100}", size=80),
                   tex(r"= \frac{1}{4}", size=80, colors={0: GOOD})).arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to([3.2, -0.3, 0])
        with self.voiceover(file="s3_44", text="What does percent mean? It means out of one hundred. Here are one hundred "
                            "squares. Colour twenty-five. That is twenty-five percent. And it is also one "
                            "quarter.") as tracker:
            self.wait(tracker.duration * 0.12)
            self.play(FadeIn(grid), run_time=tracker.duration * 0.25)
            self.play(quarter.animate.set_fill(opacity=0.8), run_time=tracker.duration * 0.18)
            self.play(FadeIn(e[0]), FadeIn(e[1]), run_time=tracker.duration * 0.18)
            self.play(FadeIn(e[2]), run_time=tracker.duration * 0.12)
        self.wipe(0.4)
        t = Text("fraction → percentage", font_size=42, color=MUTED).move_to([0, 2.3, 0])
        x = tex(r"\frac{3}{5}", r"\times 100", "=", r"\frac{300}{5}", "=", "60", r"\;\to\; 60\%", size=84,
                colors={0: NUM_COLOR, 6: TARGET_COLOR})
        with self.voiceover(file="s3_45", text="To change a fraction to a percentage, multiply it by one hundred. Three fifths "
                            "times one hundred is three hundred over five, which equals sixty percent.") as tracker:
            self.play(FadeIn(t), run_time=tracker.duration * 0.15)
            self.wait(tracker.duration * 0.2)
            self.play(FadeIn(x[:2]), run_time=tracker.duration * 0.2)
            self.play(FadeIn(x[2:4]), run_time=tracker.duration * 0.15)
            self.play(FadeIn(x[4:]), run_time=tracker.duration * 0.15)
        self.wipe(0.4)
        t = Text("percentage of a number", font_size=42, color=MUTED).move_to([0, 2.3, 0])
        x = tex(r"15\%", r"\text{ of }80", "=", r"\frac{15}{100} \times 80", "=", "12", size=84,
                colors={0: TARGET_COLOR, 5: GOOD})
        with self.voiceover(file="s3_46", text="And to find a percentage of a number, multiply. Fifteen percent of eighty is "
                            "fifteen over one hundred, times eighty, which is twelve.") as tracker:
            self.play(FadeIn(t), run_time=tracker.duration * 0.15)
            self.wait(tracker.duration * 0.2)
            self.play(FadeIn(x[:2]), run_time=tracker.duration * 0.18)
            self.play(FadeIn(x[2:4]), run_time=tracker.duration * 0.2)
            self.play(FadeIn(x[4:]), run_time=tracker.duration * 0.12)
        self.wipe()

        zz = [[-2.4, 0, 0], [-1.2, 0, 0]] + [[-1.2 + 0.4 * (i + 0.5), 0.42 * (-1) ** i, 0] for i in range(6)] + \
             [[1.2, 0, 0], [2.4, 0, 0]]
        res = VMobject(color=TARGET_COLOR, stroke_width=7).set_points_as_corners(zz).move_to([0, 1.9, 0])
        val = tex(r"200\,\Omega \pm 5\%", size=72).move_to([0, 0.6, 0])
        c = tex(r"5\% \text{ of } 200 =", "10", size=62, colors={1: GOOD}).move_to([0, -0.7, 0])
        rng = tex(r"190\,\Omega", r"\;\text{ to }\;", r"210\,\Omega", size=76, colors={0: NUM_COLOR, 2: NUM_COLOR}).move_to([0, -2.1, 0])
        with self.voiceover(file="s3_47", text="Engineers use this every day. This resistor is two hundred ohms, with a "
                            "tolerance of five percent. Five percent of two hundred is ten. So its real value is between "
                            "one hundred ninety and two hundred ten ohms.") as tracker:
            self.play(FadeIn(res), run_time=tracker.duration * 0.15)
            self.play(FadeIn(val), run_time=tracker.duration * 0.2)
            self.wait(tracker.duration * 0.08)
            self.play(FadeIn(c), run_time=tracker.duration * 0.2)
            self.play(FadeIn(rng), run_time=tracker.duration * 0.25)
        self.wipe()

    # ==================================================================== short: percent of what?
    def trap(self):
        t = VGroup(node("percent of a number", MUTED, 8.2, 1.1, 42),
                   node("next: a common mistake", ACCENT, 8.2, 1.1, 42)).arrange(DOWN, buff=0.6)
        with self.voiceover(file="s3_60", text="Now we can find a percentage of any number. But let's see one more thing: a "
                            "mistake that many people make.") as tracker:
            self.play(FadeIn(t[0]), run_time=tracker.duration * 0.2)
            self.wait(tracker.duration * 0.3)
            self.play(FadeIn(t[1], shift=DOWN * 0.2), run_time=tracker.duration * 0.2)
        self.wipe()

        q = VGroup(tex(r"+20\%", size=110, colors={0: GOOD}), Text("then", font_size=46, color=MUTED),
                   tex(r"-20\%", size=110, colors={0: ACCENT})).arrange(RIGHT, buff=0.7).move_to([0, 0.8, 0])
        a = Text("the same price?", font_size=52, weight=BOLD).move_to([0, -1.4, 0])
        with self.voiceover(file="s3_48", text="A price goes up by twenty percent, and then down by twenty percent. Do we get "
                            "the same price back?") as tracker:
            self.play(FadeIn(q[0]), run_time=tracker.duration * 0.25)
            self.play(FadeIn(q[1:]), run_time=tracker.duration * 0.25)
            self.wait(tracker.duration * 0.1)
            self.play(FadeIn(a), run_time=tracker.duration * 0.2)
        self.wipe(0.4)
        u = 0.031

        def col(v, x, color):
            r = Rectangle(width=1.9, height=v * u, stroke_width=0, fill_color=color, fill_opacity=0.8)
            r.move_to([x, -2.7 + v * u / 2, 0])
            return VGroup(r, tex(str(v), size=64).next_to(r, UP, buff=0.2))
        c1, c2, c3 = col(100, -4.2, NUM_COLOR), col(120, 0, GOOD), col(96, 4.2, ACCENT)
        s1 = tex(r"+\,20\% \text{ of } 100", r"= +20", size=42, colors={1: GOOD}).move_to([-2.1, 2.7, 0])
        s2 = tex(r"-\,20\% \text{ of } 120", r"= -24", size=42, colors={1: ACCENT}).move_to([3.3, 2.7, 0])
        with self.voiceover(file="s3_49", text="Start with one hundred. Twenty percent of one hundred is twenty. So it goes up "
                            "to one hundred twenty.") as tracker:
            self.play(FadeIn(c1), run_time=tracker.duration * 0.25)
            self.play(FadeIn(s1), run_time=tracker.duration * 0.25)
            self.play(FadeIn(c2, shift=UP * 0.2), run_time=tracker.duration * 0.25)
        with self.voiceover(file="s3_50", text="Now, twenty percent down. But this time, it is twenty percent of one hundred "
                            "twenty. That is twenty-four. So we get ninety-six, not one hundred.") as tracker:
            self.wait(tracker.duration * 0.25)
            self.play(FadeIn(s2), run_time=tracker.duration * 0.3)
            self.play(FadeIn(c3, shift=DOWN * 0.2), run_time=tracker.duration * 0.2)
        self.wipe(0.4)
        p = Text("percent of what?", font_size=76, weight=BOLD, color=TARGET_COLOR)
        with self.voiceover(file="s3_51", text="The percentage is the same, but the whole has changed. So always ask: percent "
                            "of what?") as tracker:
            self.wait(tracker.duration * 0.45)
            self.play(FadeIn(p, scale=0.9), run_time=tracker.duration * 0.25)
        self.wipe()

    # ==================================================================== revision map
    def revision(self):
        """Everything from this video on one page (also the PNG for the students)."""
        r = RevisionMap(3)
        with self.voiceover(file="s3_55", text="Now, let's revise everything on one page. A fraction is a division: the "
                            "numerator is at the top, and the denominator is at the bottom. When the top is bigger, we "
                            "can write it as a mixed number.") as tracker:
            self.play(FadeOut(self.header), FadeIn(r.root, scale=0.8), run_time=tracker.duration * 0.16)
            self.show_cards(r, tracker, ((0.06, 0), (0.28, 1)))
        self.header = None
        with self.voiceover(file="s3_56", text="To simplify, divide the top and the bottom by their H C F. To multiply, "
                            "multiply the tops, and multiply the bottoms.") as tracker:
            self.show_cards(r, tracker, ((0.02, 2), (0.36, 3)))
        with self.voiceover(file="s3_57", text="To divide, flip the second fraction, and multiply. To add or subtract, first "
                            "write both fractions with the same denominator.") as tracker:
            self.show_cards(r, tracker, ((0.02, 4), (0.3, 5)))
        with self.voiceover(file="s3_58", text="For a ratio, count the parts. For a percentage, write it over one hundred, and "
                            "multiply. And remember the common mistakes: never add the denominators, and always ask: "
                            "percent of what?") as tracker:
            self.show_cards(r, tracker, ((0.02, 6), (0.33, 7)))
        with self.voiceover(file="s3_59", text="You can download this map as an image. The link is in the "
                            "description.") as tracker:
            self.play(r.root[0].animate.set_stroke(TARGET_COLOR, 6), run_time=tracker.duration * 0.3)
        self.wait(2)
        self.wipe()

    # ==================================================================== back to the map
    def recap(self):
        m = ArithmeticMap(done=2)
        with self.voiceover(file="s3_52", text="Back to our map. For fractions, remember: to divide, flip the second fraction "
                            "and multiply. And before you add, make the pieces equal.") as tracker:
            self.play(FadeIn(m.shown), run_time=tracker.duration * 0.15)
            self.play(*m.light(2), run_time=tracker.duration * 0.12)
            self.play(Write(m.rules[2]), run_time=tracker.duration * 0.3)
        self.play(FadeOut(m.shown), FadeOut(m.rules[2]), run_time=0.5)
        q = VGroup(frac(5, 8, 130, NUM_COLOR), Text("or", font_size=50, color=MUTED), frac(7, 11, 130, GOOD),
                   Text("?", font_size=90, weight=BOLD)).arrange(RIGHT, buff=0.7).move_to([0, 0.7, 0])
        a = Text("decimals", font_size=54, weight=BOLD, color=ACCENT).move_to([0, -2.0, 0])
        with self.voiceover(file="s3_53", text="We can now calculate with fractions. But which one is bigger, five eighths or "
                            "seven elevenths? It is hard to see. To answer that quickly, we need decimals, which we "
                            "will see in the next video.") as tracker:
            self.wait(tracker.duration * 0.25)
            self.play(FadeIn(q), run_time=tracker.duration * 0.25)
            self.wait(tracker.duration * 0.28)
            self.play(FadeIn(a, shift=UP * 0.2), run_time=tracker.duration * 0.12)
        # stays on screen for YouTube's end screen
        self.play(FadeIn(Text("next video: Arithmetic 1.4", font_size=34, color=MUTED).move_to([0, -2.9, 0])),
                  run_time=0.5)
        like, sub = self.like_subscribe()
        with self.voiceover(file="s3_61", text="If this video helped you understand fractions, hit the like button. And "
                            "subscribe, so we can learn decimals together in the next video.") as tracker:
            self.play(q.animate.scale(0.75).move_to([0, 0.45, 0]), run_time=tracker.duration * 0.12)   # room for the signs
            self.wait(tracker.duration * 0.18)
            self.play(FadeIn(like, scale=0.8), run_time=tracker.duration * 0.08)
            self.wait(tracker.duration * 0.08)
            self.play(FadeIn(sub, scale=0.8), run_time=tracker.duration * 0.08)
        self.wait(6)
        self.wipe(0.6)
