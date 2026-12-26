"""
Episode 4 - Knight Dialer | Scene 0: Hook

Render from the project root (Manim-Videos/):
    make scene EP=04 S=0          # quick preview, 480p
    make scene EP=04 S=0 Q=h      # final quality, 1080p60
"""
from manim import *
from manim_voiceover import VoiceoverScene

from style import *
from voice import RecordedVoice
from kd import *


class Hook(VoiceoverScene):
    def construct(self):
        self.camera.background_color = BG
        self.set_speech_service(RecordedVoice())

        pad = Keypad(center=[-3.6, -0.2, 0], step=1.45)
        title = Text("Knight Dialer", font_size=60, weight=BOLD)
        sub = Text("LeetCode #935", font_size=30, color=MUTED)
        head = VGroup(title, sub).arrange(DOWN, buff=0.25).move_to([3.0, 1.6, 0])
        with self.voiceover(file="s0_01", text="Knight Dialer. LeetCode number nine "
                            "thirty-five.") as tracker:
            self.play(LaggedStart(*[FadeIn(pad.keys[d], scale=0.6) for d in range(10)],
                                  lag_ratio=0.08),
                      Write(title), FadeIn(sub), run_time=tracker.duration * 0.8)

        # ---- the knight hops --------------------------------------------
        path = [1, 6, 7, 2, 9, 4]
        ring = Circle(radius=pad.r + 0.1, color=TARGET_COLOR, stroke_width=6).move_to(pad.at(1))
        ring.set_z_index(5)
        dialed = VGroup(*[Text(str(d), font_size=54, weight=BOLD, color=TARGET_COLOR)
                          for d in path]).arrange(RIGHT, buff=0.22).move_to([3.0, -0.6, 0])
        with self.voiceover(file="s0_02", text="A chess knight hops around a phone keypad. How many "
                            "numbers can it dial?") as tracker:
            self.play(Create(ring), FadeIn(dialed[0]), run_time=tracker.duration * 0.12)
            for k in range(1, len(path)):
                self.play(ring.animate(path_arc=0.6).move_to(pad.at(path[k])),
                          FadeIn(dialed[k], shift=UP * 0.2), run_time=tracker.duration * 0.15)

        # ---- the counts ---------------------------------------------------
        T = totals(6)
        rows = VGroup(*[VGroup(Text(f"length {n}", font_size=28, color=MUTED),
                               Text(str(T[n - 1]), font_size=40, weight=BOLD))
                        for n in range(1, 7)])
        for k, r in enumerate(rows):
            y = 1.0 - 0.72 * k
            r[0].move_to([0, y, 0]).align_to([1.2, 0, 0], LEFT)
            r[1].move_to([0, y, 0]).align_to([4.6, 0, 0], RIGHT)
        with self.voiceover(file="s0_03", text="The usual solution counts them one hop at a "
                            "time.") as tracker:
            self.play(FadeOut(dialed), FadeOut(ring), head.animate.scale(0.6).move_to([3.0, 2.8, 0]),
                      run_time=tracker.duration * 0.25)
            self.play(LaggedStart(*[FadeIn(r, shift=DOWN * 0.15) for r in rows], lag_ratio=0.35),
                      run_time=tracker.duration * 0.65)

        # ---- the hidden Fibonacci numbers ----------------------------------
        facts = VGroup()
        for n, p, f in [(2, 4, 5), (4, 8, 13), (6, 16, 34)]:
            m = MathTex("=", str(p), r"\times", str(f), font_size=48)
            m[3].set_color(TARGET_COLOR)
            m.next_to(rows[n - 1][1], RIGHT, buff=0.25)
            facts.add(m)
        with self.voiceover(file="s0_04", text="But look inside. Twenty is four times five. One hundred "
                            "four is eight times thirteen. Five hundred forty-four is sixteen times "
                            "thirty-four.") as tracker:
            self.play(*[rows[k].animate.set_opacity(0.25) for k in (0, 2, 4)],
                      run_time=tracker.duration * 0.1)
            for m in facts:
                self.play(Write(m), run_time=tracker.duration * 0.25)

        fib = VGroup(*[Text(str(v), font_size=44, weight=BOLD,
                            color=TARGET_COLOR if v in (5, 13, 34) else MUTED)
                       for v in (1, 1, 2, 3, 5, 8, 13, 21, 34)]).arrange(RIGHT, buff=0.42)
        fib.move_to(UP * 0.4)
        name = Text("Fibonacci numbers", font_size=40, color=TARGET_COLOR).next_to(fib, DOWN, buff=0.6)
        with self.voiceover(file="s0_05", text="Five, thirteen, thirty-four. Those are Fibonacci "
                            "numbers.") as tracker:
            self.play(FadeOut(VGroup(rows, head, pad.group)),
                      *[ReplacementTransform(m[3], fib[i]) for m, i in zip(facts, (4, 6, 8))],
                      *[FadeOut(m[:3]) for m in facts], run_time=tracker.duration * 0.4)
            self.play(FadeIn(VGroup(*[fib[i] for i in (0, 1, 2, 3, 5, 7)])), FadeIn(name),
                      run_time=tracker.duration * 0.35)

        result = result_card().move_to(DOWN * 1.9)
        with self.voiceover(file="s0_06", text="Use them, and the code runs in one millisecond. It beats "
                            "ninety-nine point eight percent of submissions.") as tracker:
            self.play(VGroup(fib, name).animate.shift(UP * 1.4), FadeIn(result[0], scale=0.9),
                      run_time=tracker.duration * 0.2)
            self.play(FadeIn(result[1][0], shift=UP * 0.2), run_time=tracker.duration * 0.25)
            self.play(FadeIn(result[1][1], shift=UP * 0.2), run_time=tracker.duration * 0.25)

        ask = Text("Why is Fibonacci inside your phone?", font_size=44, weight=BOLD).move_to(DOWN * 2.2)
        with self.voiceover(file="s0_07", text="So, why is Fibonacci hiding inside your "
                            "phone?") as tracker:
            self.play(FadeOut(result), run_time=tracker.duration * 0.15)
            self.play(Write(ask), run_time=tracker.duration * 0.6)

        with self.voiceover(file="s0_08", text="Let's go.") as tracker:
            self.play(FadeOut(VGroup(fib, name, ask), shift=LEFT * 2), run_time=tracker.duration)
        self.wait(0.3)
