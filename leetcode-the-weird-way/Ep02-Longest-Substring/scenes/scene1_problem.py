"""
Episode 2 - Longest Substring Without Repeating Characters | Scene 1: The problem

Render from the project root (Manim-Videos/):
    make scene EP=02 S=1          # quick preview, 480p
    make scene EP=02 S=1 Q=h      # final quality, 1080p60
"""
from manim import *
from manim_voiceover import VoiceoverScene

from style import *
from voice import RecordedVoice
from lss import *

S = "abcabcbb"


class Problem(VoiceoverScene):
    def construct(self):
        self.camera.background_color = BG
        self.set_speech_service(RecordedVoice())

        header = section_header("1 · The problem")
        statement = VGroup(
            Text("Given a string s,", font_size=36),
            Text("find the length of the longest substring", font_size=36),
            Text("without repeating characters.", font_size=36),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18).move_to(UP * 1.2)
        statement[1][-9:].set_color(TARGET_COLOR)          # "substring"
        statement[2][:7].set_color(ACCENT)                 # "without"

        with self.voiceover(file="s1_01", text="Here is the problem.") as tracker:
            self.play(FadeIn(header, shift=RIGHT * 0.3), run_time=tracker.duration * 0.6)

        with self.voiceover(file="s1_02", text="You are given a string s.") as tracker:
            self.play(FadeIn(statement[0], shift=UP * 0.2), run_time=tracker.duration * 0.6)

        with self.voiceover(file="s1_03", text="Find the length of the longest substring that has "
                            "no repeated characters.") as tracker:
            self.play(FadeIn(statement[1], shift=UP * 0.2), run_time=tracker.duration * 0.4)
            self.play(FadeIn(statement[2], shift=UP * 0.2), run_time=tracker.duration * 0.4)

        # ---- Example 1 -------------------------------------------------
        cells, indices = char_cells(S, size=1.0, font_size=48)
        row = VGroup(cells, indices).move_to(DOWN * 1.4)
        s_label = Text('s = "abcabcbb"', font_size=30, font=MONO, color=MUTED)\
            .next_to(row, UP, buff=1.0)

        with self.voiceover(file="s1_04", text="Take a, b, c, a, b, c, b, b.") as tracker:
            self.play(statement.animate.scale(0.75).to_edge(UP, buff=1.0), run_time=0.6)
            self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.3) for c in cells], lag_ratio=0.12),
                      FadeIn(indices), FadeIn(s_label), run_time=max(tracker.duration - 0.8, 0.8))

        win = window_box(cells, 0, 2)
        length = Text("length 3", font_size=30, color=GOOD).next_to(win, DOWN, buff=0.6)
        check = Text("✓", font_size=40, color=GOOD).next_to(length, RIGHT, buff=0.2)
        with self.voiceover(file="s1_05", text="a, b, c has no repeats. Length three.") as tracker:
            self.play(Create(win), run_time=tracker.duration * 0.35)
            self.play(FadeIn(length), FadeIn(check, scale=1.5), run_time=tracker.duration * 0.35)

        bad = window_box(cells, 0, 3, color=ACCENT)
        arc = twin_arc(cells, 0, 3, color=ACCENT, width=5)
        twice = Text("a appears twice", font_size=30, color=ACCENT).move_to(length)
        cross = Text("✗", font_size=40, color=ACCENT).next_to(twice, RIGHT, buff=0.2)
        with self.voiceover(file="s1_06", text="But if we stretch it to a, b, c, a, the letter a "
                            "appears twice. Not allowed.") as tracker:
            self.play(Transform(win, bad), FadeOut(length), FadeOut(check),
                      run_time=tracker.duration * 0.3)
            self.play(Create(arc), cells[0][1].animate.set_color(ACCENT),
                      cells[3][1].animate.set_color(ACCENT), run_time=tracker.duration * 0.3)
            self.play(FadeIn(twice), FadeIn(cross, scale=1.5), run_time=tracker.duration * 0.25)

        answer = MathTex(r"\text{answer} = 3", font_size=56, color=TARGET_COLOR)\
            .next_to(row, DOWN, buff=0.6)
        others = VGroup(window_box(cells, 1, 3), window_box(cells, 2, 4))
        with self.voiceover(file="s1_07", text="The longest we can get is three, so the answer "
                            "is three.") as tracker:
            self.play(FadeOut(VGroup(arc, twice, cross)),
                      cells[0][1].animate.set_color(NUM_COLOR),
                      cells[3][1].animate.set_color(NUM_COLOR),
                      Transform(win, window_box(cells, 0, 2)), run_time=tracker.duration * 0.25)
            for o in others:
                self.play(Transform(win, o), run_time=tracker.duration * 0.15)
            self.play(Write(answer), run_time=tracker.duration * 0.3)

        # ---- Example 2: substring vs subsequence -----------------------
        trap = Text("A substring is contiguous.", font_size=36, weight=BOLD)\
            .move_to(UP * 1.6)
        with self.voiceover(file="s1_08", text="One trap: a substring must be contiguous.") as tracker:
            self.play(FadeOut(VGroup(statement, row, s_label, win, answer)), run_time=0.5)
            self.play(Write(trap), run_time=tracker.duration * 0.5)

        S2 = "pwwkew"
        cells2, idx2 = char_cells(S2, size=1.0, font_size=48)
        row2 = VGroup(cells2, idx2).move_to(DOWN * 0.1)
        win2 = window_box(cells2, 2, 4)
        good = Text('"wke"  length 3  ✓', font_size=30, color=GOOD).next_to(row2, DOWN, buff=0.5)
        with self.voiceover(file="s1_09", text="In p, w, w, k, e, w, the answer is w, k, e, of "
                            "length three.") as tracker:
            self.play(FadeIn(row2, shift=UP * 0.2), run_time=tracker.duration * 0.35)
            self.play(Create(win2), FadeIn(good), run_time=tracker.duration * 0.4)

        picks = [0, 2, 3, 4]
        marks = VGroup(*[SurroundingRectangle(cells2[k], color=ACCENT, buff=0.04,
                                              stroke_width=4) for k in picks])
        gap_mark = Cross(cells2[1], stroke_color=MUTED, stroke_width=4).scale(0.6)
        sub = Text('"pwke" skips a letter: subsequence, not substring  ✗', font_size=28,
                   color=ACCENT).next_to(good, DOWN, buff=0.35)
        with self.voiceover(file="s1_10", text="p, w, k, e skips a letter, so it is a subsequence, "
                            "not a substring.") as tracker:
            self.play(FadeOut(win2), LaggedStart(*[Create(m) for m in marks], lag_ratio=0.2),
                      run_time=tracker.duration * 0.4)
            self.play(Create(gap_mark), FadeIn(sub), run_time=tracker.duration * 0.35)

        limits = VGroup(
            MathTex(r"0 \le |s| \le 5 \times 10^4", font_size=48),
            Text("letters, digits, symbols, spaces", font_size=30, color=MUTED),
        ).arrange(DOWN, buff=0.3).move_to(DOWN * 0.3)
        with self.voiceover(file="s1_11", text="The string can be up to fifty thousand characters "
                            "long: letters, digits, symbols and spaces.") as tracker:
            self.play(FadeOut(VGroup(row2, marks, gap_mark, good, sub, trap)), run_time=0.5)
            self.play(Write(limits[0]), run_time=tracker.duration * 0.35)
            self.play(FadeIn(limits[1], shift=UP * 0.2), run_time=tracker.duration * 0.3)

        self.play(FadeOut(Group(*self.mobjects)), run_time=0.6)
