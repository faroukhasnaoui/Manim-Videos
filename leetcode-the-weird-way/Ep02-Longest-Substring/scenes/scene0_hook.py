"""
Episode 2 - Longest Substring Without Repeating Characters | Scene 0: Hook

Render from the project root (Manim-Videos/):
    make scene EP=02 S=0          # quick preview, 480p
    make scene EP=02 S=0 Q=h      # final quality, 1080p60
"""
from manim import *
from manim_voiceover import VoiceoverScene

from style import *
from voice import RecordedVoice
from lss import *

S = "abcabcbb"


class Hook(VoiceoverScene):
    def construct(self):
        self.camera.background_color = BG
        self.set_speech_service(RecordedVoice())
        prev = prev_array(S)
        stairs = staircase(prev)

        # ---- 1. Title + the string -------------------------------------
        title = Text("Longest Substring", font_size=60, weight=BOLD)
        title2 = Text("Without Repeating Characters", font_size=40)
        subtitle = Text("LeetCode #3", font_size=28, color=MUTED)
        header = VGroup(title, title2, subtitle).arrange(DOWN, buff=0.2).to_edge(UP, buff=0.5)
        cells, indices = char_cells(S, size=0.9, font_size=44)
        row = VGroup(cells, indices).move_to(DOWN * 1.2)

        with self.voiceover(file="s0_01", text="Longest substring without repeating characters. "
                            "LeetCode number three.") as tracker:
            self.play(Write(title), FadeIn(title2, shift=UP * 0.2), FadeIn(subtitle),
                      run_time=tracker.duration * 0.45)
            self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.3) for c in cells],
                                  lag_ratio=0.12), FadeIn(indices),
                      run_time=tracker.duration * 0.45)

        # ---- 2. Everyone uses a sliding window --------------------------
        win = window_box(cells, 0, 2)
        with self.voiceover(file="s0_02", text="Everyone solves it with a sliding window,") as tracker:
            self.play(FadeOut(header, shift=UP), row.animate.move_to(UP * 1.6),
                      run_time=0.7)
            win = window_box(cells, 0, 2)
            self.play(Create(win), run_time=0.5)
            step = max((tracker.duration - 1.2) / 5, 0.2)
            for i, j in [(1, 3), (2, 4), (3, 5), (5, 6), (7, 7)]:
                self.play(Transform(win, window_box(cells, i, j)), run_time=step)

        # ---- 3. The line people memorise --------------------------------
        line = Text("left = max(left, last[ch] + 1)", font_size=40, font=MONO)
        line.move_to(DOWN * 0.6)
        mx = line[5:8]                      # "max"
        with self.voiceover(file="s0_03", text="and almost everyone memorises one line they do not "
                            "fully understand.") as tracker:
            self.play(FadeOut(win), run_time=0.3)
            self.play(Write(line), run_time=tracker.duration * 0.55)

        q = Text("?", font_size=72, color=TARGET_COLOR, weight=BOLD).next_to(mx, UP, buff=0.25)
        box = SurroundingRectangle(mx, color=TARGET_COLOR, buff=0.08, corner_radius=0.05)
        with self.voiceover(file="s0_04", text="Why is that max there?") as tracker:
            self.play(Create(box), mx.animate.set_color(TARGET_COLOR),
                      run_time=tracker.duration * 0.4)
            self.play(FadeIn(q, shift=DOWN * 0.2, scale=1.5), run_time=tracker.duration * 0.3)

        # ---- 4. The string becomes a picture ----------------------------
        board = Board(len(S), origin=[-2.6, -3.3, 0], ux=0.72, uy=0.5)
        axes = board.axes()
        diag = board.diagonal()
        dots = VGroup(*[board.dot(k, v, color=MUTED if v < 0 else NUM_COLOR)
                        for k, v in enumerate(prev)])
        with self.voiceover(file="s0_05", text="Today, we turn this string into a picture.") as tracker:
            self.play(FadeOut(VGroup(line, box, q)), run_time=0.4)
            self.play(VGroup(cells, indices).animate.scale(0.8).move_to(
                [board.p(3.5, 0)[0], 3.0, 0]), run_time=0.6)
            self.play(FadeIn(axes), run_time=0.5)
            self.play(LaggedStart(*[TransformFromCopy(cells[k][1], dots[k])
                                    for k in range(len(S))], lag_ratio=0.1),
                      run_time=max(tracker.duration - 1.5, 0.8))

        stair = board.stairs(stairs)
        gap = board.gap(2, stairs[2])
        with self.voiceover(file="s0_06", text="A staircase, a diagonal, and the gap between them "
                            "is the answer.") as tracker:
            self.play(Create(stair), run_time=tracker.duration * 0.25)
            self.play(Create(diag), run_time=tracker.duration * 0.25)
            self.play(GrowFromPoint(gap, board.p(2, stairs[2])), run_time=tracker.duration * 0.25)

        with self.voiceover(file="s0_07", text="Let's go.") as tracker:
            self.play(FadeOut(Group(*self.mobjects), shift=LEFT * 2), run_time=tracker.duration)
        self.wait(0.3)
