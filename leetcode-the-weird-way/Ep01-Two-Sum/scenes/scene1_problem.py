"""
Episode 1 - Two Sum | Scene 1: The problem

Render from the project root (Manim-Videos/):
    make scene EP=01 S=1          # quick preview, 480p
    make scene EP=01 S=1 Q=h      # final quality, 1080p60
"""
from manim import *
from manim_voiceover import VoiceoverScene

from style import *
from voice import RecordedVoice


class Problem(VoiceoverScene):
    def construct(self):
        self.camera.background_color = BG
        self.set_speech_service(RecordedVoice())

        header = section_header("1 · The problem")

        values = [2, 7, 11, 15]
        cells, indices = array_boxes(values, size=1.2, font_size=44)
        array = VGroup(cells, indices)
        nums_label = Text("nums", font_size=30, color=MUTED, font=MONO)

        target_text = Text("target =", font_size=36, font=MONO)
        target_val = Text("9", font_size=36, font=MONO, color=TARGET_COLOR)
        target = VGroup(target_text, target_val).arrange(RIGHT, buff=0.25)

        top_row = VGroup(array, target).arrange(RIGHT, buff=1.4).move_to(UP * 1.0)
        nums_label.next_to(cells, LEFT, buff=0.35)

        # ---- "Here is the problem." --------------------------------------
        with self.voiceover(file="s1_01", text="Here is the problem.") as tracker:
            self.play(FadeIn(header, shift=RIGHT * 0.3), run_time=tracker.duration * 0.6)

        # ---- list + target ----------------------------------------------
        with self.voiceover(file="s1_02", text="You are given a list of numbers, and a target."
        ) as tracker:
            self.play(FadeIn(nums_label),
                      LaggedStart(*[FadeIn(c, shift=DOWN * 0.3) for c in cells],
                                  lag_ratio=0.15),
                      FadeIn(indices), run_time=tracker.duration * 0.5)
            self.play(Write(target), run_time=tracker.duration * 0.35)

        # ---- the task -----------------------------------------------------
        returns = VGroup(
            Text("return", font_size=40, font=MONO, color=MUTED),
            Text("[ i, j ]", font_size=40, font=MONO),
        ).arrange(RIGHT, buff=0.35).move_to(DOWN * 2.2)
        task = Text("nums[i] + nums[j] = target", font_size=34, font=MONO)\
            .move_to(DOWN * 0.8)
        task[-6:].set_color(TARGET_COLOR)   # colour the word "target"

        with self.voiceover(file="s1_03", text="Find two numbers in the list that add up to the target, "
                 "and return their positions."
        ) as tracker:
            self.play(Write(task), run_time=tracker.duration * 0.5)
            self.play(FadeIn(returns, shift=UP * 0.2), run_time=tracker.duration * 0.3)

        # ---- the example walkthrough ------------------------------------
        with self.voiceover(file="s1_04", text="For example, take the list two, seven, eleven, fifteen, "
                 "with a target of nine."
        ) as tracker:
            self.play(FadeOut(task), run_time=0.4)
            step = (tracker.duration - 0.4) * 0.8 / 5
            for c in cells:
                self.play(Indicate(c[1], color=WHITE, scale_factor=1.3), run_time=step)
            self.play(Indicate(target_val, color=TARGET_COLOR, scale_factor=1.4),
                      run_time=step)

        # highlight the 2 and the 7
        hl = VGroup(*[
            cells[k][0].copy().set_stroke(TARGET_COLOR, width=6) for k in (0, 1)
        ])
        equation = MathTex(r"2", r"+", r"7", r"=", r"9", font_size=60).move_to(DOWN * 0.8)
        equation[0].set_color(NUM_COLOR)
        equation[2].set_color(NUM_COLOR)
        equation[4].set_color(TARGET_COLOR)

        with self.voiceover(file="s1_05", text="Two plus seven is nine.") as tracker:
            self.play(Create(hl), run_time=tracker.duration * 0.3)
            self.play(TransformFromCopy(cells[0][1], equation[0]),
                      TransformFromCopy(cells[1][1], equation[2]),
                      FadeIn(equation[1]), run_time=tracker.duration * 0.35)
            self.play(FadeIn(equation[3]),
                      TransformFromCopy(target_val, equation[4]),
                      run_time=tracker.duration * 0.3)

        # point at the indices
        idx_hl = VGroup(*[
            SurroundingRectangle(indices[k], color=TARGET_COLOR, buff=0.12,
                                 corner_radius=0.05) for k in (0, 1)
        ])
        with self.voiceover(file="s1_06", text="The two is at index zero, and the seven is at index one."
        ) as tracker:
            self.play(Create(idx_hl[0]), indices[0].animate.set_color(TARGET_COLOR),
                      run_time=tracker.duration * 0.4)
            self.play(Create(idx_hl[1]), indices[1].animate.set_color(TARGET_COLOR),
                      run_time=tracker.duration * 0.4)

        # [ i, j ] becomes [ 0, 1 ]
        answer = Text("[ 0, 1 ]", font_size=40, font=MONO, color=TARGET_COLOR)\
            .move_to(returns[1], aligned_edge=LEFT)
        check = Text("✓", font_size=44, color=GOOD).next_to(answer, RIGHT, buff=0.3)

        with self.voiceover(file="s1_07", text="So the answer is zero, one.") as tracker:
            self.play(TransformFromCopy(VGroup(indices[0], indices[1]), answer),
                      FadeOut(returns[1]), run_time=tracker.duration * 0.5)
            self.play(FadeIn(check, scale=1.5), run_time=tracker.duration * 0.3)

        # ---- the two rules ----------------------------------------------
        def rule_card(number, text):
            label = Text(f"Rule {number}", font_size=24, color=MUTED)
            body = Text(text, font_size=28)
            content = VGroup(label, body).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
            box = RoundedRectangle(width=content.width + 0.9, height=1.6,
                                   corner_radius=0.2,
                                   stroke_color=MUTED, stroke_width=2,
                                   fill_color="#161B22", fill_opacity=1)
            content.move_to(box)
            return VGroup(box, content)

        card1 = rule_card(1, "Exactly one answer")
        card2 = rule_card(2, "Can't use the same element twice")
        cards = VGroup(card1, card2).arrange(RIGHT, buff=0.5).move_to(DOWN * 2.2)

        with self.voiceover(file="s1_08", text="There are two rules.") as tracker:
            self.play(FadeOut(VGroup(equation, returns[0], answer, check, hl, idx_hl)),
                      indices[0].animate.set_color(MUTED),
                      indices[1].animate.set_color(MUTED),
                      run_time=tracker.duration * 0.6)

        with self.voiceover(file="s1_09", text="First, there is exactly one correct answer."
        ) as tracker:
            self.play(FadeIn(card1, shift=UP * 0.3), run_time=tracker.duration * 0.4)

        with self.voiceover(file="s1_10", text="Second, you cannot use the same element twice."
        ) as tracker:
            self.play(FadeIn(card2, shift=UP * 0.3), run_time=tracker.duration * 0.4)

        # ---- the "2 + 2 = 4" counter-example ----------------------------
        new_target_val = Text("4", font_size=36, font=MONO, color=TARGET_COLOR)\
            .move_to(target_val)
        bad = MathTex(r"2", r"+", r"2", r"=", r"4", font_size=56)\
            .next_to(top_row, DOWN, buff=0.45)
        bad[0].set_color(NUM_COLOR)
        bad[2].set_color(NUM_COLOR)
        bad[4].set_color(TARGET_COLOR)
        self_loop = CurvedArrow(cells[0].get_corner(UL) + RIGHT * 0.25,
                                cells[0].get_corner(UR) + LEFT * 0.25,
                                angle=-PI * 1.25, color=ACCENT, stroke_width=4)
        bad_cross = Cross(bad, stroke_color=ACCENT, stroke_width=6)

        with self.voiceover(file="s1_11", text="So if the target were four, you are not allowed to take "
                 "the two and add it to itself."
        ) as tracker:
            self.play(ReplacementTransform(target_val, new_target_val),
                      run_time=tracker.duration * 0.15)
            self.play(Create(self_loop), run_time=tracker.duration * 0.2)
            self.play(TransformFromCopy(cells[0][1], bad[0]),
                      TransformFromCopy(cells[0][1], bad[2]),
                      FadeIn(bad[1]), FadeIn(bad[3]),
                      TransformFromCopy(new_target_val, bad[4]),
                      run_time=tracker.duration * 0.3)
            self.play(Create(bad_cross),
                      card2[0].animate.set_stroke(ACCENT, width=4),
                      run_time=tracker.duration * 0.2)

        # ---- "keep that second rule in mind" ----------------------------
        with self.voiceover(file="s1_12", text="Keep that second rule in mind. It is going to come back later, "
                 "in a very unexpected place."
        ) as tracker:
            self.play(FadeOut(VGroup(bad, bad_cross, self_loop)),
                      FadeOut(card1),
                      run_time=tracker.duration * 0.25)
            self.play(card2.animate.move_to(DOWN * 1.6).scale(1.2),
                      run_time=tracker.duration * 0.3)
            self.play(Circumscribe(card2, color=TARGET_COLOR, time_width=0.6),
                      run_time=tracker.duration * 0.3)

        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
