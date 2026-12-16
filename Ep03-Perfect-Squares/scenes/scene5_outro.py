"""
Episode 3 - Perfect Squares | Scene 5: Verdict + outro

Render from the project root (Manim-Videos/):
    make scene EP=03 S=5          # quick preview, 480p
    make scene EP=03 S=5 Q=h      # final quality, 1080p60
"""
from manim import *
from manim_voiceover import VoiceoverScene

from style import *
from voice import RecordedVoice
from ps import *


def card(title, width=5.2, height=3.0, color=MUTED):
    box = RoundedRectangle(width=width, height=height, corner_radius=0.2,
                           stroke_color=color, stroke_width=2,
                           fill_color="#161B22", fill_opacity=1)
    t = Text(title, font_size=32, weight=BOLD)
    if t.width > width - 0.5:
        t.scale_to_fit_width(width - 0.5)
    t.move_to(box.get_top() + DOWN * 0.45)
    return VGroup(box, t)


class Outro(VoiceoverScene):
    def construct(self):
        self.camera.background_color = BG
        self.set_speech_service(RecordedVoice())

        header = section_header("5 · What the math gave us")

        # ================================================================
        # Part A - verdict
        # ================================================================
        left = card("Dynamic programming")
        right = card("Number theory", color=GOOD)
        cards = VGroup(left, right).arrange(RIGHT, buff=1.0).move_to(UP * 0.6)
        left.add(VGroup(MathTex(r"O(n\sqrt{n})", font_size=54, color=ACCENT),
                        Text("~1–2 s", font_size=28, color=MUTED)).arrange(DOWN, buff=0.2)
                 .move_to(left[0].get_center() + DOWN * 0.35))
        right.add(VGroup(MathTex(r"O(\sqrt{n})", font_size=54, color=GOOD),
                         Text("1 ms", font_size=28, color=GOOD)).arrange(DOWN, buff=0.2)
                  .move_to(right[0].get_center() + DOWN * 0.35))
        question = Text("Did the math win this time?", font_size=38, color=TARGET_COLOR)\
            .next_to(cards, DOWN, buff=0.6)
        with self.voiceover(file="s5_01", text="So, did the math win this time?") as tracker:
            self.play(FadeIn(header, shift=RIGHT * 0.3), run_time=0.4)
            self.play(FadeIn(left, shift=RIGHT * 0.3), FadeIn(right, shift=LEFT * 0.3),
                      run_time=tracker.duration * 0.4)
            self.play(FadeIn(question), run_time=tracker.duration * 0.3)

        yes = Text("Yes.", font_size=56, color=GOOD, weight=BOLD).move_to(question)
        dp_note = Text("solves every number up to n\njust to answer one", font_size=26, color=MUTED,
                       line_spacing=0.8)\
            .next_to(cards, DOWN, buff=1.5)
        with self.voiceover(file="s5_02", text="Yes. Dynamic programming solves every number up to n, "
                            "just to answer one.") as tracker:
            self.play(ReplacementTransform(question, yes), right[0].animate.set_stroke(GOOD, 4),
                      run_time=tracker.duration * 0.3)
            dp_note.next_to(left, DOWN, buff=1.2)
            # highlight with the border only: the text inside stays readable
            self.play(FadeIn(dp_note), left[0].animate.set_stroke(ACCENT, width=5),
                      run_time=tracker.duration * 0.4)

        math_note = Text("asks four quick questions\nabout n itself", font_size=26, color=GOOD,
                         line_spacing=0.8)\
            .next_to(right, DOWN, buff=1.2)
        with self.voiceover(file="s5_03", text="The math asks four quick questions about n "
                            "itself.") as tracker:
            self.play(FadeIn(math_note), left[0].animate.set_stroke(MUTED, width=2),
                      right[0].animate.set_stroke(GOOD, width=6), run_time=tracker.duration * 0.6)

        thms = VGroup(
            VGroup(Text("Lagrange, 1770", font_size=32, color=TARGET_COLOR, weight=BOLD),
                   Text("every number is a sum of 4 squares", font_size=26)),
            VGroup(Text("Legendre, 1797", font_size=32, color=ACCENT, weight=BOLD),
                   MathTex(r"\text{needs 4} \iff n = 4^a(8b+7)", font_size=36)),
        )
        for t in thms:
            t.arrange(DOWN, buff=0.15)
        thms.arrange(RIGHT, buff=1.2).move_to(DOWN * 0.2)
        old = Text("more than 200 years old", font_size=30, color=MUTED).next_to(thms, UP, buff=0.6)
        with self.voiceover(file="s5_04", text="And it rests on two theorems that are more than two "
                            "hundred years old: Lagrange's four squares and Legendre's three "
                            "squares.") as tracker:
            self.play(FadeOut(VGroup(cards, yes, dp_note, math_note)), run_time=0.5)
            self.play(FadeIn(old), run_time=tracker.duration * 0.2)
            self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.2) for t in thms], lag_ratio=0.4),
                      run_time=tracker.duration * 0.5)

        # ================================================================
        # Part B - the cousin: cubes (Waring's problem)
        # ================================================================
        cousin = Text("A cousin: cubes", font_size=34, weight=BOLD, color=TARGET_COLOR)\
            .next_to(header, DOWN, aligned_edge=LEFT, buff=0.4)
        nine = MathTex(r"n = a^3 + b^3 + \dots", r"\quad(\le 9 \text{ cubes})", font_size=50)
        nine[1].set_color(TARGET_COLOR)
        nine.move_to(UP * 1.2)
        with self.voiceover(file="s5_05", text="Here is a fun cousin. Every number is also a sum of "
                            "at most nine cubes.") as tracker:
            self.play(FadeOut(VGroup(thms, old)), FadeIn(cousin, shift=DOWN * 0.2), run_time=0.5)
            self.play(Write(nine), run_time=max(tracker.duration * 0.6, 0.8))

        e23 = MathTex(r"23 = 8 + 8 + 1 + 1 + 1 + 1 + 1 + 1 + 1", font_size=46)
        e239 = MathTex(r"239 = 64 + 64 + 27 + 27 + 27 + 27 + 1 + 1 + 1", font_size=46)
        ex = VGroup(e23, e239).arrange(DOWN, buff=0.4).move_to(DOWN * 0.6)
        only = Text("the only two numbers that need all nine", font_size=28, color=MUTED)\
            .next_to(ex, DOWN, buff=0.45)
        with self.voiceover(file="s5_06", text="And only two numbers need all nine: twenty-three and "
                            "two hundred thirty-nine.") as tracker:
            self.play(FadeIn(e23, shift=UP * 0.2), run_time=tracker.duration * 0.3)
            self.play(FadeIn(e239, shift=UP * 0.2), run_time=tracker.duration * 0.3)
            self.play(FadeIn(only), run_time=tracker.duration * 0.2)

        waring = Text("Waring's problem: still being researched today", font_size=32,
                      color=NUM_COLOR).move_to(DOWN * 3.0)
        with self.voiceover(file="s5_07", text="This is called Waring's problem, and mathematicians are "
                            "still working on it today.") as tracker:
            self.play(FadeIn(waring, shift=UP * 0.2), run_time=tracker.duration * 0.5)

        # ================================================================
        # Part C - call to action
        # ================================================================
        sub_box = RoundedRectangle(width=4.2, height=1.1, corner_radius=0.2,
                                   stroke_width=0, fill_color=ACCENT, fill_opacity=1)
        sub_text = Text("SUBSCRIBE", font_size=40, weight=BOLD).move_to(sub_box)
        subscribe = VGroup(sub_box, sub_text).move_to(UP * 1.2)
        with self.voiceover(file="s5_08", text="If you liked seeing two hundred years of math run in "
                            "one millisecond, subscribe.") as tracker:
            self.play(FadeOut(VGroup(cousin, nine, ex, only, waring, header), shift=UP * 0.3),
                      run_time=0.6)
            self.play(FadeIn(subscribe, scale=0.7), run_time=tracker.duration * 0.3)
            # pulse: button turns white and grows, text turns red so it stays readable
            self.play(sub_box.animate.set_fill(WHITE).scale(1.1),
                      sub_text.animate.set_color(ACCENT).scale(1.1),
                      run_time=tracker.duration * 0.15)
            self.play(sub_box.animate.set_fill(ACCENT).scale(1 / 1.1),
                      sub_text.animate.set_color(WHITE).scale(1 / 1.1),
                      run_time=tracker.duration * 0.15)

        bubble_box = RoundedRectangle(width=7.4, height=1.5, corner_radius=0.3,
                                      stroke_color=MUTED, stroke_width=2,
                                      fill_color="#161B22", fill_opacity=1)
        tail = Polygon(bubble_box.get_corner(DL) + RIGHT * 0.6,
                       bubble_box.get_corner(DL) + RIGHT * 1.2,
                       bubble_box.get_corner(DL) + RIGHT * 0.4 + DOWN * 0.5,
                       stroke_color=MUTED, stroke_width=2,
                       fill_color="#161B22", fill_opacity=1)
        bubble_text = VGroup(
            Text("Next weird solution:", font_size=28, color=MUTED),
            Text("LeetCode #???", font_size=34, color=TARGET_COLOR, font=MONO),
        ).arrange(DOWN, buff=0.15).move_to(bubble_box)
        bubble = VGroup(tail, bubble_box, bubble_text).move_to(DOWN * 1.3)
        with self.voiceover(file="s5_09", text="And tell me in the comments which problem you want to "
                            "see solved the weird way next.") as tracker:
            self.play(FadeIn(bubble, shift=UP * 0.3), run_time=tracker.duration * 0.35)
            self.play(Indicate(bubble_text[1], color=TARGET_COLOR, scale_factor=1.15),
                      run_time=tracker.duration * 0.3)

        end_title = Text("Perfect Squares", font_size=64, weight=BOLD)
        end_sub = Text("Episode 3 · LeetCode, the weird way", font_size=30, color=MUTED)
        end_card = VGroup(end_title, end_sub).arrange(DOWN, buff=0.3)
        with self.voiceover(file="s5_10", text="See you in the next one.") as tracker:
            self.play(FadeOut(VGroup(subscribe, bubble)), run_time=0.5)
            self.play(FadeIn(end_card, scale=0.9), run_time=max(tracker.duration - 0.5, 0.6))

        self.wait(1.0)
        self.play(FadeOut(end_card), run_time=1.0)
