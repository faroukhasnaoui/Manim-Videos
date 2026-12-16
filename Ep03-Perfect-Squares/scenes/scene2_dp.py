"""
Episode 3 - Perfect Squares | Scene 2: The usual solution (dynamic programming)

Render from the project root (Manim-Videos/):
    make scene EP=03 S=2          # quick preview, 480p
    make scene EP=03 S=2 Q=h      # final quality, 1080p60
"""
from manim import *
from manim_voiceover import VoiceoverScene

from style import *
from voice import RecordedVoice
from ps import *

PY_CODE = '''class Solution:
    def numSquares(self, n: int) -> int:
        dp = [0] + [n] * n
        for i in range(1, n + 1):
            j = 1
            while j * j <= i:
                dp[i] = min(dp[i], dp[i - j * j] + 1)
                j += 1
        return dp[n]'''

N = 13


class DynamicProgramming(VoiceoverScene):
    def construct(self):
        self.camera.background_color = BG
        self.set_speech_service(RecordedVoice())
        dp = dp_answers(N)

        header = section_header("2 · The usual solution")
        title = Text("Dynamic programming", font_size=34, weight=BOLD)\
            .next_to(header, DOWN, aligned_edge=LEFT, buff=0.4)

        with self.voiceover(file="s2_01", text="The usual way is dynamic programming.") as tracker:
            self.play(FadeIn(header, shift=RIGHT * 0.3), FadeIn(title), run_time=tracker.duration * 0.6)

        cells, idx = dp_row(dp, size=0.7, upto=0)
        row = VGroup(cells, idx).move_to(UP * 0.4)
        lbl = MathTex(r"\text{dp}", font_size=40, color=MUTED).next_to(cells, LEFT, buff=0.3)
        meaning = MathTex(r"\text{dp}[i] = \text{fewest squares that add up to } i", font_size=42)\
            .move_to(UP * 1.65)
        with self.voiceover(file="s2_02", text="Let dp of i be the fewest squares that add up "
                            "to i.") as tracker:
            self.play(FadeIn(row), FadeIn(lbl), run_time=tracker.duration * 0.35)
            self.play(Write(meaning), run_time=tracker.duration * 0.5)

        with self.voiceover(file="s2_03", text="dp of zero is zero.") as tracker:
            self.play(Indicate(cells[0], color=TARGET_COLOR), run_time=tracker.duration * 0.6)

        # ---- the recurrence, with tiles ---------------------------------
        rec = MathTex(r"\text{dp}[i]", r"=", r"1 + \min_{j^2 \le i}", r"\text{dp}[\,i - j^2\,]",
                      font_size=48)
        rec[2].set_color(TARGET_COLOR)
        rec[3].set_color(NUM_COLOR)
        rec.move_to(DOWN * 2.3)
        pick = VGroup(MathTex(r"i", font_size=44), MathTex("=", font_size=44),
                      MathTex(r"i - j^2", font_size=44, color=NUM_COLOR), MathTex("+", font_size=44),
                      square_tile(2, unit=0.32)).arrange(RIGHT, buff=0.25).move_to(DOWN * 2.1)
        pick_note = Text("last square j²   ·   the rest is already solved", font_size=26,
                         color=MUTED).next_to(pick, DOWN, buff=0.3)
        with self.voiceover(file="s2_04", text="To build i, pick the last square, j squared. What is "
                            "left is i minus j squared, and we already know its answer.") as tracker:
            self.play(FadeIn(pick, shift=UP * 0.2), run_time=tracker.duration * 0.4)
            self.play(FadeIn(pick_note), Indicate(pick[2], color=NUM_COLOR),
                      run_time=tracker.duration * 0.4)

        with self.voiceover(file="s2_05", text="So dp of i is one plus the smallest dp of i minus j "
                            "squared, over every square that fits.") as tracker:
            self.play(FadeOut(VGroup(pick, pick_note)), run_time=0.4)
            self.play(Write(rec), run_time=max(tracker.duration * 0.7, 1.0))

        # ---- fill the table ---------------------------------------------
        def reveal(i, rt):
            self.play(cells[i][1].animate.set_opacity(1), Indicate(cells[i][0], color=WHITE,
                                                                   scale_factor=1.1), run_time=rt)

        with self.voiceover(file="s2_06", text="Let's fill the table.") as tracker:
            self.play(FadeOut(meaning), rec.animate.scale(0.85).move_to(UP * 1.65),
                      run_time=tracker.duration * 0.7)

        with self.voiceover(file="s2_07", text="One is one square. Two is one plus one. Three is "
                            "three ones.") as tracker:
            for i in (1, 2, 3):
                reveal(i, tracker.duration * 0.28)

        with self.voiceover(file="s2_08", text="Four is a square itself, so one.") as tracker:
            reveal(4, tracker.duration * 0.6)

        with self.voiceover(file="s2_09", text="And so on, cell by cell.") as tracker:
            step = tracker.duration * 0.9 / 7
            for i in range(5, 12):
                reveal(i, step)

        # ---- dp[12] from 11, 8, 3 ---------------------------------------
        arrows, labels = VGroup(), VGroup()
        for k, color in ((1, MUTED), (2, GOOD), (3, MUTED)):
            src = cells[12][0].get_bottom()
            dst = cells[12 - k * k][0].get_bottom()
            a = CurvedArrow(src + DOWN * 0.05, dst + DOWN * 0.05, angle=-PI * 0.5 * (1 + 0.1 * k),
                            color=color, stroke_width=4 if color == GOOD else 3, tip_length=0.18)
            arrows.add(a)
            labels.add(MathTex(f"-{k * k}", font_size=30, color=color)
                       .next_to(a, DOWN, buff=0.05))
        calc = MathTex(r"\text{dp}[12] = 1 + \min(", r"\text{dp}[11]", ",", r"\text{dp}[8]", ",",
                       r"\text{dp}[3]", r")", r"= 1 + \min(3, 2, 3) = 3", font_size=38)
        calc[3].set_color(GOOD)
        calc.move_to(DOWN * 2.9)
        with self.voiceover(file="s2_10", text="For twelve: twelve minus one, twelve minus four, "
                            "twelve minus nine. The best is eight, plus one square: three.") as tracker:
            self.play(LaggedStart(*[Create(a) for a in arrows], lag_ratio=0.4),
                      LaggedStart(*[FadeIn(l) for l in labels], lag_ratio=0.4),
                      run_time=tracker.duration * 0.45)
            self.play(Write(calc), run_time=tracker.duration * 0.3)
            reveal(12, tracker.duration * 0.15)
        reveal(13, 0.3)

        # ---- the code -----------------------------------------------------
        code = Code(code_string=PY_CODE, language="python", formatter_style="monokai",
                    background="window",
                    background_config={"fill_color": "#161B22", "stroke_color": MUTED},
                    paragraph_config={"font": MONO, "font_size": 26})
        code.scale_to_fit_width(min(code.width, 10.5)).move_to(DOWN * 0.1)
        lines = code.code_lines
        with self.voiceover(file="s2_11", text="Here is the code.") as tracker:
            self.play(FadeOut(VGroup(row, lbl, rec, arrows, labels, calc)), run_time=0.5)
            self.play(FadeIn(code, shift=UP * 0.3), run_time=max(tracker.duration - 0.6, 0.6))

        hl = SurroundingRectangle(VGroup(lines[3], lines[5]), color=TARGET_COLOR, buff=0.08,
                                  corner_radius=0.06, stroke_width=3)
        with self.voiceover(file="s2_12", text="For every number up to n, we try every square that "
                            "fits.") as tracker:
            self.play(Create(hl), run_time=tracker.duration * 0.4)

        cost = MathTex(r"n \cdot \sqrt{n}", r"\;\approx\;", r"700{,}000 \text{ steps}",
                       r"\text{ for } n = 10^4", font_size=46)
        cost[0].set_color(ACCENT)
        cost.next_to(code, DOWN, buff=0.4)
        with self.voiceover(file="s2_13", text="That is n times the square root of n. For ten "
                            "thousand, about seven hundred thousand steps.") as tracker:
            self.play(code.animate.shift(UP * 0.5), hl.animate.shift(UP * 0.5), run_time=0.4)
            cost.next_to(code, DOWN, buff=0.4)
            self.play(Write(cost), run_time=max(tracker.duration * 0.6, 0.8))

        slow = Text("Python on LeetCode: about 1 to 2 seconds", font_size=32, color=ACCENT)\
            .next_to(cost, DOWN, buff=0.3)
        with self.voiceover(file="s2_14", text="In Python, most solutions like this take one to two "
                            "seconds on LeetCode.") as tracker:
            self.play(FadeIn(slow, shift=UP * 0.2), run_time=tracker.duration * 0.5)

        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
