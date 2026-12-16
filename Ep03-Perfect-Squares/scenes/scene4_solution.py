"""
Episode 3 - Perfect Squares | Scene 4: The math solution + the LeetCode result

Render from the project root (Manim-Videos/):
    make scene EP=03 S=4          # quick preview, 480p
    make scene EP=03 S=4 Q=h      # final quality, 1080p60
"""
from manim import *
from manim_voiceover import VoiceoverScene

from style import *
from voice import RecordedVoice
from ps import *

PY_CODE = '''from math import isqrt
class Solution:
    def numSquares(self, n: int) -> int:
        def is_square(m):
            return isqrt(m) ** 2 == m
        if is_square(n):                    # 1 square
            return 1
        while n % 4 == 0:                   # divide out the 4s
            n //= 4
        if n % 8 == 7:                      # Legendre
            return 4
        for a in range(1, isqrt(n) + 1):    # 2 squares?
            if is_square(n - a * a):
                return 2
        return 3                            # Lagrange'''


class MathSolution(VoiceoverScene):
    def construct(self):
        self.camera.background_color = BG
        self.set_speech_service(RecordedVoice())

        header = section_header("4 · The math solution")
        code = Code(code_string=PY_CODE, language="python", formatter_style="monokai",
                    background="window",
                    background_config={"fill_color": "#161B22", "stroke_color": MUTED},
                    paragraph_config={"font": MONO, "font_size": 24})
        code.scale_to_fit_height(min(code.height, 5.9)).move_to(DOWN * 0.35)
        if code.width > 12.5:
            code.scale_to_fit_width(12.5)
        lines = code.code_lines

        def box(a, b, color):
            return SurroundingRectangle(VGroup(*lines[a:b + 1]), color=color, buff=0.06,
                                        corner_radius=0.06, stroke_width=3)

        with self.voiceover(file="s4_01", text="Here is the code.") as tracker:
            self.play(FadeIn(header, shift=RIGHT * 0.3), run_time=0.4)
            self.play(FadeIn(code, shift=UP * 0.3), run_time=max(tracker.duration - 0.5, 0.6))

        hl = box(5, 6, ANS_COLOR[1])
        with self.voiceover(file="s4_02", text="If n is a perfect square, the answer is one.") as tracker:
            self.play(Create(hl), run_time=tracker.duration * 0.5)

        with self.voiceover(file="s4_03", text="Then divide out every four.") as tracker:
            self.play(Transform(hl, box(7, 8, WHITE)), run_time=tracker.duration * 0.5)

        with self.voiceover(file="s4_04", text="If what is left has remainder seven modulo eight, the "
                            "answer is four. That is Legendre.") as tracker:
            self.play(Transform(hl, box(9, 10, ANS_COLOR[4])), run_time=tracker.duration * 0.4)

        with self.voiceover(file="s4_05", text="Then try every a. If n minus a squared is a square, "
                            "the answer is two.") as tracker:
            self.play(Transform(hl, box(11, 13, ANS_COLOR[2])), run_time=tracker.duration * 0.4)

        with self.voiceover(file="s4_06", text="Otherwise, three. That is Lagrange.") as tracker:
            self.play(Transform(hl, box(14, 14, "#C9D1D9")), run_time=tracker.duration * 0.5)

        # ---- steps: DP vs math -----------------------------------------
        def bar(label, steps, width, color):
            b = Rectangle(width=width, height=0.55, stroke_width=0, fill_color=color, fill_opacity=1)
            name = Text(label, font_size=28).next_to(b, LEFT, buff=0.3)
            val = Text(steps, font_size=28, color=color).next_to(b, RIGHT, buff=0.3)
            return VGroup(name, b, val)

        b_dp = bar("DP", "~700,000 steps", 7.5, ACCENT)
        b_math = bar("math", "~100 steps", 0.06, GOOD)
        for b in (b_dp, b_math):
            b[1].align_to([-4.5, 0, 0], LEFT)
            b[0].next_to(b[1], LEFT, buff=0.3)
            b[2].next_to(b[1], RIGHT, buff=0.3)
        b_dp.set_y(0.9)
        b_math.set_y(-0.1)
        nlbl = MathTex(r"n = 10^4", font_size=40, color=MUTED).move_to(UP * 2.2)
        with self.voiceover(file="s4_07", text="No table at all. For ten thousand, about a hundred steps "
                            "instead of seven hundred thousand.") as tracker:
            self.play(FadeOut(VGroup(code, hl)), run_time=0.4)
            self.play(FadeIn(nlbl), GrowFromEdge(b_dp[1], LEFT), FadeIn(b_dp[0]), FadeIn(b_dp[2]),
                      run_time=tracker.duration * 0.4)
            self.play(GrowFromEdge(b_math[1], LEFT), FadeIn(b_math[0]), FadeIn(b_math[2]),
                      run_time=tracker.duration * 0.3)

        cplx = VGroup(
            VGroup(MathTex(r"O(\sqrt{n})", font_size=54, color=GOOD),
                   Text("time", font_size=28, color=MUTED)).arrange(RIGHT, buff=0.25),
            VGroup(MathTex(r"O(1)", font_size=54, color=GOOD),
                   Text("memory", font_size=28, color=MUTED)).arrange(RIGHT, buff=0.25),
        ).arrange(RIGHT, buff=1.2).move_to(DOWN * 1.9)
        with self.voiceover(file="s4_08", text="Time: the square root of n. Memory: constant.") as tracker:
            self.play(FadeIn(cplx[0], shift=UP * 0.2), run_time=tracker.duration * 0.4)
            self.play(FadeIn(cplx[1], shift=UP * 0.2), run_time=tracker.duration * 0.35)

        # ---- the LeetCode result ----------------------------------------
        card = RoundedRectangle(width=9.5, height=3.1, corner_radius=0.25, stroke_color=MUTED,
                                stroke_width=2, fill_color="#161B22", fill_opacity=1)
        acc = Text("Accepted", font_size=40, color=GOOD, weight=BOLD)
        passed = Text("589 / 589 testcases passed", font_size=26, color=MUTED)
        top = VGroup(acc, passed).arrange(RIGHT, buff=0.4, aligned_edge=DOWN)
        rt_lbl = Text("Runtime", font_size=26, color=MUTED)
        ms = VGroup(Text("1", font_size=72, weight=BOLD), Text("ms", font_size=32, color=MUTED))\
            .arrange(RIGHT, buff=0.12, aligned_edge=DOWN)
        beats = VGroup(Text("beats", font_size=30, color=MUTED),
                       Text("98.02%", font_size=60, weight=BOLD, color=GOOD))\
            .arrange(RIGHT, buff=0.2, aligned_edge=DOWN)
        runtime = VGroup(rt_lbl, VGroup(ms, beats).arrange(RIGHT, buff=0.9, aligned_edge=DOWN))\
            .arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        inside = VGroup(top, runtime).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to(card)
        result = VGroup(card, inside).move_to(UP * 0.2)
        with self.voiceover(file="s4_09", text="I submitted it to LeetCode.") as tracker:
            self.play(FadeOut(VGroup(b_dp, b_math, nlbl, cplx)), run_time=0.4)
            self.play(FadeIn(card, scale=0.95), FadeIn(top, shift=UP * 0.2),
                      run_time=max(tracker.duration - 0.5, 0.6))

        with self.voiceover(file="s4_10", text="One millisecond. It beats ninety-eight percent of "
                            "submissions.") as tracker:
            self.play(FadeIn(rt_lbl), FadeIn(ms, scale=1.3), run_time=tracker.duration * 0.35)
            self.play(FadeIn(beats, scale=1.3), card.animate.set_stroke(GOOD, width=3),
                      run_time=tracker.duration * 0.35)

        # ---- runtime distribution: the shape of LeetCode's chart ----------
        # x = runtime in ms, y = % of submissions (approximate shape)
        dist = [(31, 5.0), (90, 1.7), (150, 0.9)] + [(x, 0.45) for x in range(220, 1150, 70)] + \
               [(1150, 1.4), (1215, 1.1), (1274, 2.8), (1340, 5.5), (1400, 3.4), (1460, 5.2),
                (1520, 3.1), (1580, 4.1), (1640, 2.7), (1700, 3.5), (1760, 7.8), (1830, 12.5),
                (1895, 4.1), (1960, 1.9), (2020, 1.8), (2090, 1.6), (2150, 1.2)] + \
               [(x, 0.45) for x in range(2220, 4600, 70)]
        axes = Axes(x_range=[0, 4600, 1000], y_range=[0, 14, 5], x_length=10.5, y_length=3.2,
                    axis_config={"color": MUTED, "include_tip": False, "stroke_width": 2},
                    x_axis_config={"numbers_to_include": [0, 1000, 2000, 3000, 4000],
                                   "font_size": 22},
                    ).move_to(DOWN * 0.9)
        bars = VGroup(*[Rectangle(width=axes.x_axis.unit_size * 45,
                                  height=max(axes.y_axis.unit_size * h, 0.02), stroke_width=0,
                                  fill_color=NUM_COLOR, fill_opacity=0.85)
                        .move_to(axes.c2p(x, 0), aligned_edge=DOWN) for x, h in dist])
        xl = Text("runtime (ms)", font_size=22, color=MUTED).next_to(axes.x_axis, DOWN, buff=0.45)\
            .align_to(axes.x_axis, RIGHT)
        you = VGroup(Text("me: 1 ms", font_size=28, color=GOOD, weight=BOLD),
                     Arrow(UP * 0.4, DOWN * 0.4, color=GOOD, buff=0, stroke_width=5))\
            .arrange(DOWN, buff=0.08).next_to(axes.c2p(0, 6.5), UP, buff=0.05)
        crowd = SurroundingRectangle(VGroup(*bars[17:35]), color=ACCENT, buff=0.1, stroke_width=3)
        crowd_lbl = Text("most submissions: 1 to 2 seconds", font_size=26, color=ACCENT)\
            .next_to(crowd, UP, buff=0.15)
        small = VGroup(card, inside)
        with self.voiceover(file="s4_11", text="Most submissions sit here, between one and two "
                            "seconds.") as tracker:
            self.play(small.animate.scale(0.55).to_edge(UP, buff=0.4).shift(RIGHT * 2.5),
                      run_time=0.6)
            self.play(Create(axes), FadeIn(xl), run_time=0.5)
            self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.01),
                      run_time=max(tracker.duration * 0.45, 0.8))
            self.play(Create(crowd), FadeIn(crowd_lbl), run_time=tracker.duration * 0.25)

        times = MathTex(r"\approx 1000\times", r"\text{ faster}", font_size=60, color=GOOD)\
            .move_to([3.2, 0.3, 0])
        with self.voiceover(file="s4_12", text="Same answers, about a thousand times faster.") as tracker:
            self.play(FadeIn(you, shift=DOWN * 0.3), run_time=tracker.duration * 0.35)
            self.play(Write(times), run_time=tracker.duration * 0.45)

        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
