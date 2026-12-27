"""
Episode 1 - Arithmetic | Scene 0: Introduction, why we need arithmetic

Render from the project root (Manim-Videos/):
    make scene SERIES=engmath EP=01 S=0          # quick preview, 480p
    make scene SERIES=engmath EP=01 S=0 Q=h      # final quality, 1080p60
"""
from manim import *
from manim_voiceover import VoiceoverScene

from style import *
from voice import RecordedVoice
from arith import *


class Intro(Lesson, VoiceoverScene):
    def construct(self):
        self.camera.background_color = BG
        self.set_speech_service(RecordedVoice())

        # ---- what arithmetic is --------------------------------------------
        title = Text("Arithmetic", font_size=96, weight=BOLD).move_to(UP * 0.6)
        sub = Text("the first foundation", font_size=40, color=MUTED).next_to(title, DOWN, buff=0.45)
        with self.voiceover(file="s0_01", text="Arithmetic is the first foundation of mathematics.") as tracker:
            self.play(Write(title), run_time=tracker.duration * 0.5)
            self.play(FadeIn(sub, shift=UP * 0.2), run_time=tracker.duration * 0.3)

        ops = VGroup(*[node(MathTex(s, font_size=90, color=c), c, 1.7, 1.7) for s, c in
                       (("+", TARGET_COLOR), ("-", ACCENT), (r"\times", NUM_COLOR), (r"\div", GOOD))])
        ops.arrange(RIGHT, buff=0.7).move_to(DOWN * 1.2)
        with self.voiceover(file="s0_02", text="It is the study of numbers, and what we can do with them: add, "
                            "subtract, multiply, and divide.") as tracker:
            self.play(FadeOut(sub), title.animate.scale(0.75).move_to(UP * 1.7), run_time=tracker.duration * 0.3)
            for o in ops:
                self.play(FadeIn(o, scale=0.7), run_time=tracker.duration * 0.15)
        self.wipe()

        # ---- everything is built on it -----------------------------------------
        def block(text, color, w, y):
            b = Rectangle(width=w, height=1.15, stroke_color=color, stroke_width=4, fill_color=CARD, fill_opacity=1)
            return VGroup(b, Text(text, font_size=38, weight=BOLD, color=color)).move_to([0, y, 0])
        blocks = VGroup(block("Arithmetic", TARGET_COLOR, 11, -2.4), block("Algebra", NUM_COLOR, 9, -1.15),
                        block("Functions", GOOD, 7, 0.1), block("Calculus", PURPLE, 5, 1.35))
        with self.voiceover(file="s0_03", text="Everything in this series is built on it.") as tracker:
            for b in blocks:
                self.play(FadeIn(b, shift=DOWN * 0.4), run_time=tracker.duration * 0.22)
        self.wipe()

        n = tex("3", "+", "3", "=", "2", r"\cdot", "3", size=84, colors={0: TARGET_COLOR, 2: TARGET_COLOR,
                                                                       6: TARGET_COLOR}).move_to(UP * 1.0)
        a = tex("a", "+", "a", "=", "2", r"\cdot", "a", size=84, colors={0: NUM_COLOR, 2: NUM_COLOR,
                                                                       6: NUM_COLOR}).move_to(DOWN * 1.0)
        with self.voiceover(file="s0_04", text="In algebra, letters stand for numbers, and they follow the same "
                            "rules.") as tracker:
            self.play(Write(n), run_time=tracker.duration * 0.35)
            self.play(TransformFromCopy(n, a), run_time=tracker.duration * 0.4)
        self.wipe()

        ax = Axes(x_range=[0, 6, 1], y_range=[0, 4, 1], x_length=9.5, y_length=5, tips=False,
                  axis_config={"color": MUTED}).move_to(DOWN * 0.1)
        curve = ax.plot(lambda x: 1.2 + 0.9 * np.sin(0.9 * x) + 0.25 * x, x_range=[0, 6], color=PURPLE,
                        stroke_width=6)

        def bars(k):
            return ax.get_riemann_rectangles(curve, x_range=[0, 6], dx=6 / k, color=[NUM_COLOR, PURPLE],
                                             fill_opacity=0.55, stroke_width=1, input_sample_type="center")
        r = bars(6)
        with self.voiceover(file="s0_05", text="In calculus, we still add, multiply, and divide, but with very "
                            "small pieces.") as tracker:
            self.play(FadeIn(ax), Create(curve), FadeIn(r), run_time=tracker.duration * 0.4)
            for k in (12, 30, 60):
                new = bars(k)
                self.play(FadeOut(r), FadeIn(new), run_time=tracker.duration * 0.16)
                r = new
        self.wipe()

        # ---- engineers use it every day -------------------------------------------
        beam = VGroup(Rectangle(width=3.2, height=0.32, stroke_width=0, fill_color=NUM_COLOR, fill_opacity=1),
                      Triangle(color=MUTED, fill_opacity=1).scale(0.28).move_to([-1.4, -0.42, 0]),
                      Triangle(color=MUTED, fill_opacity=1).scale(0.28).move_to([1.4, -0.42, 0]),
                      Arrow([0, 1.35, 0], [0, 0.16, 0], buff=0, color=ACCENT, stroke_width=8))
        zz = [[-1.6, 0, 0], [-0.9, 0, 0]] + [[-0.9 + 0.3 * (i + 0.5), 0.32 * (-1) ** i, 0] for i in range(6)] + \
             [[0.9, 0, 0], [1.6, 0, 0]]
        res = VMobject(color=TARGET_COLOR, stroke_width=6).set_points_as_corners(zz)
        ruler = VGroup(Rectangle(width=3.2, height=0.8, stroke_color=GOOD, stroke_width=4),
                       *[Line([-1.5 + 0.2 * i, 0.4, 0], [-1.5 + 0.2 * i, 0.4 - (0.4 if i % 5 == 0 else 0.22), 0],
                              color=GOOD, stroke_width=3) for i in range(16)])
        tools = VGroup()
        for d, name, x in ((beam, "beam", -4.5), (res, "resistor", 0), (ruler, "measurement", 4.5)):
            d.move_to([x, 0.5, 0])
            tools.add(VGroup(d, Text(name, font_size=36).move_to([x, -1.3, 0])))
        with self.voiceover(file="s0_06", text="And engineers use it every day: to size a beam, to choose a "
                            "resistor, or to read a measurement.") as tracker:
            self.wait(tracker.duration * 0.25)
            for t in tools:
                self.play(FadeIn(t, shift=UP * 0.2), run_time=tracker.duration * 0.22)
        self.wipe()

        # ---- one mistake travels ------------------------------------------------------
        def chain(vals, color):
            g = VGroup(tex(r"12 \times 15 =", vals[0], size=52, colors={1: color}), tex(r"+\,20 =", vals[1], size=52,
                       colors={1: color}), tex(r"\div\,2 =", vals[2], size=52, colors={1: color}))
            for m, x in zip(g, (-4.2, 0.4, 4.3)):
                m.move_to([x, 0, 0])
            arrows = [Arrow(a.get_right(), b.get_left(), buff=0.2, color=MUTED, stroke_width=4)
                      for a, b in zip(g, g[1:])]
            return VGroup(g[0], arrows[0], g[1], arrows[1], g[2])
        bad = chain(("170", "190", "95"), ACCENT).shift(UP * 1.1)
        good = chain(("180", "200", "100"), GOOD).shift(DOWN * 1.1)
        with self.voiceover(file="s0_07", text="If one small calculation is wrong, everything after it is wrong "
                            "too.") as tracker:
            self.play(LaggedStart(*[FadeIn(m, shift=RIGHT * 0.2) for m in bad], lag_ratio=0.5),
                      run_time=tracker.duration * 0.6)
            self.play(FadeIn(good), run_time=tracker.duration * 0.25)

        why = VGroup(node("the rule", NUM_COLOR, 4.0, 1.3, 42), MathTex("+", font_size=80),
                     node("the reason", TARGET_COLOR, 4.0, 1.3, 42)).arrange(RIGHT, buff=0.5)
        self.wipe()
        with self.voiceover(file="s0_08", text="So we will take our time, and understand why each rule "
                            "works.") as tracker:
            self.play(FadeIn(why[0]), run_time=tracker.duration * 0.3)
            self.play(FadeIn(why[1]), FadeIn(why[2]), run_time=tracker.duration * 0.3)
        self.wipe()

        # ---- the course map (also the PNG for the students) --------------------------------
        m = RevisionMap(0)
        with self.voiceover(file="s0_09", text="Here is the map of what we will learn, video by video.") as tracker:
            self.play(FadeIn(m.root, scale=0.8), run_time=tracker.duration * 0.5)
        with self.voiceover(file="s0_10", text="Integers. Factors and primes. Fractions. Decimals. Powers and roots. "
                            "Standard form. And number systems.") as tracker:
            for k in range(7):
                self.play(Create(m.links[k]), FadeIn(m.cards[k]), run_time=tracker.duration * 0.13)
        with self.voiceover(file="s0_11", text="At the end, we practise with exercises. Every video finishes with a map "
                            "like this one, that you can download. In the next video, we begin with "
                            "integers.") as tracker:
            self.play(Create(m.links[7]), FadeIn(m.cards[7]), run_time=tracker.duration * 0.15)
            self.wait(tracker.duration * 0.58)
            self.play(m.links[0].animate.set_stroke(width=9), m.cards[0][0].animate.set_stroke(width=8),
                      run_time=tracker.duration * 0.15)
        self.wait(1.5)
        self.wipe(0.6)

        nxt = VGroup(Text("next video", font_size=36, color=MUTED),
                     Text("1.1  Integers", font_size=72, weight=BOLD, color=TARGET_COLOR)).arrange(DOWN, buff=0.4)
        self.play(FadeIn(nxt), run_time=0.6)
        self.wait(6)                                  # time for YouTube's end screen
        self.wipe(0.6)
