"""
Episode 3 - Perfect Squares | Scene 3: The math (Lagrange, Legendre, two squares)

Render from the project root (Manim-Videos/):
    make scene EP=03 S=3          # quick preview, 480p
    make scene EP=03 S=3 Q=h      # final quality, 1080p60
"""
from manim import *
from manim_voiceover import VoiceoverScene

from style import *
from voice import RecordedVoice
from ps import *

N = 100


def theorem_box(name, year, formula, color=TARGET_COLOR, width=None):
    title = Text(f"{name} ({year})", font_size=26, color=color, weight=BOLD)
    body = formula if isinstance(formula, Mobject) else MathTex(formula, font_size=40)
    content = VGroup(title, body).arrange(DOWN, buff=0.25)
    box = SurroundingRectangle(content, color=color, buff=0.25, corner_radius=0.15,
                               stroke_width=2.5)
    if width:
        box.stretch_to_fit_width(width)
    return VGroup(box, content)


class Theorems(VoiceoverScene):
    def construct(self):
        self.camera.background_color = BG
        self.set_speech_service(RecordedVoice())
        ans = dp_answers(N)

        header = section_header("3 · The weird way: 250 years of math")
        px = 0.7                                     # left edge of the right-hand panel

        def panel(mob, y):
            if mob.width > 6.2:
                mob.scale_to_fit_width(6.2)
            return mob.move_to([0, y, 0]).align_to([px, 0, 0], LEFT)

        # ================================================================
        # Part A - look at the answers
        # ================================================================
        grid = number_grid(N, cols=10, size=0.52, answers=ans, colored=False)
        grid.move_to([-3.4, -0.35, 0])
        with self.voiceover(file="s3_01", text="Let's look at the answers instead of computing "
                            "them.") as tracker:
            self.play(FadeIn(header, shift=RIGHT * 0.3), run_time=0.4)
            self.play(LaggedStart(*[FadeIn(c, scale=0.7) for c in grid], lag_ratio=0.01),
                      run_time=max(tracker.duration - 0.5, 0.8))

        with self.voiceover(file="s3_02", text="Here are the answers for every number from one to one "
                            "hundred.") as tracker:
            self.play(LaggedStart(*[AnimationGroup(
                c[0].animate.set_fill(ANS_COLOR[ans[k + 1]]),
                c[1].animate.set_color(BG if ans[k + 1] != 3 else WHITE))
                for k, c in enumerate(grid)], lag_ratio=0.015), run_time=tracker.duration * 0.85)

        leg = panel(legend(), 1.6)
        with self.voiceover(file="s3_03", text="The yellow ones are the perfect squares.") as tracker:
            self.play(FadeIn(leg[0]), *[Indicate(grid[k * k - 1], color=WHITE, scale_factor=1.25)
                                        for k in range(1, 11)], run_time=tracker.duration * 0.7)

        counts = {a: ans[1:].count(a) for a in (1, 2, 3, 4)}
        count_txt = VGroup(*[Text(f"×{counts[a]}", font_size=26, color=MUTED)
                             .next_to(leg[a - 1], RIGHT, buff=0.4) for a in (1, 2, 3, 4)])
        five = VGroup(Text("answer 5, 6, 7 ...", font_size=26, color=MUTED),
                      Text("×0", font_size=30, color=ACCENT, weight=BOLD)).arrange(RIGHT, buff=0.4)
        panel(five, -0.5)
        with self.voiceover(file="s3_04", text="Then twos, threes and fours. But look: there is no "
                            "five. No six. Nothing above four.") as tracker:
            self.play(LaggedStart(*[FadeIn(leg[i]) for i in (1, 2, 3)], lag_ratio=0.3),
                      FadeIn(count_txt), run_time=tracker.duration * 0.4)
            self.play(FadeIn(five, shift=UP * 0.2), run_time=tracker.duration * 0.3)

        lagrange = panel(theorem_box("Lagrange", 1770, r"n = a^2 + b^2 + c^2 + d^2"), -0.5)
        lag_sub = Text("every positive whole number", font_size=24, color=MUTED)\
            .next_to(lagrange, DOWN, buff=0.2).align_to(lagrange, LEFT)
        with self.voiceover(file="s3_05", text="That is not luck. In 1770, Lagrange proved that every "
                            "positive whole number is a sum of four squares.") as tracker:
            self.play(FadeOut(five), run_time=0.3)
            self.play(FadeIn(lagrange, shift=UP * 0.2), run_time=tracker.duration * 0.4)
            self.play(FadeIn(lag_sub), run_time=tracker.duration * 0.2)

        always = MathTex(r"\text{answer} \in \{1, 2, 3, 4\}", font_size=46, color=TARGET_COLOR)
        panel(always, -2.4)
        with self.voiceover(file="s3_06", text="So the answer is always one, two, three or four. The "
                            "only question is which one.") as tracker:
            self.play(Write(always), run_time=tracker.duration * 0.5)

        # ================================================================
        # Part B - where are the fours?
        # ================================================================
        fours = [k for k in range(1, N + 1) if ans[k] == 4]
        with self.voiceover(file="s3_07", text="Now look where the fours are.") as tracker:
            self.play(FadeOut(VGroup(lagrange, lag_sub, always, count_txt, leg)),
                      *[c.animate.set_opacity(0.25) for k, c in enumerate(grid, 1) if ans[k] != 4],
                      run_time=tracker.duration * 0.6)

        grid.generate_target()
        grid.target.arrange_in_grid(cols=8, buff=0.04)
        grid.target.scale_to_fit_height(6.3).move_to([-3.4, -0.45, 0])
        col_hdr = VGroup(*[Text(f"{r}", font_size=20, color=MUTED) for r in range(1, 9)])
        with self.voiceover(file="s3_08", text="Let's put the numbers in rows of eight "
                            "instead.") as tracker:
            self.play(MoveToTarget(grid), run_time=tracker.duration * 0.7)
        for k, t in enumerate(col_hdr):
            t.next_to(grid[k], UP, buff=0.08)

        col7 = SurroundingRectangle(VGroup(*[grid[k - 1] for k in range(7, N + 1, 8)]),
                                    color=ACCENT, buff=0.05, stroke_width=4)
        seq = MathTex(r"7,\ 15,\ 23,\ 31,\ 39,\ \dots", font_size=42, color=ACCENT)
        panel(seq, 1.6)
        with self.voiceover(file="s3_09", text="Seven, fifteen, twenty-three, thirty-one... the fours "
                            "line up in one column.") as tracker:
            self.play(LaggedStart(*[Indicate(grid[k - 1], color=WHITE, scale_factor=1.3)
                                    for k in (7, 15, 23, 31, 39)], lag_ratio=0.25),
                      Write(seq), run_time=tracker.duration * 0.6)
            self.play(Create(col7), run_time=tracker.duration * 0.3)

        mod8 = MathTex(r"n \bmod 8 = 7", font_size=52, color=ACCENT)
        panel(mod8, 0.6)
        mod8_sub = Text("remainder 7 when divided by 8", font_size=26, color=MUTED)
        panel(mod8_sub, -0.05)
        with self.voiceover(file="s3_10", text="Those are the numbers that leave a remainder of seven "
                            "when divided by eight.") as tracker:
            self.play(Write(mod8), run_time=tracker.duration * 0.45)
            self.play(FadeIn(mod8_sub), run_time=tracker.duration * 0.3)

        # ================================================================
        # Part C - why: squares modulo 8
        # ================================================================
        grid_group = VGroup(grid, col7)
        why = Text("Why not three squares?", font_size=34, weight=BOLD, color=TARGET_COLOR)\
            .move_to(UP * 2.4)
        ks = list(range(8))
        row_k = VGroup(MathTex("k", font_size=40, color=MUTED),
                       *[MathTex(str(k), font_size=40) for k in ks])
        row_sq = VGroup(MathTex("k^2", font_size=40, color=MUTED),
                        *[MathTex(str(k * k), font_size=40) for k in ks])
        row_md = VGroup(MathTex(r"k^2 \bmod 8", font_size=36, color=MUTED),
                        *[MathTex(str(k * k % 8), font_size=44, color=TARGET_COLOR) for k in ks])
        table = VGroup(row_k, row_sq, row_md)
        for r in table:
            for c, m in enumerate(r):
                m.move_to([-4.6 + (0 if c == 0 else 1.2 + 1.0 * c), 0, 0])
        row_k.set_y(1.3)
        row_sq.set_y(0.5)
        row_md.set_y(-0.35)
        rule = Line([-6.2, 0.95, 0], [5.0, 0.95, 0], color=MUTED, stroke_width=1.5)
        with self.voiceover(file="s3_11", text="Why can't they be three squares? Look at squares "
                            "modulo eight.") as tracker:
            self.play(FadeOut(VGroup(grid_group, seq, mod8, mod8_sub, col_hdr)), run_time=0.5)
            self.play(FadeIn(why), FadeIn(row_k), Create(rule), run_time=tracker.duration * 0.35)
            self.play(FadeIn(row_sq), run_time=tracker.duration * 0.3)

        only = MathTex(r"k^2 \bmod 8 \in \{0, 1, 4\}", font_size=50, color=TARGET_COLOR)\
            .move_to(DOWN * 1.5)
        with self.voiceover(file="s3_12", text="Any square, divided by eight, leaves zero, one, or "
                            "four.") as tracker:
            self.play(LaggedStart(*[FadeIn(m, shift=DOWN * 0.2) for m in row_md], lag_ratio=0.1),
                      run_time=tracker.duration * 0.5)
            self.play(Write(only), run_time=tracker.duration * 0.35)

        # residues 0..7 as boxes, ticked off by sums of three
        boxes = VGroup(*[VGroup(Square(side_length=0.85, stroke_color=WHITE, stroke_width=2),
                                MathTex(str(r), font_size=44)) for r in range(8)])
        for b in boxes:
            b[1].move_to(b[0])
        boxes.arrange(RIGHT, buff=0.15).move_to(DOWN * 0.3)
        sums_title = Text("a² + b² + c²  mod 8  can be:", font_size=30, color=MUTED)\
            .next_to(boxes, UP, buff=0.5)
        combos = [("0+0+0", 0), ("0+0+1", 1), ("0+1+1", 2), ("1+1+1", 3), ("0+0+4", 4),
                  ("0+1+4", 5), ("1+1+4", 6)]
        combo_txt = MathTex("", font_size=40).move_to(DOWN * 1.8)
        with self.voiceover(file="s3_13", text="Add three of those, and you can reach zero, one, two, "
                            "three, four, five, six. But never seven.") as tracker:
            self.play(FadeOut(VGroup(table, rule, why)), only.animate.scale(0.75).move_to(UP * 2.3),
                      run_time=0.5)
            self.play(FadeIn(boxes), FadeIn(sums_title), run_time=0.4)
            step = max((tracker.duration - 1.6) / len(combos), 0.2)
            for txt, r in combos:
                new = MathTex(txt, "=", str(r), font_size=44).move_to(DOWN * 1.8)
                new[2].set_color(GOOD)
                self.play(Transform(combo_txt, new),
                          boxes[r][0].animate.set_fill(GOOD, opacity=0.35).set_stroke(GOOD),
                          run_time=step)
            x7 = Cross(boxes[7], stroke_color=ACCENT, stroke_width=6).scale(0.8)
            self.play(Create(x7), boxes[7][1].animate.set_color(ACCENT), run_time=0.5)

        need4 = Text("remainder 7  →  needs four squares", font_size=34, color=ACCENT, weight=BOLD)\
            .move_to(DOWN * 2.8)
        with self.voiceover(file="s3_14", text="So a number with remainder seven can never be three "
                            "squares. It needs four.") as tracker:
            self.play(FadeOut(combo_txt), FadeIn(need4, shift=UP * 0.2), run_time=tracker.duration * 0.5)

        # ================================================================
        # Part D - the other fours: multiples of 4
        # ================================================================
        x7_all = VGroup(boxes, sums_title, only, x7, need4)
        for k, c in enumerate(grid, 1):          # restore the look from before the detour
            c.set_opacity(1 if ans[k] == 4 else 0.25)
        col7.set_stroke(opacity=1)
        col_hdr.set_opacity(1)
        others = [28, 60, 92]
        rings = VGroup(*[SurroundingRectangle(grid[k - 1], color=TARGET_COLOR, buff=0.04,
                                              stroke_width=5) for k in others])
        with self.voiceover(file="s3_15", text="But there are three more fours: twenty-eight, sixty, "
                            "and ninety-two.") as tracker:
            self.play(FadeOut(x7_all), run_time=0.5)
            self.play(FadeIn(VGroup(grid, col7, col_hdr)), run_time=0.5)
            self.play(LaggedStart(*[Create(r) for r in rings], lag_ratio=0.3),
                      run_time=max(tracker.duration - 1.2, 0.6))

        times = VGroup(*[MathTex(f"{4 * m}", r"= 4 \times", f"{m}", font_size=42)
                         for m in (7, 15, 23)])
        for tm in times:
            tm[0].set_color(TARGET_COLOR)
            tm[2].set_color(ACCENT)
        times.arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        panel(times, 1.4)
        with self.voiceover(file="s3_16", text="Twenty-eight is four times seven. Sixty is four times "
                            "fifteen. Ninety-two is four times twenty-three.") as tracker:
            self.play(LaggedStart(*[FadeIn(t, shift=LEFT * 0.2) for t in times], lag_ratio=0.4),
                      run_time=tracker.duration * 0.75)

        t7 = tiles_row([2, 1, 1, 1], unit=0.2, buff=0.12)
        t28 = tiles_row([4, 2, 2, 2], unit=0.2, buff=0.12)
        l7 = MathTex("7", "=", font_size=40)
        l28 = MathTex("28", "=", font_size=40)
        r7 = VGroup(l7, t7).arrange(RIGHT, buff=0.2)
        r28 = VGroup(l28, t28).arrange(RIGHT, buff=0.2)
        pair = VGroup(r7, r28).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        panel(pair, -0.8)
        dbl = Text("× 4  =  double every side", font_size=26, color=MUTED)
        panel(dbl, -2.3)
        with self.voiceover(file="s3_17", text="Multiplying by four is just doubling the side of every "
                            "square, so the answer does not change. It works backwards too.") as tracker:
            self.play(FadeIn(r7), run_time=tracker.duration * 0.25)
            self.play(TransformFromCopy(r7, r28), run_time=tracker.duration * 0.35)
            self.play(FadeIn(dbl), run_time=tracker.duration * 0.2)

        divide = Text("So: divide out every 4 first.", font_size=32, color=TARGET_COLOR, weight=BOLD)
        panel(divide, -3.0)
        with self.voiceover(file="s3_18", text="So we can divide out every four first.") as tracker:
            self.play(FadeIn(divide, shift=UP * 0.2), run_time=tracker.duration * 0.6)

        legendre = theorem_box("Legendre", 1797, r"\text{needs 4 squares} \iff n = 4^a\,(8b+7)",
                               color=ACCENT)
        legendre.move_to(ORIGIN)
        with self.voiceover(file="s3_19", text="In 1797, Legendre proved this is the whole story: a "
                            "number needs four squares exactly when it is four to the a, times eight b "
                            "plus seven.") as tracker:
            self.play(FadeOut(VGroup(grid, col7, col_hdr, rings, times, pair, dbl, divide)),
                      run_time=0.5)
            self.play(FadeIn(legendre, scale=0.9), run_time=tracker.duration * 0.4)
            self.play(Indicate(legendre[1][1], color=WHITE, scale_factor=1.05),
                      run_time=tracker.duration * 0.3)

        # ================================================================
        # Part E - two squares
        # ================================================================
        twos = Text("Ones and fours: done. Now the twos.", font_size=32, color=MUTED)\
            .move_to(UP * 2.4)
        with self.voiceover(file="s3_20", text="Ones and fours are easy now. What about twos?") as tracker:
            self.play(legendre.animate.scale(0.6).to_corner(UR, buff=0.4), FadeIn(twos),
                      run_time=tracker.duration * 0.6)

        two_eq = MathTex(r"n = a^2 + b^2", font_size=60, color=NUM_COLOR).move_to(UP * 1.4)
        with self.voiceover(file="s3_21", text="Two squares means n equals a squared plus b "
                            "squared.") as tracker:
            self.play(Write(two_eq), run_time=tracker.duration * 0.6)

        def try_rows(n, rows_y):
            rows = VGroup()
            a = 1
            while a * a < n:
                rest = n - a * a
                ok = int(rest ** 0.5) ** 2 == rest
                rows.add(MathTex(f"{n} - {a}^2 = {rest}",
                                 r"\ \checkmark" if ok else r"\ \times", font_size=38)
                         .set_color(GOOD if ok else MUTED))
                if ok:
                    break
                a += 1
            rows.arrange(DOWN, aligned_edge=LEFT, buff=0.15)
            return rows

        r13 = try_rows(13, 0).move_to([-3.0, -0.6, 0])
        r21 = try_rows(21, 0).move_to([3.0, -0.6, 0])
        h13 = Text("n = 13", font_size=30).next_to(r13, UP, buff=0.3)
        h21 = Text("n = 21", font_size=30).next_to(r21, UP, buff=0.3)
        v13 = Text("→ 2", font_size=32, color=GOOD, weight=BOLD).next_to(r13, DOWN, buff=0.3)
        v21 = Text("no square left → not 2", font_size=28, color=MUTED).next_to(r21, DOWN, buff=0.3)
        with self.voiceover(file="s3_22", text="Just try every a up to the square root of n, and check "
                            "if what is left is a square.") as tracker:
            self.play(FadeIn(h13), FadeIn(h21), run_time=0.4)
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in r13], lag_ratio=0.4),
                      LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in r21], lag_ratio=0.3),
                      run_time=tracker.duration * 0.6)
            self.play(FadeIn(v13), FadeIn(v21), run_time=tracker.duration * 0.2)

        fermat = theorem_box("Fermat", 1640,
                             VGroup(MathTex(r"n = a^2 + b^2 \iff", font_size=36),
                                    Text("every prime 4k+3 appears an even number of times",
                                         font_size=24)).arrange(DOWN, buff=0.15),
                             color=NUM_COLOR)
        fermat.move_to(DOWN * 2.6)
        f21 = MathTex(r"21 = 3 \cdot 7", font_size=34, color=MUTED).next_to(fermat, RIGHT, buff=0.3)
        with self.voiceover(file="s3_23", text="Fermat even found the rule behind it: it depends on the "
                            "primes that leave remainder three when divided by four.") as tracker:
            self.play(FadeOut(VGroup(v13, v21)), FadeIn(fermat, shift=UP * 0.2),
                      run_time=tracker.duration * 0.45)
            if f21.get_right()[0] < 7.0:
                self.play(FadeIn(f21), run_time=tracker.duration * 0.2)

        three = MathTex(r"\text{not } 1,\ 2,\ 4 \ \Rightarrow\ 3", font_size=56, color="#C9D1D9")\
            .move_to(UP * 0.4)
        with self.voiceover(file="s3_24", text="And if it is not one, two, or four, it must be three. "
                            "Lagrange leaves nothing else.") as tracker:
            self.play(FadeOut(VGroup(two_eq, r13, r21, h13, h21, fermat, f21, twos)), run_time=0.5)
            self.play(Write(three), run_time=max(tracker.duration * 0.6, 0.8))

        # ---- the whole algorithm ----------------------------------------
        def step_row(question, answer, color):
            q = Text(question, font_size=28)
            box = SurroundingRectangle(q, color=MUTED, buff=0.18, corner_radius=0.1, stroke_width=2)
            arrow = Arrow(LEFT * 0.4, RIGHT * 0.4, color=color, buff=0, stroke_width=4)
            a = Text(answer, font_size=30, color=color, weight=BOLD)
            return VGroup(VGroup(box, q), arrow, a).arrange(RIGHT, buff=0.25)

        flow = VGroup(
            step_row("n is a perfect square?", "1", ANS_COLOR[1]),
            step_row("divide out every 4", "", MUTED),
            step_row("n mod 8 = 7?", "4", ANS_COLOR[4]),
            step_row("n = a² + b² for some a?", "2", ANS_COLOR[2]),
            step_row("otherwise", "3", "#C9D1D9"),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(DOWN * 0.3)
        flow[1][1].set_opacity(0)
        with self.voiceover(file="s3_25", text="That is the whole algorithm.") as tracker:
            self.play(FadeOut(three), FadeOut(legendre), run_time=0.4)
            self.play(LaggedStart(*[FadeIn(r, shift=DOWN * 0.2) for r in flow], lag_ratio=0.25),
                      run_time=max(tracker.duration - 0.5, 1.0))

        self.wait(0.5)
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
