"""
Episode 1 - Two Sum | Scene 3: The weird math - generating functions

Render from the project root (Manim-Videos/):
    make scene EP=01 S=3          # quick preview, 480p
    make scene EP=01 S=3 Q=h      # final quality, 1080p60
"""
from collections import Counter

from manim import *
from manim_voiceover import VoiceoverScene

from style import *
from voice import RecordedVoice

VALUES = [2, 7, 11, 15]
TARGET = 9


def build_grid(values, cell=1.15, font_size=46):
    """Multiplication table of P(x) * P(x).
    Returns (whole_group, corner, row_headers, col_headers, cells)
    where cells[i][j] = VGroup(square, MathTex x^{a_i + a_j})."""
    n = len(values)
    origin = ORIGIN

    def pos(r, c):
        return origin + RIGHT * c * cell + DOWN * r * cell

    corner = MathTex(r"\times", font_size=font_size, color=MUTED).move_to(pos(0, 0))
    col_headers = VGroup(*[
        MathTex(f"x^{{{v}}}", font_size=font_size, color=NUM_COLOR).move_to(pos(0, c + 1))
        for c, v in enumerate(values)
    ])
    row_headers = VGroup(*[
        MathTex(f"x^{{{v}}}", font_size=font_size, color=NUM_COLOR).move_to(pos(r + 1, 0))
        for r, v in enumerate(values)
    ])
    cells = VGroup()
    for i, a in enumerate(values):
        row = VGroup()
        for j, b in enumerate(values):
            sq = Square(side_length=cell, stroke_color=MUTED, stroke_width=1.5)\
                .move_to(pos(i + 1, j + 1))
            tex = MathTex(f"x^{{{a + b}}}", font_size=font_size).move_to(sq)
            row.add(VGroup(sq, tex))
        cells.add(row)
    whole = VGroup(corner, col_headers, row_headers, cells)
    return whole, corner, row_headers, col_headers, cells


def build_expansion(values, font_size=40):
    """P(x)^2 written out with like terms collected.
    Returns (tex, parts) where parts[exp] = (coef_index or None, power_index)."""
    counts = Counter(a + b for a in values for b in values)
    pieces = [r"P(x)^2 ="]
    parts = {}
    for k, e in enumerate(sorted(counts)):
        if k:
            pieces.append("+")
        coef_idx = None
        if counts[e] > 1:
            pieces.append(str(counts[e]))
            coef_idx = len(pieces) - 1
        pieces.append(f"x^{{{e}}}")
        parts[e] = (coef_idx, len(pieces) - 1)
    tex = MathTex(*pieces, font_size=font_size)
    return tex, parts


