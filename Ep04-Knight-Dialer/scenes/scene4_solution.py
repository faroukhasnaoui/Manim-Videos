"""
Episode 4 - Knight Dialer | Scene 4: The Fibonacci solution

Render from the project root (Manim-Videos/):
    make scene EP=04 S=4          # quick preview, 480p
    make scene EP=04 S=4 Q=h      # final quality, 1080p60
"""
from manim import *
from manim_voiceover import VoiceoverScene

from style import *
from voice import RecordedVoice
from kd import *


PY_CODE = '''class Solution:
    def knightDialer(self, n: int) -> int:
        M = 10**9 + 7
        if n == 1:
            return 10

        def fib(k):                      # (F(k), F(k+1))
            if k == 0:
                return 0, 1
            a, b = fib(k // 2)
            c = a * (2*b - a) % M        # F(2m)
            d = (a*a + b*b) % M          # F(2m+1)
            return (d, (c + d) % M) if k % 2 else (c, d)

        if n % 2 == 0:
            return pow(2, n//2 + 1, M) * fib(n + 3)[0] % M
        return pow(2, n//2, M) * (fib(n + 5)[0] + fib(n)[0]) % M'''


class FibonacciSolution(VoiceoverScene):
    def construct(self):
        self.camera.background_color = BG
        self.set_speech_service(RecordedVoice())
        header = section_header("4 · The Fibonacci solution")

        ev_t = Text("n even", font_size=30, color=MUTED)
        ev = MathTex(r"T(n) = 2^{\,n/2+1} \cdot F_{n+3}", font_size=58)
        ev_x = MathTex(r"T(4) = 2^3 \cdot F_7 = 8 \cdot 13 = 104", font_size=42, color=GOOD)
        even = VGroup(ev_t, ev, ev_x).arrange(DOWN, buff=0.25).move_to(UP * 1.5)
        with self.voiceover(file="s4_01", text="So here is the answer for an even length. A power of two, times one "
                            "Fibonacci number.") as tracker:
            self.play(FadeIn(header, shift=RIGHT * 0.3), FadeIn(ev_t), run_time=tracker.duration * 0.2)
            self.play(Write(ev), run_time=tracker.duration * 0.35)
            self.play(FadeIn(ev_x), run_time=tracker.duration * 0.25)

        od_t = Text("n odd", font_size=30, color=MUTED)
        od = MathTex(r"T(n) = 2^{\,(n-1)/2} \cdot (F_{n+5} + F_n)", font_size=58)
        od_x = MathTex(r"T(3) = 2 \cdot (F_8 + F_3) = 2 \cdot (21 + 2) = 46", font_size=42, color=GOOD)
        odd = VGroup(od_t, od, od_x).arrange(DOWN, buff=0.25).move_to(DOWN * 1.3)
        with self.voiceover(file="s4_02", text="For an odd length, it is the same idea with two Fibonacci numbers. "
                            "Same rule, different start.") as tracker:
            self.play(FadeIn(od_t), Write(od), run_time=tracker.duration * 0.45)
            self.play(FadeIn(od_x), run_time=tracker.duration * 0.25)

        special = Text("n = 1 is special: key 5 counts, so 10", font_size=30, color=ACCENT).move_to(DOWN * 3.2)
        with self.voiceover(file="s4_03", text="Only length one is special, because there, five "
                            "counts.") as tracker:
            self.play(FadeIn(special), run_time=tracker.duration * 0.5)

        code = code_block(PY_CODE, max_w=11.5, max_h=6.0).move_to(DOWN * 0.45)
        with self.voiceover(file="s4_04", text="Here is the code.") as tracker:
            self.play(FadeOut(VGroup(even, odd, special)), run_time=tracker.duration * 0.35)
            self.play(FadeIn(code, shift=UP * 0.3), run_time=tracker.duration * 0.5)
        hl = line_box(code, 3, 4, ACCENT)
        with self.voiceover(file="s4_05", text="First, length one.") as tracker:
            self.play(Create(hl), run_time=tracker.duration * 0.6)
        with self.voiceover(file="s4_06", text="Then Fibonacci, by fast doubling. If you know number k, you can jump "
                            "straight to number two k.") as tracker:
            self.play(Transform(hl, line_box(code, 6, 12, TARGET_COLOR)), run_time=tracker.duration * 0.3)
        with self.voiceover(file="s4_07", text="And at the end, our two formulas.") as tracker:
            self.play(Transform(hl, line_box(code, 14, 16, GOOD)), run_time=tracker.duration * 0.5)

        # ---- rounds ----------------------------------------------------
        def bar(label, val, width, color, y):
            b = Rectangle(width=width, height=0.6, stroke_width=0, fill_color=color, fill_opacity=1)\
                .move_to([0, y, 0]).align_to([-4.0, 0, 0], LEFT)
            return VGroup(b, Text(label, font_size=28).next_to(b, LEFT, buff=0.3),
                          Text(val, font_size=30, color=color, weight=BOLD).next_to(b, RIGHT, buff=0.3))

        t = MathTex("n = 5000", font_size=46, color=MUTED).move_to(UP * 2.0)
        b1 = bar("DP", "4,999 rounds", 7.0, ACCENT, 0.9)
        b2 = bar("Fibonacci", "13 rounds", 0.05, GOOD, -0.2)
        cx = VGroup(MathTex("O(n)", font_size=60, color=ACCENT), MathTex(r"\to", font_size=60),
                    MathTex(r"O(\log n)", font_size=60, color=GOOD)).arrange(RIGHT, buff=0.4).move_to(DOWN * 1.9)
        with self.voiceover(file="s4_08", text="For five thousand, the usual way needs almost five thousand rounds. "
                            "Fibonacci needs thirteen.") as tracker:
            self.play(FadeOut(VGroup(code, hl)), run_time=tracker.duration * 0.12)
            self.play(FadeIn(t), GrowFromEdge(b1[0], LEFT), FadeIn(b1[1:]), run_time=tracker.duration * 0.35)
            self.play(GrowFromEdge(b2[0], LEFT), FadeIn(b2[1:]), run_time=tracker.duration * 0.25)
        with self.voiceover(file="s4_09", text="From n, to log n.") as tracker:
            self.play(Write(cx), run_time=tracker.duration * 0.7)

        # ---- the LeetCode result -----------------------------------------
        result = result_card().move_to(ORIGIN)
        acc = Text("Accepted  ·  121 / 121 testcases", font_size=30, color=GOOD)\
            .next_to(result, UP, buff=0.4)
        with self.voiceover(file="s4_10", text="On LeetCode, it takes one millisecond, and beats ninety-nine "
                            "point eight percent of submissions.") as tracker:
            self.play(FadeOut(VGroup(b1, b2, cx, t)), run_time=tracker.duration * 0.12)
            self.play(FadeIn(result[0], scale=0.95), FadeIn(acc), run_time=tracker.duration * 0.2)
            self.play(FadeIn(result[1][0], scale=1.2), run_time=tracker.duration * 0.2)
            self.play(FadeIn(result[1][1], scale=1.2), run_time=tracker.duration * 0.2)

        # x = runtime in ms, y = % of submissions (approximate shape of LeetCode's chart)
        dist = [(35, 4.8), (95, 1.7), (160, 2.4), (225, 2.4), (285, 0.9), (350, 3.5), (415, 5.4),
                (475, 17.5), (540, 2.2), (600, 5.8), (665, 5.3), (735, 1.9), (795, 0.7), (860, 2.2),
                (925, 1.8), (985, 1.2), (1050, 1.8), (1115, 0.7), (1175, 1.9), (1240, 1.0)] + \
               [(x, 0.6) for x in range(1300, 1600, 63)] + \
               [(1620, 1.5), (1685, 1.2), (1750, 1.5), (1810, 0.7), (1880, 0.7), (1940, 0.7),
                (2000, 1.2), (2065, 0.7), (2130, 1.2), (2190, 1.2), (2255, 1.5)] + \
               [(x, 0.6) for x in range(2320, 4700, 63)]
        axes = Axes(x_range=[0, 4700, 1000], y_range=[0, 20, 10], x_length=11, y_length=3.8,
                    y_axis_config={"stroke_opacity": 0},
                    axis_config={"color": MUTED, "include_tip": False, "stroke_width": 2},
                    x_axis_config={"numbers_to_include": [1000, 2000, 3000, 4000], "font_size": 24})\
            .move_to(DOWN * 0.95)
        bars = VGroup(*[Rectangle(width=axes.x_axis.unit_size * 42, height=axes.y_axis.unit_size * h,
                                  stroke_width=0, fill_color=NUM_COLOR, fill_opacity=0.85)
                        .move_to(axes.c2p(x, 0), aligned_edge=DOWN) for x, h in dist])
        xl = Text("runtime (ms)", font_size=22, color=MUTED).next_to(axes.x_axis, DOWN, buff=0.15)\
            .align_to(axes.x_axis, RIGHT)
        peak = Text("most common: about half a second", font_size=28, color=ACCENT)\
            .next_to(bars[7], RIGHT, buff=0.3).align_to(bars[7], UP)
        me = VGroup(Text("me: 1 ms", font_size=26, color=GOOD, weight=BOLD),
                    Arrow(UP * 0.4, DOWN * 0.4, color=GOOD, buff=0, stroke_width=5))\
            .arrange(DOWN, buff=0.08).next_to(axes.c2p(0, 5.4), UP, buff=0.05)
        chart = VGroup(result, axes, bars, xl, peak, me)
        with self.voiceover(file="s4_11", text="The most common time is around half a second.") as tracker:
            self.play(FadeOut(acc), result.animate.scale(0.5).move_to([4.0, 2.5, 0]), FadeIn(axes), FadeIn(xl),
                      run_time=tracker.duration * 0.25)
            self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.01),
                      run_time=tracker.duration * 0.35)
            self.play(bars[7].animate.set_fill(ACCENT, 1), FadeIn(peak), FadeIn(me),
                      run_time=tracker.duration * 0.25)

        t2 = MathTex("n = 10^{18}", font_size=60).move_to(UP * 1.6)
        r1 = Text("DP: thousands of years", font_size=40, color=ACCENT, weight=BOLD).move_to(UP * 0.2)
        r2 = Text("Fibonacci: 60 rounds, instant", font_size=40, color=GOOD, weight=BOLD).move_to(DOWN * 0.9)
        with self.voiceover(file="s4_12", text="And for a billion billion? The usual way would run for thousands of "
                            "years. This one takes sixty rounds.") as tracker:
            self.play(FadeOut(chart), FadeIn(t2), run_time=tracker.duration * 0.2)
            self.play(FadeIn(r1, shift=UP * 0.2), run_time=tracker.duration * 0.3)
            self.play(FadeIn(r2, shift=UP * 0.2), run_time=tracker.duration * 0.3)
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.7)
