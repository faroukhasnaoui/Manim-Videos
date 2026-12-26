"""
Episode 3 - Perfect Squares | Scene 1: The problem

Render from the project root (Manim-Videos/):
    make scene EP=03 S=1          # quick preview, 480p
    make scene EP=03 S=1 Q=h      # final quality, 1080p60
"""
from manim import *
from manim_voiceover import VoiceoverScene

from style import *
from voice import RecordedVoice
from ps import *


class Problem(VoiceoverScene):
    def construct(self):
        self.camera.background_color = BG
        self.set_speech_service(RecordedVoice())

        header = section_header("1 · The problem")
        statement = VGroup(
            Text("Given a number n, return the fewest", font_size=36),
            Text("perfect squares that add up to n.", font_size=36),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18).move_to(UP * 1.6)
        statement[1][:14].set_color(TARGET_COLOR)       # "perfectsquares"

        with self.voiceover(file="s1_01", text="Here is the problem.") as tracker:
            self.play(FadeIn(header, shift=RIGHT * 0.3), run_time=tracker.duration * 0.6)

        with self.voiceover(file="s1_02", text="Given a number n, return the fewest perfect squares "
                            "that add up to n.") as tracker:
            self.play(FadeIn(statement[0], shift=UP * 0.2), run_time=tracker.duration * 0.4)
            self.play(FadeIn(statement[1], shift=UP * 0.2), run_time=tracker.duration * 0.4)

        sq = VGroup(*[square_tile(k, unit=0.38) for k in (1, 2, 3, 4)])
        sq.arrange(RIGHT, buff=0.6, aligned_edge=DOWN).move_to(DOWN * 0.9)
        dots = MathTex(r"\dots", font_size=60).next_to(sq, RIGHT, buff=0.5).align_to(sq, DOWN)
        names = VGroup(*[MathTex(f"{k}^2", font_size=34, color=MUTED).next_to(s, DOWN, buff=0.2)
                         for k, s in zip((1, 2, 3, 4), sq)])
        with self.voiceover(file="s1_03", text="Perfect squares are one, four, nine, sixteen, and "
                            "so on.") as tracker:
            self.play(LaggedStart(*[GrowFromEdge(s, DOWN) for s in sq], lag_ratio=0.35),
                      LaggedStart(*[FadeIn(nm) for nm in names], lag_ratio=0.35),
                      run_time=tracker.duration * 0.75)
            self.play(FadeIn(dots), run_time=tracker.duration * 0.15)

        # ---- n = 12 ----------------------------------------------------
        n12 = MathTex("n = 12", font_size=64).move_to(UP * 1.9)
        unit = 0.42
        greedy = tiles_row([3, 1, 1, 1], unit=unit, colors=[TARGET_COLOR] + [NUM_COLOR] * 3)
        greedy.move_to(DOWN * 0.2)
        with self.voiceover(file="s1_04", text="Take twelve.") as tracker:
            self.play(FadeOut(VGroup(statement, sq, names, dots)), run_time=0.4)
            self.play(Write(n12), run_time=max(tracker.duration - 0.5, 0.5))

        g_lbl = Text("9 + 1 + 1 + 1  →  4 squares", font_size=32, color=MUTED)\
            .next_to(greedy, DOWN, buff=0.5)
        with self.voiceover(file="s1_05", text="Twelve is nine plus one plus one plus one. That is "
                            "four squares.") as tracker:
            self.play(LaggedStart(*[FadeIn(p, shift=DOWN * 0.3) for p in greedy], lag_ratio=0.2),
                      run_time=tracker.duration * 0.55)
            self.play(FadeIn(g_lbl), run_time=tracker.duration * 0.25)

        better = tiles_row([2, 2, 2], unit=unit, colors=[GOOD] * 3).move_to(DOWN * 0.2)
        b_lbl = Text("4 + 4 + 4  →  3 squares", font_size=32, color=GOOD)\
            .next_to(better, DOWN, buff=0.5)
        with self.voiceover(file="s1_06", text="But four plus four plus four is only three "
                            "squares.") as tracker:
            self.play(VGroup(greedy, g_lbl).animate.scale(0.6).to_edge(LEFT, buff=0.8).shift(UP * 0.2),
                      run_time=0.5)
            better.to_edge(RIGHT, buff=1.2)
            b_lbl.next_to(better, DOWN, buff=0.5)
            self.play(LaggedStart(*[FadeIn(p, shift=DOWN * 0.3) for p in better], lag_ratio=0.2),
                      run_time=tracker.duration * 0.45)
            self.play(FadeIn(b_lbl), run_time=tracker.duration * 0.2)

        cross = Cross(VGroup(greedy, g_lbl), stroke_color=ACCENT, stroke_width=5).scale(0.9)
        greedy_txt = Text("biggest square first (greedy) fails", font_size=30, color=ACCENT)\
            .move_to(DOWN * 2.6)
        ans = MathTex(r"\text{answer}(12) = 3", font_size=52, color=TARGET_COLOR)\
            .next_to(n12, DOWN, buff=0.35)
        with self.voiceover(file="s1_07", text="So the answer for twelve is three. Taking the biggest "
                            "square first does not work.") as tracker:
            self.play(Write(ans), run_time=tracker.duration * 0.35)
            self.play(Create(cross), FadeIn(greedy_txt), run_time=tracker.duration * 0.4)

        n13 = MathTex("n = 13", font_size=64).move_to(n12)
        t13 = tiles_row([3, 2], unit=unit, colors=[GOOD, GOOD]).move_to(DOWN * 0.2)
        l13 = Text("9 + 4  →  2 squares", font_size=32, color=GOOD).next_to(t13, DOWN, buff=0.5)
        with self.voiceover(file="s1_08", text="Thirteen is nine plus four. Two squares.") as tracker:
            self.play(FadeOut(VGroup(greedy, g_lbl, better, b_lbl, cross, greedy_txt, ans)),
                      ReplacementTransform(n12, n13), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(p, shift=DOWN * 0.3) for p in t13], lag_ratio=0.25),
                      FadeIn(l13), run_time=max(tracker.duration - 0.6, 0.6))

        limit = MathTex(r"1 \le n \le 10^4", font_size=60).move_to(DOWN * 0.3)
        with self.voiceover(file="s1_09", text="And n can be as big as ten thousand.") as tracker:
            self.play(FadeOut(VGroup(n13, t13, l13)), run_time=0.4)
            self.play(Write(limit), run_time=max(tracker.duration * 0.6, 0.6))

        self.play(FadeOut(Group(*self.mobjects)), run_time=0.6)