class GeneratingFunctions(VoiceoverScene):
    def construct(self):
        self.camera.background_color = BG
        self.set_speech_service(RecordedVoice())

        header = section_header("3 · The weird math")

        # ================================================================
        # Part A - exponents add
        # ================================================================
        with self.voiceover(file="s3_01", text="Here is a rule you learned in school.") as tracker:
            self.play(FadeIn(header, shift=RIGHT * 0.3), run_time=tracker.duration * 0.5)

        general = MathTex(r"x^{a}", r"\cdot", r"x^{b}", r"=", r"x^{a+b}", font_size=80)
        general[4].set_color(TARGET_COLOR)
        general.move_to(UP * 0.8)

        with self.voiceover(file="s3_02", text="When you multiply powers of x, the exponents add."
        ) as tracker:
            self.play(Write(general[:3]), run_time=tracker.duration * 0.4)
            self.play(Write(general[3:]), run_time=tracker.duration * 0.4)

        rule = MathTex(r"x^{2}", r"\cdot", r"x^{7}", r"=", r"x^{9}", font_size=80)
        rule[0].set_color(NUM_COLOR)
        rule[2].set_color(NUM_COLOR)
        rule[4].set_color(TARGET_COLOR)
        rule.move_to(general)

        with self.voiceover(file="s3_03", text="x squared, times x to the seventh, is x to the ninth."
        ) as tracker:
            self.play(TransformMatchingTex(general, rule), run_time=tracker.duration * 0.6)

        sums = MathTex(r"2", r"+", r"7", r"=", r"9", font_size=64)
        sums[0].set_color(NUM_COLOR)
        sums[2].set_color(NUM_COLOR)
        sums[4].set_color(TARGET_COLOR)
        sums.next_to(rule, DOWN, buff=0.8)

        with self.voiceover(file="s3_04", text="Two plus seven is nine.") as tracker:
            self.play(TransformFromCopy(rule[0][1], sums[0]),
                      TransformFromCopy(rule[2][1], sums[2]),
                      TransformFromCopy(rule[4][1], sums[4]),
                      FadeIn(sums[1]), FadeIn(sums[3]),
                      run_time=tracker.duration * 0.7)

        idea_a = Text("Two Sum is about adding.", font_size=36)
        idea_b = Text("Multiplying powers adds exponents.", font_size=36)
        VGroup(idea_a, idea_b).arrange(DOWN, buff=0.35).move_to(DOWN * 2.6)
        idea_b[-10:-1].set_color(TARGET_COLOR)    # "exponents"

        with self.voiceover(file="s3_05", text="Two Sum is a problem about adding.") as tracker:
            self.play(VGroup(rule, sums).animate.scale(0.75).shift(UP * 0.6),
                      run_time=0.6)
            self.play(FadeIn(idea_a, shift=UP * 0.2), run_time=tracker.duration * 0.4)

        with self.voiceover(file="s3_06", text="And multiplication of powers secretly does addition for us."
        ) as tracker:
            self.play(FadeIn(idea_b, shift=UP * 0.2), run_time=tracker.duration * 0.4)
            self.play(Circumscribe(VGroup(rule, sums), color=TARGET_COLOR),
                      run_time=tracker.duration * 0.4)

        plan = Text("Hide every number inside an exponent.", font_size=40, weight=BOLD)\
            .move_to(UP * 0.3)
        plan[-9:-1].set_color(NUM_COLOR)          # "exponent"
        plan2 = Text("Let multiplication do the adding.", font_size=36, color=MUTED)\
            .next_to(plan, DOWN, buff=0.4)

        with self.voiceover(file="s3_07", text="So here is the idea: hide every number inside an exponent, "
                 "and let multiplication do the adding."
        ) as tracker:
            self.play(FadeOut(VGroup(rule, sums, idea_a, idea_b), shift=UP * 0.3),
                      run_time=0.6)
            self.play(Write(plan), run_time=tracker.duration * 0.4)
            self.play(FadeIn(plan2, shift=UP * 0.2), run_time=tracker.duration * 0.3)

        # ================================================================
        # Part B - the generating function
        # ================================================================
        cells_arr, idx_arr = array_boxes(VALUES, size=1.1, font_size=40)
        array = VGroup(cells_arr, idx_arr).move_to(UP * 1.5)

        poly = MathTex(r"P(x) =", r"x", r"^{2}", r"+", r"x", r"^{7}", r"+",
                       r"x", r"^{11}", r"+", r"x", r"^{15}", font_size=68)\
            .move_to(DOWN * 0.6)
        exp_ids = [2, 5, 8, 11]
        for i in exp_ids:
            poly[i].set_color(NUM_COLOR)
        bases = VGroup(*[poly[i] for i in range(len(poly)) if i not in exp_ids])

        with self.voiceover(file="s3_08", text="Our list becomes a polynomial.") as tracker:
            self.play(FadeOut(VGroup(plan, plan2)), FadeIn(array), run_time=0.6)
            self.play(*[TransformFromCopy(cells_arr[k][1], poly[i])
                        for k, i in enumerate(exp_ids)],
                      FadeIn(bases, lag_ratio=0.1),
                      run_time=max(tracker.duration - 0.6, 1.0))

        terms = [VGroup(poly[1], poly[2]), VGroup(poly[4], poly[5]),
                 VGroup(poly[7], poly[8]), VGroup(poly[10], poly[11])]
        with self.voiceover(file="s3_09", text="P of x equals x squared, plus x to the seventh, plus x to the "
                 "eleventh, plus x to the fifteenth."
        ) as tracker:
            step = tracker.duration * 0.85 / 4
            for k, t in enumerate(terms):
                self.play(Indicate(t, color=TARGET_COLOR, scale_factor=1.2),
                          Indicate(cells_arr[k], color=TARGET_COLOR, scale_factor=1.1),
                          run_time=step)

        brace = Brace(poly[1:], DOWN, color=MUTED)
        gf_label = Text("generating function", font_size=34, color=TARGET_COLOR)\
            .next_to(brace, DOWN, buff=0.2)

        with self.voiceover(file="s3_10", text="This is called a generating function.") as tracker:
            self.play(GrowFromCenter(brace), Write(gf_label),
                      run_time=tracker.duration * 0.6)

        live = Text("the numbers live in the exponents", font_size=30, color=NUM_COLOR)
        live_arrows = VGroup()   # boxes around each exponent
        with self.voiceover(file="s3_11", text="It is a way of storing a list of numbers as a polynomial, "
                 "where every number lives in an exponent."
        ) as tracker:
            self.play(FadeOut(VGroup(brace, gf_label)), run_time=0.4)
            live.next_to(poly, DOWN, buff=0.7)
            for i in exp_ids:
                live_arrows.add(SurroundingRectangle(poly[i], color=NUM_COLOR, buff=0.07,
                                                     corner_radius=0.06, stroke_width=3))
            self.play(FadeIn(live, shift=UP * 0.2), run_time=tracker.duration * 0.3)
            self.play(LaggedStart(*[Create(b) for b in live_arrows], lag_ratio=0.2),
                      run_time=tracker.duration * 0.4)

        # ================================================================
        # Part C - the multiplication table
        # ================================================================
        product = MathTex(r"P(x)", r"\cdot", r"P(x)", font_size=48)\
            .next_to(header, DOWN, aligned_edge=LEFT, buff=0.4)
        grid, corner, row_h, col_h, cells = build_grid(VALUES)
        grid.move_to(DOWN * 0.35)

        with self.voiceover(file="s3_12", text="Now, multiply P by itself.") as tracker:
            self.play(FadeOut(VGroup(array, live, live_arrows)), run_time=0.5)
            # the pieces of P were added one by one; regroup them as one object
            self.remove(bases, *[poly[i] for i in exp_ids])
            self.add(poly)
            self.play(ReplacementTransform(poly, product), run_time=tracker.duration * 0.5)

        with self.voiceover(file="s3_13", text="Every term meets every other term.") as tracker:
            self.play(FadeIn(corner),
                      LaggedStart(*[FadeIn(h, shift=DOWN * 0.2) for h in col_h],
                                  lag_ratio=0.15),
                      LaggedStart(*[FadeIn(h, shift=RIGHT * 0.2) for h in row_h],
                                  lag_ratio=0.15),
                      run_time=tracker.duration * 0.35)
            self.play(LaggedStart(*[Create(cells[i][j][0])
                                    for i in range(4) for j in range(4)],
                                  lag_ratio=0.05),
                      run_time=tracker.duration * 0.4)

        def focus(i, j, color):
            """Highlight cell (i, j) together with its row and column headers."""
            return [
                cells[i][j][0].animate.set_fill(color, opacity=0.18).set_stroke(color, 3),
                cells[i][j][1].animate.set_color(color),
                Indicate(row_h[i], color=color, scale_factor=1.3),
                Indicate(col_h[j], color=color, scale_factor=1.3),
            ]

        with self.voiceover(file="s3_14", text="Look at this table. Each cell is a pair of numbers from our list, "
                 "and the exponent in that cell is their sum."
        ) as tracker:
            step = tracker.duration * 0.8 / 16
            for i in range(4):
                for j in range(4):
                    self.play(
                        TransformFromCopy(VGroup(row_h[i], col_h[j]), cells[i][j][1]),
                        run_time=step,
                    )

        with self.voiceover(file="s3_15", text="Two meets seven, and makes x to the ninth."
        ) as tracker:
            self.play(*focus(0, 1, TARGET_COLOR), run_time=tracker.duration * 0.6)

        with self.voiceover(file="s3_16", text="Seven meets eleven, and makes x to the eighteenth."
        ) as tracker:
            self.play(*focus(1, 2, GOOD), run_time=tracker.duration * 0.6)
            self.play(cells[1][2][0].animate.set_fill(opacity=0).set_stroke(MUTED, 1.5),
                      cells[1][2][1].animate.set_color(WHITE), run_time=0.4)

        with self.voiceover(file="s3_17", text="Every possible pair, all at once.") as tracker:
            self.play(LaggedStart(*[Indicate(cells[i][j][1], scale_factor=1.25)
                                    for i in range(4) for j in range(4)],
                                  lag_ratio=0.04),
                      run_time=tracker.duration * 0.8)

        # ================================================================
        # Part D - collect like terms
        # ================================================================
        expansion, parts = build_expansion(VALUES, font_size=40)
        expansion.move_to(DOWN * 2.9)

        with self.voiceover(file="s3_18", text="Collect the like terms, and here is P squared."
        ) as tracker:
            self.play(grid.animate.scale(0.62).move_to(LEFT * 3.4 + UP * 0.55),
                      run_time=0.8)
            self.play(Write(expansion[0]), run_time=0.5)
            anims = []
            for e, (coef_idx, pow_idx) in parts.items():
                same = VGroup(*[cells[i][j][1] for i in range(4) for j in range(4)
                                if VALUES[i] + VALUES[j] == e])
                target_part = expansion[pow_idx] if coef_idx is None else \
                    VGroup(expansion[coef_idx], expansion[pow_idx])
                anims.append(TransformFromCopy(same, target_part))
            pluses = VGroup(*[m for k, m in enumerate(expansion)
                              if k and m.get_tex_string() == "+"])
            self.play(LaggedStart(*anims, lag_ratio=0.12), FadeIn(pluses),
                      run_time=max(tracker.duration - 1.3, 1.5))

        target_tag = VGroup(
            Text("target =", font_size=30, font=MONO),
            Text(str(TARGET), font_size=30, font=MONO, color=TARGET_COLOR),
        ).arrange(RIGHT, buff=0.2).to_corner(UR, buff=0.6)
        coef_idx, pow_idx = parts[TARGET]
        hit = VGroup(expansion[coef_idx], expansion[pow_idx])
        hit_box = SurroundingRectangle(hit, color=TARGET_COLOR, buff=0.1, corner_radius=0.08)

        with self.voiceover(file="s3_19", text="Now look for our target, x to the ninth."
        ) as tracker:
            self.play(FadeIn(target_tag), run_time=0.5)
            scanner = SurroundingRectangle(expansion[1], color=MUTED, buff=0.1)
            self.play(Create(scanner), run_time=0.3)
            self.play(Transform(scanner, hit_box), run_time=tracker.duration * 0.45)
            self.play(scanner.animate.set_color(TARGET_COLOR), hit.animate.set_color(TARGET_COLOR),
                      run_time=0.3)

        coef_note = Text("coefficient = 2", font_size=28, color=TARGET_COLOR)\
            .next_to(hit_box, UP, buff=0.25)
        with self.voiceover(file="s3_20", text="There it is, with a coefficient of two.") as tracker:
            self.play(Indicate(expansion[coef_idx], scale_factor=1.6, color=TARGET_COLOR),
                      FadeIn(coef_note, shift=UP * 0.15), run_time=tracker.duration * 0.6)

        nine_cells = [(0, 1), (1, 0)]
        labels = VGroup(
            MathTex("2+7", font_size=30, color=TARGET_COLOR),
            MathTex("7+2", font_size=30, color=TARGET_COLOR),
        )
        labels[0].next_to(grid, RIGHT, buff=0.4).shift(UP * 0.4)
        labels[1].next_to(labels[0], DOWN, buff=0.3)
        with self.voiceover(file="s3_21", text="Two plus seven, and seven plus two.") as tracker:
            self.play(*[cells[i][j][0].animate.set_fill(TARGET_COLOR, opacity=0.18)
                        .set_stroke(TARGET_COLOR, 3) for i, j in nine_cells],
                      *[cells[i][j][1].animate.set_color(TARGET_COLOR) for i, j in nine_cells],
                      run_time=tracker.duration * 0.35)
            self.play(TransformFromCopy(cells[0][1], labels[0]),
                      TransformFromCopy(cells[1][0], labels[1]),
                      run_time=tracker.duration * 0.45)

        key = VGroup(
            MathTex(r"\text{coefficient of } x^{\text{target}}", font_size=44,
                    color=TARGET_COLOR),
            MathTex(r"=\;\text{number of pairs}", font_size=44),
        ).arrange(DOWN, buff=0.25)
        key_box = SurroundingRectangle(key, color=TARGET_COLOR, buff=0.3, corner_radius=0.15)
        key_group = VGroup(key_box, key).move_to(RIGHT * 3.3 + UP * 0.3)

        with self.voiceover(file="s3_22", text="The coefficient of x to the target counts the pairs that reach the target."
        ) as tracker:
            self.play(FadeOut(coef_note), run_time=0.3)
            self.play(FadeIn(key_group, shift=UP * 0.2), run_time=tracker.duration * 0.5)

        none = MathTex(r"\text{no } x^{10} \text{ term}", r"\;\Rightarrow\;",
                       r"\text{no pair adds to } 10", font_size=34, color=MUTED)
        none.next_to(expansion, DOWN, buff=0.3)
        with self.voiceover(file="s3_23", text="If there were no x to the ninth, no pair would work."
        ) as tracker:
            self.play(FadeIn(none, shift=UP * 0.15), run_time=tracker.duration * 0.5)

        # ================================================================
        # Part E - "isn't this still n x n?"
        # ================================================================
        with self.voiceover(file="s3_24", text="But wait. Filling this table is still n times n work."
        ) as tracker:
            self.play(FadeOut(VGroup(expansion, scanner, hit_box, key_group, none,
                                     labels)), run_time=0.5)
            self.play(grid.animate.scale(0.85 / 0.62).move_to(LEFT * 2.5 + DOWN * 0.45),
                      run_time=tracker.duration * 0.3)
            b_right = Brace(cells, RIGHT, color=ACCENT)
            b_bottom = Brace(cells, DOWN, color=ACCENT)
            n_right = MathTex("n", color=ACCENT).next_to(b_right, RIGHT)
            n_bottom = MathTex("n", color=ACCENT).next_to(b_bottom, DOWN)
            self.play(GrowFromCenter(b_right), GrowFromCenter(b_bottom),
                      FadeIn(n_right), FadeIn(n_bottom), run_time=tracker.duration * 0.3)

        doubt = VGroup(
            Text("brute force", font_size=38, color=ACCENT),
            Text("with extra steps?", font_size=38, color=ACCENT),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(grid, RIGHT, buff=1.7)
        with self.voiceover(file="s3_25", text="Did we just rebuild brute force with extra steps?"
        ) as tracker:
            self.play(FadeIn(doubt, shift=LEFT * 0.2), run_time=tracker.duration * 0.4)

        # ================================================================
        # Part F - the FFT
        # ================================================================
        with self.voiceover(file="s3_26", text="Here is the twist.") as tracker:
            self.play(FadeOut(VGroup(grid, b_right, b_bottom, n_right, n_bottom, doubt,
                                     target_tag, product)),
                      run_time=tracker.duration * 0.7)

        fft_box = RoundedRectangle(width=3.2, height=2.0, corner_radius=0.25,
                                   stroke_color=TARGET_COLOR, stroke_width=3,
                                   fill_color="#161B22", fill_opacity=1)
        fft_name = Text("FFT", font_size=48, weight=BOLD).move_to(fft_box)
        fft = VGroup(fft_box, fft_name).move_to(UP * 0.2)
        inputs = VGroup(MathTex("P(x)", font_size=48), MathTex("P(x)", font_size=48))\
            .arrange(DOWN, buff=0.5).next_to(fft, LEFT, buff=1.6)
        output = MathTex("P(x)^2", font_size=52, color=TARGET_COLOR)\
            .next_to(fft, RIGHT, buff=1.6)
        in_arrows = VGroup(*[Arrow(m.get_right(), fft_box.get_left(), buff=0.15,
                                   color=MUTED) for m in inputs])
        out_arrow = Arrow(fft_box.get_right(), output.get_left(), buff=0.15, color=MUTED)
        fft_title = Text("Fast Fourier Transform", font_size=34, color=MUTED)\
            .next_to(fft, UP, buff=0.5)
        no_table = Text("no table needed", font_size=28, color=GOOD)\
            .next_to(fft, DOWN, buff=0.5)

        with self.voiceover(file="s3_27", text="There is an algorithm called the Fast Fourier Transform, or F F T, "
                 "that multiplies two polynomials without filling the table."
        ) as tracker:
            self.play(FadeIn(fft, scale=0.8), Write(fft_title),
                      run_time=tracker.duration * 0.3)
            self.play(FadeIn(inputs, shift=RIGHT * 0.3), GrowArrow(in_arrows[0]),
                      GrowArrow(in_arrows[1]), run_time=tracker.duration * 0.25)
            self.play(GrowArrow(out_arrow), FadeIn(output, shift=RIGHT * 0.3),
                      FadeIn(no_table), run_time=tracker.duration * 0.25)

        # the pipeline: evaluate -> multiply -> convert back
        def stage(title, icon, subtitle):
            box = RoundedRectangle(width=3.6, height=2.6, corner_radius=0.2,
                                   stroke_color=MUTED, stroke_width=2,
                                   fill_color="#161B22", fill_opacity=1)
            t = Text(title, font_size=30, weight=BOLD)
            s = Text(subtitle, font_size=22, color=MUTED)
            content = VGroup(t, icon, s).arrange(DOWN, buff=0.22).move_to(box)
            return VGroup(box, content)

        roots_circle = Circle(radius=0.45, color=MUTED, stroke_width=2)
        roots = VGroup(*[Dot(roots_circle.point_at_angle(TAU * k / 8), radius=0.06,
                             color=TARGET_COLOR if k == 0 else NUM_COLOR)
                         for k in range(8)])
        roots_icon = VGroup(roots_circle, roots)
        s1 = stage("Evaluate", roots_icon, "at roots of unity")
        s2 = stage("Multiply", MathTex(r"P(\omega)\cdot P(\omega)", font_size=36),
                   "value by value")
        s3 = stage("Convert back", MathTex(r"P(x)^2", font_size=40, color=TARGET_COLOR),
                   "inverse FFT")
        pipeline = VGroup(s1, s2, s3).arrange(RIGHT, buff=0.8).move_to(UP * 0.2)
        pipe_arrows = VGroup(
            Arrow(s1.get_right(), s2.get_left(), buff=0.1, color=MUTED),
            Arrow(s2.get_right(), s3.get_left(), buff=0.1, color=MUTED),
        )

        with self.voiceover(file="s3_28", text="Instead of multiplying term by term, it evaluates both polynomials "
                 "at special points called roots of unity, multiplies those values, "
                 "and converts back."
        ) as tracker:
            self.play(FadeOut(VGroup(inputs, in_arrows, out_arrow, output, no_table)),
                      ReplacementTransform(fft, s1), run_time=0.8)
            self.play(Rotate(roots, angle=TAU / 8, about_point=roots_circle.get_center()),
                      run_time=tracker.duration * 0.25)
            self.play(GrowArrow(pipe_arrows[0]), FadeIn(s2, shift=RIGHT * 0.2),
                      run_time=tracker.duration * 0.2)
            self.play(GrowArrow(pipe_arrows[1]), FadeIn(s3, shift=RIGHT * 0.2),
                      run_time=tracker.duration * 0.2)

        cost = MathTex(r"O(R \log R)", font_size=60, color=GOOD)
        cost_note = MathTex(r"R = \text{largest exponent}", font_size=34, color=MUTED)
        cost_group = VGroup(cost, cost_note).arrange(DOWN, buff=0.2)\
            .next_to(pipeline, DOWN, buff=0.6)

        with self.voiceover(file="s3_29", text="If the largest exponent is R, this takes about R log R steps."
        ) as tracker:
            self.play(Write(cost), FadeIn(cost_note), run_time=tracker.duration * 0.6)

        soon = Text("FFT explained: its own episode", font_size=26, color=TARGET_COLOR)
        soon_box = SurroundingRectangle(soon, color=TARGET_COLOR, buff=0.18, corner_radius=0.12)
        soon_tag = VGroup(soon_box, soon).to_corner(UR, buff=0.5)
        with self.voiceover(file="s3_30", text="How the F F T works deserves a whole video of its own."
        ) as tracker:
            self.play(FadeIn(soon_tag, shift=DOWN * 0.2), run_time=tracker.duration * 0.4)

        bb_text = Text("fast polynomial multiplier", font_size=36, weight=BOLD)
        black_box = RoundedRectangle(width=bb_text.width + 1.0, height=1.6,
                                     corner_radius=0.25,
                                     stroke_color=TARGET_COLOR, stroke_width=3,
                                     fill_color="#161B22", fill_opacity=1)
        bb_text.move_to(black_box)
        multiplier = VGroup(black_box, bb_text).move_to(UP * 0.2)

        with self.voiceover(file="s3_31", text="For today, think of it as a very fast polynomial multiplier."
        ) as tracker:
            self.play(FadeOut(VGroup(pipe_arrows, cost_group)),
                      ReplacementTransform(VGroup(s1, s2, s3), multiplier),
                      run_time=tracker.duration * 0.5)

        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
