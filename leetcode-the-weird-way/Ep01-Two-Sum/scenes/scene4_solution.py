"""
Episode 1 - Two Sum | Scene 4: Solving Two Sum with polynomials

Render from the project root (Manim-Videos/):
    make scene EP=01 S=4          # quick preview, 480p
    make scene EP=01 S=4 Q=h      # final quality, 1080p60
"""
from manim import *
from manim_voiceover import VoiceoverScene

from style import *
from voice import RecordedVoice
from scene3_generating import build_grid

VALUES = [3, 2, 4]
TARGET = 6
INDEX_COLOR = GOOD          # indices get their own colour in this scene

CODE = '''lo = min(nums)
R = max(nums) - lo
P, Q = np.zeros(R + 1), np.zeros(R + 1)
for k, a in enumerate(nums):
    P[a - lo] += 1
    Q[a - lo] += k
size = 1 << (2 * R + 1).bit_length()
FP, FQ = np.fft.rfft(P, size), np.fft.rfft(Q, size)
PQ = np.fft.irfft(FP * FQ, size)
t = target - 2 * lo
diag = sum(k for k, a in enumerate(nums) if 2*a == target)
S = int(round(PQ[t])) - diag
for i, a in enumerate(nums):
    j = S - i
    if i < j < len(nums) and a + nums[j] == target:
        return [i, j]'''


def poly_from_cells(cells, values, font_size=60):
    """P(x) = x^a + x^b + ... with exponents as separate parts.
    Returns (tex, exponent_indices, base_group)."""
    pieces = [r"P(x) ="]
    exp_ids = []
    for k, v in enumerate(values):
        if k:
            pieces.append("+")
        pieces += ["x", f"^{{{v}}}"]
        exp_ids.append(len(pieces) - 1)
    tex = MathTex(*pieces, font_size=font_size)
    for i in exp_ids:
        tex[i].set_color(NUM_COLOR)
    bases = VGroup(*[tex[i] for i in range(len(tex)) if i not in exp_ids])
    return tex, exp_ids, bases


