"""
Episode 1 - Two Sum | Scene 0: Hook

Render from the project root (Manim-Videos/):
    make scene EP=01 S=0          # quick preview, 480p
    make scene EP=01 S=0 Q=h      # final quality, 1080p60
"""
from manim import *
from manim_voiceover import VoiceoverScene

from style import *
from voice import RecordedVoice


class Hook(VoiceoverScene):
    def construct(self):
        self.camera.background_color = BG
        self.set_speech_service(RecordedVoice())

        # ---- 1. Title + the array --------------------------------------
        title = Text("Two Sum", font_size=72, weight=BOLD)
        subtitle = Text("LeetCode #1", font_size=28, color=MUTED)
        header = VGroup(title, subtitle).arrange(DOWN, buff=0.2).to_edge(UP, buff=0.6)

        values = [2, 7, 11, 15]
        cells, indices = array_boxes(values)
        array = VGroup(cells, indices).move_to(ORIGIN + 0.3 * DOWN)

        with self.voiceover(file="s0_01", text="Two Sum is the first problem almost everyone solves on LeetCode."
        ) as tracker:
            self.play(Write(title), FadeIn(subtitle, shift=UP * 0.2),
                      run_time=tracker.duration * 0.5)
            self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.3) for c in cells],
                                  lag_ratio=0.2),
                      FadeIn(indices), run_time=tracker.duration * 0.4)

        # ---- 2. "Everyone uses a hash map" -----------------------------
        hashmap = VGroup(
            Text("seen = {", font_size=30, font="Monospace"),
            Text("  2: 0,", font_size=30, font="Monospace", color=NUM_COLOR),
            Text("  7: 1,", font_size=30, font="Monospace", color=NUM_COLOR),
            Text("}", font_size=30, font="Monospace"),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        hashmap[1:3].shift(RIGHT * 0.4)          # indent the entries
        hashmap_box = SurroundingRectangle(hashmap, color=MUTED, buff=0.3,
                                           corner_radius=0.15)
        hashmap_group = VGroup(hashmap_box, hashmap)
        hashmap_label = Text("hash map", font_size=24, color=MUTED)\
            .next_to(hashmap_box, UP, buff=0.15)
        hashmap_group.add(hashmap_label)

        with self.voiceover(file="s0_02", text="And almost everyone solves it the same way, with a hash map."
        ) as tracker:
            self.play(array.animate.shift(LEFT * 3), run_time=0.8)
            hashmap_group.next_to(array, RIGHT, buff=1.2)
            self.play(FadeIn(hashmap_group, shift=LEFT * 0.3),
                      run_time=tracker.duration * 0.4)

        # ---- 3. Numbers float up into exponents ------------------------
        cross = Cross(hashmap_group, stroke_color=ACCENT, stroke_width=6)

        # P(x) = x^{2} + x^{7} + x^{11} + x^{15}, split so each exponent
        # is its own sub-mobject we can target.
        poly = MathTex(
            r"P(x) =", r"x", r"^{2}", r"+", r"x", r"^{7}", r"+",
            r"x", r"^{11}", r"+", r"x", r"^{15}",
            font_size=72,
        ).move_to(UP * 0.2)
        exponent_ids = [2, 5, 8, 11]
        for i in exponent_ids:
            poly[i].set_color(NUM_COLOR)
        bases = VGroup(*[poly[i] for i in range(len(poly)) if i not in exponent_ids])

        with self.voiceover(file="s0_03", text="Today, we are going to solve it with polynomials."
        ) as tracker:
            self.play(Create(cross), run_time=0.6)
            self.play(FadeOut(hashmap_group), FadeOut(cross), FadeOut(indices),
                      FadeOut(VGroup(*[c[0] for c in cells])),
                      FadeOut(header, shift=UP), run_time=0.7)
            # each number flies into its exponent slot
            self.play(
                *[ReplacementTransform(cells[k][1], poly[i])
                  for k, i in enumerate(exponent_ids)],
                FadeIn(bases, lag_ratio=0.1),
                run_time=max(tracker.duration - 1.3, 1.0),
            )

        # ---- 4. The key rule: exponents add ----------------------------
        rule = MathTex(r"x^{2}", r"\cdot", r"x^{7}", r"=", r"x^{9}", font_size=64)
        rule[0].set_color(NUM_COLOR)
        rule[2].set_color(NUM_COLOR)
        rule[4].set_color(TARGET_COLOR)
        sums = MathTex(r"2", r"+", r"7", r"=", r"9", font_size=48)
        sums[0].set_color(NUM_COLOR)
        sums[2].set_color(NUM_COLOR)
        sums[4].set_color(TARGET_COLOR)
        rule_group = VGroup(rule, sums).arrange(DOWN, buff=0.4).next_to(poly, DOWN, buff=0.9)

        with self.voiceover(file="s0_04", text="No searching for partners. Just algebra,"
        ) as tracker:
            self.play(poly.animate.shift(UP * 1.2).scale(0.8), run_time=0.6)
            rule_group.next_to(poly, DOWN, buff=0.8)
            self.play(Write(rule), run_time=tracker.duration * 0.4)
            self.play(TransformFromCopy(rule, sums), run_time=tracker.duration * 0.3)

        # ---- 5. Teaser: roots of unity / FFT ---------------------------
        n_roots = 8
        circle = Circle(radius=1.4, color=MUTED, stroke_width=2)
        dots = VGroup(*[
            Dot(circle.point_at_angle(TAU * k / n_roots), radius=0.09,
                color=TARGET_COLOR if k == 0 else NUM_COLOR)
            for k in range(n_roots)
        ])
        fft_label = Text("FFT", font_size=40, weight=BOLD)
        fft = VGroup(circle, dots, fft_label).next_to(poly, DOWN, buff=0.7)

        with self.voiceover(file="s0_05", text="and one of the most beautiful algorithms ever invented."
        ) as tracker:
            self.play(FadeOut(rule_group, shift=DOWN * 0.3),
                      Create(circle), run_time=0.8)
            self.play(LaggedStart(*[GrowFromCenter(d) for d in dots], lag_ratio=0.15),
                      FadeIn(fft_label), run_time=tracker.duration * 0.4)
            self.play(Rotate(dots, angle=TAU / n_roots, about_point=circle.get_center()),
                      run_time=tracker.duration * 0.3)

        # ---- 6. Out ----------------------------------------------------
        with self.voiceover(file="s0_06", text="Let's go.") as tracker:
            self.play(FadeOut(VGroup(poly, fft), shift=LEFT * 2),
                      run_time=tracker.duration)
        self.wait(0.3)
