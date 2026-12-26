"""
Episode 4 - Knight Dialer | Scene 1: The problem

Render from the project root (Manim-Videos/):
    make scene EP=04 S=1          # quick preview, 480p
    make scene EP=04 S=1 Q=h      # final quality, 1080p60
"""
from manim import *
from manim_voiceover import VoiceoverScene

from style import *
from voice import RecordedVoice
from kd import *


class Problem(VoiceoverScene):
    def construct(self):
        self.camera.background_color = BG
        self.set_speech_service(RecordedVoice())
        header = section_header("1 · The problem")
        pad = Keypad(center=[-3.6, -0.4, 0], step=1.4)
        px = 0.6

        with self.voiceover(file="s1_01", text="Here is the problem.") as tracker:
            self.play(FadeIn(header, shift=RIGHT * 0.3), FadeIn(pad.group),
                      run_time=tracker.duration * 0.7)

        # ---- the L-shaped move ----------------------------------------------
        rule = panel_at(Text("two steps one way,\none step sideways", font_size=34, line_spacing=0.8), px, 1.8)
        a, b = pad.at(1), pad.at(8)
        corner = np.array([a[0], b[1], 0])
        ell = VMobject(color=TARGET_COLOR, stroke_width=7).set_points_as_corners([a, corner, b])
        ell.set_z_index(1)
        ring = Circle(radius=pad.r + 0.1, color=TARGET_COLOR, stroke_width=6).move_to(a).set_z_index(5)
        with self.voiceover(file="s1_02", text="A knight moves like in chess: two steps one way, one step "
                            "sideways.") as tracker:
            self.play(Create(ring), FadeIn(rule), run_time=tracker.duration * 0.3)
            self.play(Create(ell), MoveAlongPath(ring, ell), run_time=tracker.duration * 0.5)

        ell2 = VMobject(color=TARGET_COLOR, stroke_width=7).set_points_as_corners(
            [a, np.array([pad.at(6)[0], a[1], 0]), pad.at(6)]).set_z_index(1)
        with self.voiceover(file="s1_03", text="From one, it can jump to eight, or to six.") as tracker:
            self.play(ring.animate.move_to(a), run_time=tracker.duration * 0.2)
            self.play(Create(ell2), pad.keys[8][0].animate.set_stroke(TARGET_COLOR),
                      pad.keys[6][0].animate.set_stroke(TARGET_COLOR), run_time=tracker.duration * 0.5)

        dead = panel_at(Text("5 has no jumps", font_size=34, color=ACCENT), px, 0.4)
        with self.voiceover(file="s1_04", text="And from five, it cannot move at all.") as tracker:
            self.play(FadeOut(VGroup(ell, ell2)), ring.animate.move_to(pad.at(5)).set_color(ACCENT),
                      pad.keys[8][0].animate.set_stroke(MUTED), pad.keys[6][0].animate.set_stroke(MUTED),
                      run_time=tracker.duration * 0.45)
            self.play(FadeIn(dead), run_time=tracker.duration * 0.3)

        ask = VGroup(Text("Start on any key, jump n-1 times.", font_size=30),
                     Text("How many different numbers?", font_size=34, color=TARGET_COLOR, weight=BOLD))\
            .arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        panel_at(ask, px, 1.4)
        with self.voiceover(file="s1_05", text="Start on any key, and dial a number of length n. How many "
                            "different numbers can you get?") as tracker:
            self.play(FadeOut(VGroup(rule, dead, ring)), run_time=tracker.duration * 0.15)
            self.play(FadeIn(ask[0], shift=UP * 0.2), run_time=tracker.duration * 0.35)
            self.play(FadeIn(ask[1], shift=UP * 0.2), run_time=tracker.duration * 0.3)

        n1 = panel_at(MathTex("n = 1", r"\;\to\;", "10", font_size=52), px, -0.3)
        n1[2].set_color(TARGET_COLOR)
        with self.voiceover(file="s1_06", text="Length one: just the ten digits.") as tracker:
            self.play(LaggedStart(*[pad.keys[d][0].animate.set_stroke(TARGET_COLOR)
                                    for d in range(10)], lag_ratio=0.1),
                      Write(n1), run_time=tracker.duration * 0.8)

        n2 = panel_at(MathTex("n = 2", r"\;\to\;", "20", font_size=52), px, -1.3)
        n2[2].set_color(TARGET_COLOR)
        edges = pad.make_edges()
        with self.voiceover(file="s1_07", text="Length two: twenty. One for every possible "
                            "jump.") as tracker:
            self.play(*[pad.keys[d][0].animate.set_stroke(MUTED) for d in range(10)],
                      LaggedStart(*[Create(e) for e in edges], lag_ratio=0.1),
                      run_time=tracker.duration * 0.6)
            self.play(Write(n2), run_time=tracker.duration * 0.3)

        lim = panel_at(MathTex(r"n \le 5000, \quad \text{answer} \bmod 10^9 + 7", font_size=40,
                               color=MUTED), px, -2.5)
        with self.voiceover(file="s1_08", text="And n goes up to five thousand, so we keep the answer "
                            "modulo a big prime.") as tracker:
            self.play(FadeIn(lim), run_time=tracker.duration * 0.5)
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.6)