class PolynomialSolution(VoiceoverScene):
    def construct(self):
        self.camera.background_color = BG
        self.set_speech_service(RecordedVoice())

        header = section_header("4 · Solving with polynomials")

        # ================================================================
        # Part A - two open problems
        # ================================================================
        solved = VGroup(Text("✓", font_size=36, color=GOOD),
                        Text("Does a pair exist?", font_size=36))\
            .arrange(RIGHT, buff=0.3)
        prob1 = VGroup(Text("1.", font_size=36, color=ACCENT),
                       Text("Same element twice?", font_size=36))\
            .arrange(RIGHT, buff=0.3)
        prob2 = VGroup(Text("2.", font_size=36, color=ACCENT),
                       Text("We need indices, not a count", font_size=36))\
            .arrange(RIGHT, buff=0.3)
        todo = VGroup(solved, prob1, prob2).arrange(DOWN, aligned_edge=LEFT, buff=0.55)\
            .move_to(UP * 0.2)

        with self.voiceover(file="s4_01", text="We can now tell whether a pair exists.") as tracker:
            self.play(FadeIn(header, shift=RIGHT * 0.3), run_time=0.5)
            self.play(FadeIn(solved, shift=RIGHT * 0.2), run_time=tracker.duration * 0.5)

        with self.voiceover(file="s4_02", text="But there are still two problems.") as tracker:
            self.play(solved.animate.set_opacity(0.4), run_time=tracker.duration * 0.4)

        with self.voiceover(file="s4_03", text="First, the rule that we cannot use the same element twice."
        ) as tracker:
            self.play(FadeIn(prob1, shift=RIGHT * 0.2), run_time=tracker.duration * 0.4)

        with self.voiceover(file="s4_04", text="And second, LeetCode wants the indices, not a count."
        ) as tracker:
            self.play(FadeIn(prob2, shift=RIGHT * 0.2), run_time=tracker.duration * 0.4)

        # ================================================================
        # Part B - the diagonal
        # ================================================================
        sub_a = Text("The diagonal", font_size=34, weight=BOLD)\
            .next_to(header, DOWN, aligned_edge=LEFT, buff=0.35)
        cells_arr, idx_arr = array_boxes(VALUES, size=1.1, font_size=40)
        array = VGroup(cells_arr, idx_arr)
        target = VGroup(Text("target =", font_size=32, font=MONO),
                        Text(str(TARGET), font_size=32, font=MONO, color=TARGET_COLOR))\
            .arrange(RIGHT, buff=0.25)
        top = VGroup(array, target).arrange(RIGHT, buff=1.2).move_to(UP * 1.5)

        with self.voiceover(file="s4_05", text="Let's use a new example: the list three, two, four, "
                 "with a target of six."
        ) as tracker:
            self.play(FadeOut(todo, shift=UP * 0.3), FadeIn(sub_a), run_time=0.6)
            self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.3) for c in cells_arr],
                                  lag_ratio=0.2), FadeIn(idx_arr),
                      run_time=tracker.duration * 0.4)
            self.play(Write(target), run_time=tracker.duration * 0.3)

        poly, exp_ids, bases = poly_from_cells(cells_arr, VALUES)
        poly.move_to(DOWN * 0.4)
        with self.voiceover(file="s4_06", text="P of x is x cubed, plus x squared, plus x to the fourth."
        ) as tracker:
            self.play(*[TransformFromCopy(cells_arr[k][1], poly[i])
                        for k, i in enumerate(exp_ids)],
                      FadeIn(bases, lag_ratio=0.1), run_time=tracker.duration * 0.7)
            self.remove(bases, *[poly[i] for i in exp_ids])
            self.add(poly)

        # P(x) shrinks into a corner label, the grid takes the left side
        grid, corner, row_h, col_h, cells = build_grid(VALUES, cell=1.15, font_size=46)
        grid.move_to(LEFT * 3.0 + DOWN * 0.95)
        p_label = poly.copy().scale(0.6).next_to(sub_a, DOWN, aligned_edge=LEFT, buff=0.3)
        six_cells = [(i, j) for i in range(3) for j in range(3)
                     if VALUES[i] + VALUES[j] == TARGET]        # (0,0), (1,2), (2,1)
        count = MathTex(r"[x^6]\,P(x)^2", r"=", r"3", font_size=50)
        count[2].set_color(TARGET_COLOR)
        count.move_to(RIGHT * 3.0 + UP * 1.0)

        with self.voiceover(file="s4_07", text="In P squared, the coefficient of x to the sixth is three."
        ) as tracker:
            self.play(FadeOut(top), ReplacementTransform(poly, p_label), run_time=0.7)
            self.play(FadeIn(grid), run_time=tracker.duration * 0.25)
            self.play(*[cells[i][j][0].animate.set_fill(TARGET_COLOR, opacity=0.18)
                        .set_stroke(TARGET_COLOR, 3) for i, j in six_cells],
                      *[cells[i][j][1].animate.set_color(TARGET_COLOR) for i, j in six_cells],
                      run_time=tracker.duration * 0.25)
            self.play(Write(count), run_time=tracker.duration * 0.25)

        pair_labels = VGroup(
            MathTex("2 + 4", font_size=44), MathTex("4 + 2", font_size=44),
            MathTex("3 + 3", font_size=44),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).next_to(count, DOWN, buff=0.6)
        order = [(1, 2), (2, 1), (0, 0)]
        with self.voiceover(file="s4_08", text="Two plus four. Four plus two. And three plus three."
        ) as tracker:
            step = tracker.duration * 0.85 / 3
            for lbl, (i, j) in zip(pair_labels, order):
                self.play(TransformFromCopy(cells[i][j][1], lbl),
                          Indicate(cells[i][j], color=TARGET_COLOR, scale_factor=1.1),
                          run_time=step)

        same = Text("same element!", font_size=28, color=ACCENT)\
            .next_to(pair_labels[2], RIGHT, buff=0.4)
        with self.voiceover(file="s4_09", text="But that last one uses the element three, added to itself."
        ) as tracker:
            self.play(cells[0][0][0].animate.set_fill(ACCENT, opacity=0.25).set_stroke(ACCENT, 3),
                      cells[0][0][1].animate.set_color(ACCENT),
                      pair_labels[2].animate.set_color(ACCENT),
                      run_time=tracker.duration * 0.4)
            self.play(FadeIn(same, shift=LEFT * 0.2), run_time=tracker.duration * 0.3)

        diag_line = DashedLine(cells[0][0][0].get_corner(UL), cells[2][2][0].get_corner(DR),
                               color=ACCENT, stroke_width=4)
        rule_card = VGroup(
            Text("Rule 2", font_size=22, color=MUTED),
            Text("Can't use the same element twice", font_size=24),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        rule_box = SurroundingRectangle(rule_card, color=ACCENT, buff=0.25, corner_radius=0.15)
        rule = VGroup(rule_box, rule_card).to_corner(DR, buff=0.5)

        with self.voiceover(file="s4_10", text="Remember the second rule? Here it is, hiding on the diagonal of our table."
        ) as tracker:
            self.play(FadeIn(rule, shift=UP * 0.2), run_time=tracker.duration * 0.3)
            self.play(Create(diag_line), run_time=tracker.duration * 0.4)

        with self.voiceover(file="s4_11", text="The diagonal is exactly where an element meets itself."
        ) as tracker:
            self.play(*[Indicate(cells[k][k], color=ACCENT, scale_factor=1.12)
                        for k in range(3)],
                      Indicate(VGroup(*[row_h[k] for k in range(3)]), color=ACCENT),
                      Indicate(VGroup(*[col_h[k] for k in range(3)]), color=ACCENT),
                      run_time=tracker.duration * 0.7)

        minus = MathTex("3", "-", "1", "=", "2", font_size=60)
        minus[2].set_color(ACCENT)
        minus[4].set_color(TARGET_COLOR)
        minus.next_to(pair_labels, DOWN, buff=0.6).align_to(count, LEFT)
        with self.voiceover(file="s4_12", text="So we subtract it.") as tracker:
            self.play(FadeOut(rule), run_time=0.3)
            self.play(Write(minus[:3]), run_time=tracker.duration * 0.5)

        real = VGroup(Text("one real pair,", font_size=26, color=MUTED),
                      Text("counted in both orders", font_size=26, color=MUTED))\
            .arrange(DOWN, aligned_edge=LEFT, buff=0.1)\
            .next_to(minus, DOWN, buff=0.3).align_to(minus, LEFT)
        with self.voiceover(file="s4_13", text="Three minus one leaves two: one real pair, counted in both orders."
        ) as tracker:
            self.play(Write(minus[3:]), run_time=tracker.duration * 0.3)
            self.play(FadeIn(real), run_time=tracker.duration * 0.3)

        # ================================================================
        # Part C - the index polynomial Q
        # ================================================================
        sub_b = Text("Making the polynomial remember indices", font_size=34, weight=BOLD)\
            .move_to(sub_a, aligned_edge=LEFT)
        cells_arr, idx_arr = array_boxes(VALUES, size=1.1, font_size=40)
        for t in idx_arr:
            t.set_color(INDEX_COLOR).scale(1.3)
        array = VGroup(cells_arr, idx_arr).move_to(UP * 1.3)

        with self.voiceover(file="s4_14", text="Now, the indices.") as tracker:
            self.play(FadeOut(VGroup(grid, diag_line, count, pair_labels, same, minus,
                                     real, p_label)),
                      ReplacementTransform(sub_a, sub_b), run_time=0.7)
            self.play(FadeIn(array), run_time=max(tracker.duration - 0.7, 0.5))

        q_explain = Text("Q(x): every term multiplied by its index", font_size=32)\
            .move_to(DOWN * 0.3)
        q_explain[-5:].set_color(INDEX_COLOR)      # "index"
        with self.voiceover(file="s4_15", text="Here is the clever part. We build a second polynomial, called Q, "
                 "where every term is multiplied by its index."
        ) as tracker:
            self.play(Write(q_explain), run_time=tracker.duration * 0.5)

        # Q(x) = 0 x^3 + 1 x^2 + 2 x^4
        q_pieces = [r"Q(x) ="]
        coef_ids, term_ids = [], []
        for k, v in enumerate(VALUES):
            if k:
                q_pieces.append("+")
            q_pieces.append(str(k))
            coef_ids.append(len(q_pieces) - 1)
            q_pieces.append(r"\cdot")
            q_pieces.append(f"x^{{{v}}}")
            term_ids.append(len(q_pieces) - 1)
        Q = MathTex(*q_pieces, font_size=60).move_to(DOWN * 1.6)
        for i in coef_ids:
            Q[i].set_color(INDEX_COLOR)
        for i in term_ids:
            Q[i][1:].set_color(NUM_COLOR)

        with self.voiceover(file="s4_16", text="Three sits at index zero. Two sits at index one. Four sits at index two."
        ) as tracker:
            self.play(FadeOut(q_explain), FadeIn(Q[0]), run_time=0.5)
            step = (tracker.duration - 0.5) * 0.85 / 3
            for k in range(3):
                anims = [TransformFromCopy(cells_arr[k][1], Q[term_ids[k]]),
                         TransformFromCopy(idx_arr[k], Q[coef_ids[k]]),
                         FadeIn(Q[coef_ids[k] + 1])]
                if k:
                    anims.append(FadeIn(Q[coef_ids[k] - 1]))
                self.play(*anims, Indicate(cells_arr[k], color=INDEX_COLOR,
                                           scale_factor=1.1), run_time=step)
            self.remove(*[m for m in Q])
            self.add(Q)

        with self.voiceover(file="s4_17", text="So Q of x is zero times x cubed, plus one times x squared, "
                 "plus two times x to the fourth."
        ) as tracker:
            step = tracker.duration * 0.8 / 3
            for k in range(3):
                self.play(Indicate(VGroup(Q[coef_ids[k]], Q[term_ids[k]]),
                                   color=INDEX_COLOR, scale_factor=1.2), run_time=step)

        # ---- the P x Q table, only the x^6 cells -------------------------
        cell = 1.25

        def pos(r, c):
            return RIGHT * c * cell + DOWN * r * cell

        corner = MathTex(r"\times", font_size=36, color=MUTED).move_to(pos(0, 0))
        col_h = VGroup()
        for c, v in enumerate(VALUES):
            h = MathTex(str(c), r"x^{" + str(v) + "}", font_size=40).move_to(pos(0, c + 1))
            h[0].set_color(INDEX_COLOR)
            h[1].set_color(NUM_COLOR)
            col_h.add(h)
        row_h = VGroup(*[MathTex(f"x^{{{v}}}", font_size=40, color=NUM_COLOR)
                         .move_to(pos(r + 1, 0)) for r, v in enumerate(VALUES)])
        pq_cells = VGroup()
        for r, a in enumerate(VALUES):
            row = VGroup()
            for c, b in enumerate(VALUES):
                sq = Square(side_length=cell, stroke_color=MUTED, stroke_width=1.5)\
                    .move_to(pos(r + 1, c + 1))
                if a + b == TARGET:
                    tex = MathTex(str(c), f"x^{{{a + b}}}", font_size=40).move_to(sq)
                    tex[0].set_color(INDEX_COLOR)
                else:
                    tex = MathTex(r"\cdot", font_size=40, color=MUTED).move_to(sq)
                row.add(VGroup(sq, tex))
            pq_cells.add(row)
        pq_grid = VGroup(corner, col_h, row_h, pq_cells).move_to(LEFT * 3.2 + DOWN * 0.8)
        pq_label = MathTex(r"P(x)\cdot Q(x)", font_size=40)\
            .next_to(sub_b, DOWN, aligned_edge=LEFT, buff=0.3)

        with self.voiceover(file="s4_18", text="Now multiply P by Q, and look only at x to the sixth."
        ) as tracker:
            self.play(FadeOut(array), Q.animate.scale(0.6).to_corner(UR, buff=0.5),
                      run_time=0.7)
            self.play(FadeIn(pq_label), FadeIn(corner), FadeIn(col_h), FadeIn(row_h),
                      *[Create(pq_cells[r][c][0]) for r in range(3) for c in range(3)],
                      run_time=tracker.duration * 0.35)
            self.play(*[FadeIn(pq_cells[r][c][1]) for r in range(3) for c in range(3)],
                      run_time=tracker.duration * 0.25)

        contrib = VGroup(
            MathTex(r"x^2 \cdot 2x^4", r"\to", r"2", font_size=44),
            MathTex(r"x^4 \cdot 1x^2", r"\to", r"1", font_size=44),
            MathTex(r"x^3 \cdot 0x^3", r"\to", r"0", font_size=44),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to(RIGHT * 3.2 + UP * 0.6)
        for m in contrib:
            m[2].set_color(INDEX_COLOR)
        hits = [(1, 2), (2, 1), (0, 0)]

        def light(r, c, color):
            return [pq_cells[r][c][0].animate.set_fill(color, opacity=0.2).set_stroke(color, 3)]

        with self.voiceover(file="s4_19", text="x squared, times two x to the fourth, gives two."
        ) as tracker:
            self.play(*light(1, 2, TARGET_COLOR), run_time=tracker.duration * 0.3)
            self.play(TransformFromCopy(pq_cells[1][2][1], contrib[0]),
                      run_time=tracker.duration * 0.45)

        with self.voiceover(file="s4_20", text="x to the fourth, times one x squared, gives one."
        ) as tracker:
            self.play(*light(2, 1, TARGET_COLOR), run_time=tracker.duration * 0.3)
            self.play(TransformFromCopy(pq_cells[2][1][1], contrib[1]),
                      run_time=tracker.duration * 0.45)

        strike = Line(contrib[2].get_left(), contrib[2].get_right(), color=ACCENT,
                      stroke_width=4)
        with self.voiceover(file="s4_21", text="And the diagonal, x cubed times zero x cubed, gives zero, "
                 "which we subtract anyway."
        ) as tracker:
            self.play(*light(0, 0, ACCENT), run_time=tracker.duration * 0.25)
            self.play(TransformFromCopy(pq_cells[0][0][1], contrib[2]),
                      run_time=tracker.duration * 0.35)
            self.play(Create(strike), contrib[2].animate.set_opacity(0.4),
                      run_time=tracker.duration * 0.25)

        total = MathTex("2", "+", "1", "=", "3", font_size=60)
        total[0].set_color(INDEX_COLOR)
        total[2].set_color(INDEX_COLOR)
        total[4].set_color(TARGET_COLOR)
        total.next_to(contrib, DOWN, buff=0.6)
        with self.voiceover(file="s4_22", text="Two plus one is three.") as tracker:
            self.play(TransformFromCopy(contrib[0][2], total[0]),
                      TransformFromCopy(contrib[1][2], total[2]),
                      FadeIn(total[1]), run_time=tracker.duration * 0.4)
            self.play(Write(total[3:]), run_time=tracker.duration * 0.3)

        with self.voiceover(file="s4_23", text="Notice what happened.") as tracker:
            self.play(Circumscribe(total, color=TARGET_COLOR), run_time=tracker.duration * 0.8)

        why = VGroup(
            MathTex(r"2 = \text{index of the } 4", r"\;(j)", font_size=38),
            MathTex(r"1 = \text{index of the } 2", r"\;(i)", font_size=38),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(RIGHT * 3.2 + UP * 0.6)
        for m in why:
            m[1].set_color(TARGET_COLOR)
        with self.voiceover(file="s4_24", text="The pair appears twice, once in each order, and each time it "
                 "contributes the index of one of its two elements."
        ) as tracker:
            self.play(FadeOut(VGroup(contrib, strike)), run_time=0.4)
            self.play(FadeIn(why[0], shift=RIGHT * 0.2),
                      Indicate(pq_cells[1][2], color=TARGET_COLOR, scale_factor=1.1),
                      run_time=(tracker.duration - 0.4) * 0.4)
            self.play(FadeIn(why[1], shift=RIGHT * 0.2),
                      Indicate(pq_cells[2][1], color=TARGET_COLOR, scale_factor=1.1),
                      run_time=(tracker.duration - 0.4) * 0.4)

        key = MathTex(r"\text{coefficient of } x^{\text{target}}", r"=", r"i + j",
                      font_size=46)
        key[2].set_color(TARGET_COLOR)
        key_box = SurroundingRectangle(key, color=TARGET_COLOR, buff=0.25, corner_radius=0.15)
        key_group = VGroup(key_box, key).move_to(RIGHT * 3.2 + DOWN * 2.7)
        with self.voiceover(file="s4_25", text="So the coefficient is exactly i plus j. The sum of the two answer indices."
        ) as tracker:
            self.play(FadeIn(key_group, shift=UP * 0.2), run_time=tracker.duration * 0.4)

        # ================================================================
        # Part D - from the sum to the answer
        # ================================================================
        sub_c = Text("From the sum to the answer", font_size=34, weight=BOLD)\
            .move_to(sub_b, aligned_edge=LEFT)
        cells_arr, idx_arr = array_boxes(VALUES, size=1.3, font_size=46)
        ghost = Square(side_length=1.3, stroke_color=ACCENT, stroke_width=2)\
            .set_stroke(opacity=0.0)
        array = VGroup(cells_arr, idx_arr).move_to(UP * 0.1 + LEFT * 0.65)
        ghost.next_to(cells_arr, RIGHT, buff=0)
        ghost_idx = Text("3", font_size=22, color=ACCENT).next_to(ghost, DOWN, buff=0.15)
        ghost_dashed = DashedVMobject(Square(side_length=1.3, color=ACCENT)).move_to(ghost)

        s_eq = MathTex("i", "+", "j", "=", "3", font_size=56)
        s_eq[4].set_color(TARGET_COLOR)
        j_eq = MathTex("j", "=", "3", "-", "i", font_size=56)
        j_eq[2].set_color(TARGET_COLOR)
        eqs = VGroup(s_eq, j_eq).arrange(RIGHT, buff=1.5).move_to(UP * 1.75)

        with self.voiceover(file="s4_26", text="If i plus j equals three, then every i forces its partner."
        ) as tracker:
            self.play(FadeOut(VGroup(pq_grid, pq_label, why, total, Q)),
                      ReplacementTransform(sub_b, sub_c),
                      key_group.animate.set_opacity(0), run_time=0.7)
            self.remove(key_group)
            self.play(Write(s_eq), FadeIn(array), run_time=tracker.duration * 0.5)

        with self.voiceover(file="s4_27", text="j has to be three minus i.") as tracker:
            self.play(TransformMatchingTex(s_eq.copy(), j_eq), run_time=tracker.duration * 0.6)

        def marker(label, color):
            tri = Triangle(color=color, fill_opacity=1).scale(0.15)
            txt = MathTex(label, font_size=40, color=color)
            return VGroup(tri, txt).arrange(DOWN, buff=0.08)

        i_mark = marker("i", NUM_COLOR)
        j_mark = marker("j", TARGET_COLOR)

        def under(mob, m):
            return m.copy().next_to(mob, DOWN, buff=0.55)

        with self.voiceover(file="s4_28", text="So we scan once.") as tracker:
            i_mark.next_to(cells_arr[0], DOWN, buff=0.55)
            self.play(FadeIn(i_mark, shift=UP * 0.2), run_time=tracker.duration * 0.5)

        x_mark = Text("out of range", font_size=28, color=ACCENT)
        with self.voiceover(file="s4_29", text="i equals zero gives j equals three, which is out of range."
        ) as tracker:
            j_mark.next_to(ghost, DOWN, buff=0.55)
            self.play(Create(ghost_dashed), FadeIn(ghost_idx), FadeIn(j_mark, shift=UP * 0.2),
                      run_time=tracker.duration * 0.4)
            x_mark.next_to(j_mark, DOWN, buff=0.2)
            self.play(FadeIn(x_mark), j_mark.animate.set_color(ACCENT),
                      run_time=tracker.duration * 0.3)

        with self.voiceover(file="s4_30", text="i equals one gives j equals two.") as tracker:
            self.play(FadeOut(VGroup(ghost_dashed, ghost_idx, x_mark)),
                      i_mark.animate.next_to(cells_arr[1], DOWN, buff=0.55),
                      j_mark.animate.next_to(cells_arr[2], DOWN, buff=0.55)
                      .set_color(TARGET_COLOR),
                      run_time=tracker.duration * 0.6)

        check = MathTex("2", "+", "4", "=", "6", r"\;\checkmark", font_size=56)
        check[0].set_color(NUM_COLOR)
        check[2].set_color(NUM_COLOR)
        check[4].set_color(TARGET_COLOR)
        check[5].set_color(GOOD)
        check.move_to(DOWN * 3.0)
        with self.voiceover(file="s4_31", text="And two plus four is six.") as tracker:
            self.play(*[c[0].animate.set_stroke(GOOD, 5) for c in (cells_arr[1], cells_arr[2])],
                      run_time=tracker.duration * 0.3)
            self.play(TransformFromCopy(cells_arr[1][1], check[0]),
                      TransformFromCopy(cells_arr[2][1], check[2]),
                      FadeIn(check[1]), FadeIn(check[3:]), run_time=tracker.duration * 0.5)

        answer = Text("return [1, 2]", font_size=40, font=MONO, color=TARGET_COLOR)\
            .move_to(check)
        with self.voiceover(file="s4_32", text="The answer is one, two.") as tracker:
            self.play(ReplacementTransform(check, answer), run_time=tracker.duration * 0.6)

        punch = VGroup(Text("We never searched for a partner.", font_size=40, weight=BOLD),
                       Text("The polynomial told us where it was.", font_size=36,
                            color=TARGET_COLOR)).arrange(DOWN, buff=0.35).move_to(DOWN * 0.2)
        with self.voiceover(file="s4_33", text="We never searched for a partner. The polynomial told us where it was."
        ) as tracker:
            self.play(FadeOut(VGroup(array, i_mark, j_mark, answer, eqs)), run_time=0.6)
            self.play(FadeIn(punch[0], shift=UP * 0.2), run_time=tracker.duration * 0.3)
            self.play(FadeIn(punch[1], shift=UP * 0.2), run_time=tracker.duration * 0.3)

        # ================================================================
        # Part E - the code
        # ================================================================
        sub_d = Text("The code", font_size=34, weight=BOLD).move_to(sub_c, aligned_edge=LEFT)
        code = Code(code_string=CODE, language="python", formatter_style="monokai",
                    background="window",
                    background_config={"fill_color": "#161B22", "stroke_color": MUTED},
                    paragraph_config={"font": MONO, "font_size": 22})
        code.scale_to_fit_height(5.6).move_to(DOWN * 0.5)
        if code.width > 13.4:
            code.scale_to_fit_width(13.4)
        lines = code.code_lines
        caption_pos = DOWN * 3.65

        def caption(text):
            return Text(text, font_size=28, color=TARGET_COLOR).move_to(caption_pos)

        def box(*ids):
            return SurroundingRectangle(VGroup(*[lines[i] for i in ids]), color=TARGET_COLOR,
                                        buff=0.06, corner_radius=0.05, stroke_width=3)

        with self.voiceover(file="s4_34", text="Now, the Python.") as tracker:
            self.play(FadeOut(punch), ReplacementTransform(sub_c, sub_d), run_time=0.5)
            self.play(FadeIn(code, shift=UP * 0.2), run_time=max(tracker.duration - 0.5, 0.6))

        hl = box(0, 1)
        cap = caption("exponents can't be negative")
        with self.voiceover(file="s4_35", text="One detail first: exponents cannot be negative, but our numbers can be."
        ) as tracker:
            self.play(Create(hl), FadeIn(cap), run_time=tracker.duration * 0.4)

        def step(ids, text, tracker, frac=0.4):
            new_hl = box(*ids)
            new_cap = caption(text)
            self.play(ReplacementTransform(self._hl, new_hl),
                      ReplacementTransform(self._cap, new_cap),
                      run_time=tracker.duration * frac)
            self._hl, self._cap = new_hl, new_cap

        self._hl, self._cap = hl, cap
        with self.voiceover(file="s4_36", text="So we shift everything up by the smallest number."
        ) as tracker:
            step([0], "shift by the minimum:  lo = min(nums)", tracker)

        with self.voiceover(file="s4_37", text="A value a becomes the exponent a minus the minimum."
        ) as tracker:
            step([4, 5], "value a  →  exponent a − lo", tracker)

        with self.voiceover(file="s4_38", text="And the target shifts by twice the minimum, because a pair adds "
                 "two shifted numbers."
        ) as tracker:
            step([9], "a pair adds two shifted values:  t = target − 2·lo", tracker)

        with self.voiceover(file="s4_39", text="Then we build P and Q as NumPy arrays, where position k holds "
                 "the coefficient of x to the k."
        ) as tracker:
            step([2, 3, 4, 5], "P counts values, Q adds up indices", tracker)

        with self.voiceover(file="s4_40", text="We multiply them with the F F T.") as tracker:
            step([6, 7, 8], "P · Q with the FFT", tracker, frac=0.5)

        with self.voiceover(file="s4_41", text="We read the coefficient at the target, subtract the diagonal, "
                 "and that gives us i plus j."
        ) as tracker:
            step([9, 10, 11], "S = i + j", tracker)

        with self.voiceover(file="s4_42", text="One last scan, and we have our answer.") as tracker:
            step([12, 13, 14, 15], "j = S − i, one scan", tracker, frac=0.5)

        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
