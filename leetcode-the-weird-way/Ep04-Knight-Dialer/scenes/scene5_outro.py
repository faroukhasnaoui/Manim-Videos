"""
Episode 4 - Knight Dialer | Scene 5: Verdict + outro

Render from the project root (Manim-Videos/):
    make scene EP=04 S=5          # quick preview, 480p
    make scene EP=04 S=5 Q=h      # final quality, 1080p60
"""
from manim import *
from manim_voiceover import VoiceoverScene

from style import *
from voice import RecordedVoice
from kd import *


class Outro(VoiceoverScene):
    def construct(self):
        self.camera.background_color = BG
        self.set_speech_service(RecordedVoice())
        header = section_header("5 · What the math gave us")

        ask = Text("Do you need this to pass LeetCode?", font_size=44, weight=BOLD).move_to(UP * 1.6)
        no = Text("No. The DP passes too, it is just slower.", font_size=34, color=MUTED).move_to(UP * 0.5)
        with self.voiceover(file="s5_01", text="Do you need this to pass LeetCode? Honestly, no. The usual way "
                            "passes too. It is just slower.") as tracker:
            self.play(FadeIn(header, shift=RIGHT * 0.3), Write(ask), run_time=tracker.duration * 0.4)
            self.play(FadeIn(no), run_time=tracker.duration * 0.25)

        c1 = VGroup(Text("DP", font_size=36, weight=BOLD), Text("gives the number", font_size=30, color=MUTED))
        c2 = VGroup(Text("Math", font_size=36, weight=BOLD, color=GOOD),
                    Text("tells you what it is", font_size=30))
        cards = VGroup()
        for c, col in ((c1, MUTED), (c2, GOOD)):
            c.arrange(DOWN, buff=0.25)
            cards.add(VGroup(RoundedRectangle(width=5.0, height=1.9, corner_radius=0.2, stroke_color=col,
                                              stroke_width=3, fill_color=CARD, fill_opacity=1), c))
            c.move_to(cards[-1][0])
        cards.arrange(RIGHT, buff=0.7).move_to(DOWN * 1.4)
        with self.voiceover(file="s5_02", text="But the usual way only gives you a number. The math tells you what "
                            "that number is.") as tracker:
            self.play(FadeIn(cards[0], shift=UP * 0.2), run_time=tracker.duration * 0.35)
            self.play(FadeIn(cards[1], shift=UP * 0.2), run_time=tracker.duration * 0.35)

        steps = VGroup(*[Text(s, font_size=36, color=c) for s, c in (
            ("a messy keypad", MUTED), ("an octagon", TARGET_COLOR), ("a 2 × 2 matrix", NUM_COLOR),
            ("the golden ratio", "#C77DFF"), ("Fibonacci", GOOD))]).arrange(DOWN, buff=0.55).move_to(DOWN * 0.2)
        arrows = VGroup(*[Arrow(a.get_bottom(), b.get_top(), buff=0.08, color=MUTED, stroke_width=3,
                                max_tip_length_to_length_ratio=0.35) for a, b in zip(steps, steps[1:])])
        with self.voiceover(file="s5_03", text="A messy keypad became an octagon, then a tiny matrix, then the golden "
                            "ratio, then Fibonacci.") as tracker:
            self.play(FadeOut(VGroup(ask, no, cards)), FadeIn(steps[0]), run_time=tracker.duration * 0.15)
            for k in range(4):
                self.play(GrowArrow(arrows[k]), FadeIn(steps[k + 1], shift=DOWN * 0.15),
                          run_time=tracker.duration * 0.18)

        uses = VGroup(Text("the same trick works on other networks", font_size=36, weight=BOLD),
                      Text("find the symmetry  →  shrink the matrix  →  jump ahead", font_size=30,
                           color=TARGET_COLOR)).arrange(DOWN, buff=0.5)
        with self.voiceover(file="s5_04", text="And the same trick works on other networks too. Find the symmetry, "
                            "shrink the matrix, and jump ahead.") as tracker:
            self.play(FadeOut(VGroup(steps, arrows)), FadeIn(uses[0]), run_time=tracker.duration * 0.3)
            self.play(Write(uses[1]), run_time=tracker.duration * 0.5)

        # ---- call to action ------------------------------------------------
        sub_box = RoundedRectangle(width=4.2, height=1.1, corner_radius=0.2, stroke_width=0,
                                   fill_color=ACCENT, fill_opacity=1)
        sub_text = Text("SUBSCRIBE", font_size=40, weight=BOLD).move_to(sub_box)
        subscribe = VGroup(sub_box, sub_text).move_to(UP * 1.2)
        with self.voiceover(file="s5_05", text="If you will never look at your phone the same way again, "
                            "subscribe.") as tracker:
            self.play(FadeOut(VGroup(uses, header), shift=UP * 0.3), run_time=0.5)
            self.play(FadeIn(subscribe, scale=0.7), run_time=tracker.duration * 0.3)
            # pulse: button turns white and grows, text turns red so it stays readable
            self.play(sub_box.animate.set_fill(WHITE).scale(1.1),
                      sub_text.animate.set_color(ACCENT).scale(1.1), run_time=tracker.duration * 0.15)
            self.play(sub_box.animate.set_fill(ACCENT).scale(1 / 1.1),
                      sub_text.animate.set_color(WHITE).scale(1 / 1.1), run_time=tracker.duration * 0.15)

        bubble_box = RoundedRectangle(width=7.4, height=1.5, corner_radius=0.3, stroke_color=MUTED,
                                      stroke_width=2, fill_color=CARD, fill_opacity=1)
        dl = bubble_box.get_corner(DL)
        tail = Polygon(dl + RIGHT * 0.6, dl + RIGHT * 1.2, dl + RIGHT * 0.4 + DOWN * 0.5, stroke_color=MUTED,
                       stroke_width=2, fill_color=CARD, fill_opacity=1)
        bubble_text = VGroup(Text("Next weird solution:", font_size=28, color=MUTED),
                             Text("LeetCode #???", font_size=34, color=TARGET_COLOR, font=MONO))\
            .arrange(DOWN, buff=0.15).move_to(bubble_box)
        bubble = VGroup(tail, bubble_box, bubble_text).move_to(DOWN * 1.3)
        with self.voiceover(file="s5_06", text="And tell me in the comments which problem you want to see solved the "
                            "weird way next.") as tracker:
            self.play(FadeIn(bubble, shift=UP * 0.3), run_time=tracker.duration * 0.35)
            self.play(Indicate(bubble_text[1], color=TARGET_COLOR, scale_factor=1.15),
                      run_time=tracker.duration * 0.3)

        end_card = VGroup(Text("Knight Dialer", font_size=64, weight=BOLD),
                          Text("Episode 4 · LeetCode, the weird way", font_size=30, color=MUTED))\
            .arrange(DOWN, buff=0.3)
        with self.voiceover(file="s5_07", text="See you in the next one.") as tracker:
            self.play(FadeOut(VGroup(subscribe, bubble)), run_time=0.5)
            self.play(FadeIn(end_card, scale=0.9), run_time=max(tracker.duration - 0.5, 0.6))
        self.wait(1.0)
        self.play(FadeOut(end_card), run_time=1.0)
