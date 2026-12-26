"""
Episode 3 - Perfect Squares | Scene 0: Hook

Render from the project root (Manim-Videos/):
    make scene EP=03 S=0          # quick preview, 480p
    make scene EP=03 S=0 Q=h      # final quality, 1080p60
"""
from manim import *
from manim_voiceover import VoiceoverScene

from style import *
from voice import RecordedVoice
from ps import *


class Hook(VoiceoverScene):
    def construct(self):
        self.camera.background_color = BG
        self.set_speech_service(RecordedVoice())

        # ---- title -----------------------------------------------------
        title = Text("Perfect Squares", font_size=64, weight=BOLD)
        subtitle = Text("LeetCode #279", font_size=30, color=MUTED)
        header = VGroup(title, subtitle).arrange(DOWN, buff=0.25).to_edge(UP, buff=0.6)
        tiles = tiles_row([2, 2, 2], unit=0.45).next_to(header, DOWN, buff=0.9)
        eq = MathTex("= 12", font_size=56).next_to(tiles, RIGHT, buff=0.35)\
            .align_to(tiles[1], DOWN).shift(UP * 0.1)
        with self.voiceover(file="s0_01", text="Perfect Squares. LeetCode number two seventy-nine.") as tracker:
            self.play(Write(title), FadeIn(subtitle), run_time=tracker.duration * 0.45)
            self.play(LaggedStart(*[FadeIn(t, scale=0.6) for t in tiles], lag_ratio=0.2),
                      FadeIn(eq), run_time=tracker.duration * 0.45)

        # ---- the usual table: thousands of cells ------------------------
        cells = VGroup(*[Square(side_length=0.16, stroke_width=0.5, stroke_color=BG,
                                fill_color="#21262D", fill_opacity=1) for _ in range(40 * 22)])
        cells.arrange_in_grid(rows=22, cols=40, buff=0.02).move_to(DOWN * 0.4)
        ans = dp_answers(len(cells))
        with self.voiceover(file="s0_02", text="The usual solution fills a table with thousands "
                            "of cells.") as tracker:
            self.play(FadeOut(VGroup(tiles, eq)), header.animate.scale(0.6).to_corner(UL, buff=0.45),
                      FadeIn(cells), run_time=0.6)
            self.play(LaggedStart(*[c.animate.set_fill(ANS_COLOR[ans[k + 1]])
                                    for k, c in enumerate(cells)], lag_ratio=0.004),
                      run_time=max(tracker.duration - 0.8, 1.0))

        # ---- my result -------------------------------------------------

        ms = VGroup(Text("1", font_size=96, weight=BOLD), Text("ms", font_size=40, color=MUTED))\
            .arrange(RIGHT, buff=0.15, aligned_edge=DOWN)
        beats = VGroup(Text("beats", font_size=32, color=MUTED),
                       Text("98.02%", font_size=56, weight=BOLD, color=GOOD))\
            .arrange(RIGHT, buff=0.2, aligned_edge=DOWN)
        res = VGroup(ms, beats).arrange(RIGHT, buff=0.8)
        # the card is sized from its content, so the text always fits inside
        card = RoundedRectangle(width=res.width + 1.2, height=res.height + 1.2, corner_radius=0.25,
                                stroke_color=GOOD, stroke_width=3, fill_color="#161B22",
                                fill_opacity=1)
        res.move_to(card)
        result = VGroup(card, res).move_to(DOWN * 0.4)
        with self.voiceover(file="s0_03", text="Mine runs in one millisecond, and beats ninety-eight "
                            "percent of submissions.") as tracker:
            self.play(cells.animate.set_opacity(0.15), FadeIn(card, scale=0.9),
                      run_time=tracker.duration * 0.25)
            self.play(FadeIn(ms, shift=UP * 0.2), run_time=tracker.duration * 0.25)
            self.play(FadeIn(beats, shift=UP * 0.2), run_time=tracker.duration * 0.25)

        year = Text("1770", font_size=110, weight=BOLD, color=TARGET_COLOR).move_to(DOWN * 0.3)
        who = Text("a theorem from", font_size=34, color=MUTED).next_to(year, UP, buff=0.3)
        with self.voiceover(file="s0_04", text="The trick is a theorem from 1770.") as tracker:
            self.play(FadeOut(VGroup(cells, result)), run_time=0.5)
            self.play(FadeIn(who), Write(year), run_time=max(tracker.duration - 0.6, 0.6))

        never = MathTex(r"\text{answer} \le 4", font_size=110, color=TARGET_COLOR).move_to(DOWN * 0.3)
        with self.voiceover(file="s0_05", text="It says the answer is never bigger than four.") as tracker:
            self.play(FadeOut(who), ReplacementTransform(year, never), run_time=tracker.duration * 0.5)
            self.play(Indicate(never, color=WHITE, scale_factor=1.08), run_time=tracker.duration * 0.35)

        legendre = MathTex(r"4", r"\iff", r"n = 4^a\,(8b+7)", font_size=72)
        legendre[0].set_color(ACCENT)
        legendre[2].set_color(ACCENT)
        legendre.next_to(never, DOWN, buff=0.8)
        with self.voiceover(file="s0_06", text="And a second theorem tells us exactly when it is "
                            "four.") as tracker:
            self.play(never.animate.shift(UP * 0.9), run_time=0.4)
            legendre.next_to(never.copy().shift(UP * 0), DOWN, buff=0.8)
            self.play(Write(legendre), run_time=max(tracker.duration * 0.7, 1.0))

        with self.voiceover(file="s0_07", text="Let's go.") as tracker:
            self.play(FadeOut(Group(*self.mobjects), shift=LEFT * 2), run_time=tracker.duration)
        self.wait(0.3)
