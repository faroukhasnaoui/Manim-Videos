"""
Episode 2 - Longest Substring Without Repeating Characters | Scene 3: The staircase
(previous twins -> the dot picture -> running maximum -> the gap)

Render from the project root (Manim-Videos/):
    make scene EP=02 S=3          # quick preview, 480p
    make scene EP=02 S=3 Q=h      # final quality, 1080p60
"""
from manim import *
from manim_voiceover import VoiceoverScene

from style import *
from voice import RecordedVoice
from lss import *

S = "abcabcbb"
N = len(S)


class Staircase(VoiceoverScene):
    def construct(self):
        self.camera.background_color = BG
        self.set_speech_service(RecordedVoice())
        prev = prev_array(S)
        stairs = staircase(prev)

        header = section_header("3 · The staircase")

        # ================================================================
        # Part A - previous twins and the prev array
        # ================================================================
        cells, indices = char_cells(S, size=1.0, font_size=48)
        row = VGroup(cells, indices).move_to(UP * 0.6)

        with self.voiceover(file="s3_01", text="Let's look at our string differently.") as tracker:
            self.play(FadeIn(header, shift=RIGHT * 0.3), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.3) for c in cells], lag_ratio=0.1),
                      FadeIn(indices), run_time=max(tracker.duration - 0.6, 0.6))

        twin_lbl = Text("previous twin", font_size=30, color=TARGET_COLOR)\
            .next_to(row, DOWN, buff=1.2)
        with self.voiceover(file="s3_02", text="Every letter has a previous twin: the last place "
                            "the same letter appeared.") as tracker:
            self.play(cells[3][1].animate.set_color(TARGET_COLOR), run_time=tracker.duration * 0.2)
            arc0 = twin_arc(cells, 0, 3, color=TARGET_COLOR, width=5)
            self.play(Create(arc0), cells[0][1].animate.set_color(TARGET_COLOR),
                      FadeIn(twin_lbl), run_time=tracker.duration * 0.4)

        arcs = twin_arcs(cells, prev)
        with self.voiceover(file="s3_03", text="Connect each letter to its twin with an arc.") as tracker:
            self.play(FadeOut(twin_lbl), ReplacementTransform(arc0, arcs[3]),
                      cells[0][1].animate.set_color(NUM_COLOR),
                      cells[3][1].animate.set_color(NUM_COLOR), run_time=0.5)
            self.play(LaggedStart(*[Create(arcs[k]) for k in sorted(arcs) if k != 3],
                                  lag_ratio=0.3), run_time=max(tracker.duration - 0.7, 0.6))

        prev_lbl = Text("prev", font_size=28, font=MONO, color=MUTED)
        prev_vals = VGroup(*[
            Text(str(v), font_size=32, font=MONO, color=MUTED if v < 0 else NUM_COLOR)
            .next_to(indices[k], DOWN, buff=0.45) for k, v in enumerate(prev)])
        prev_lbl.next_to(prev_vals, LEFT, buff=0.5)
        with self.voiceover(file="s3_04", text="The first a, b and c have no twin, so we give them "
                            "minus one.") as tracker:
            self.play(LaggedStart(*[FadeIn(prev_vals[k], shift=UP * 0.2) for k in range(3)],
                                  lag_ratio=0.3), run_time=tracker.duration * 0.6)

        with self.voiceover(file="s3_05", text="This gives us a new array. Call it prev.") as tracker:
            self.play(LaggedStart(*[TransformFromCopy(arcs[k], prev_vals[k])
                                    for k in range(3, N)], lag_ratio=0.2),
                      run_time=tracker.duration * 0.55)
            self.play(FadeIn(prev_lbl), run_time=tracker.duration * 0.2)

        key = Text("The key fact", font_size=34, weight=BOLD, color=TARGET_COLOR)\
            .next_to(header, DOWN, aligned_edge=LEFT, buff=0.4)
        with self.voiceover(file="s3_06", text="Now here is the key fact.") as tracker:
            self.play(FadeIn(key, shift=DOWN * 0.2), run_time=tracker.duration * 0.6)

        win = window_box(cells, 0, 3, color=ACCENT)
        with self.voiceover(file="s3_07", text="A window has a repeat exactly when an arc has both "
                            "ends inside it.") as tracker:
            self.play(Create(win), run_time=tracker.duration * 0.3)
            self.play(arcs[3].animate.set_color(ACCENT).set_stroke(width=6),
                      run_time=tracker.duration * 0.25)
            self.play(Transform(win, window_box(cells, 1, 3)),
                      arcs[3].animate.set_color(MUTED).set_stroke(width=3),
                      run_time=tracker.duration * 0.3)

        trapped = Text("trapped twin", font_size=30, color=ACCENT)
        with self.voiceover(file="s3_08", text="We say the twin is trapped.") as tracker:
            self.play(Transform(win, window_box(cells, 1, 4, color=ACCENT)),
                      arcs[4].animate.set_color(ACCENT).set_stroke(width=6),
                      run_time=tracker.duration * 0.4)
            trapped.next_to(arcs[4], UP, buff=0.15)
            self.play(FadeIn(trapped, shift=DOWN * 0.1), run_time=tracker.duration * 0.3)

        rule = MathTex(r"s[i..j]\ \text{valid}", r"\iff",
                       r"\text{prev}[k] < i", r"\ \text{ for every } i \le k \le j",
                       font_size=44)
        rule[2].set_color(TARGET_COLOR)
        rule.next_to(prev_vals, DOWN, buff=0.55)
        with self.voiceover(file="s3_09", text="So a window from i to j is valid only if every twin "
                            "points to the left of i.") as tracker:
            self.play(FadeOut(trapped), arcs[4].animate.set_color(MUTED).set_stroke(width=3),
                      Transform(win, window_box(cells, 1, 3)), run_time=0.5)
            self.play(Write(rule), run_time=max(tracker.duration * 0.75, 1.0))

        # ================================================================
        # Part B - the picture
        # ================================================================
        board = Board(N, origin=[-5.5, -3.25, 0], ux=0.72, uy=0.5)
        axes = board.axes(x_label="position", y_label="prev")
        small_cells, small_idx = char_cells(S, size=0.72, font_size=32)
        small_row = VGroup(small_cells, small_idx)
        small_row.move_to([board.p(3.5, 0)[0], 2.05, 0])
        panel_x = 0.9          # left edge of the explanation panel on the right

        def panel_at(mob, y):
            if mob.width > 5.9:
                mob.scale_to_fit_width(5.9)
            return mob.move_to([0, y, 0]).align_to([panel_x, 0, 0], LEFT)

        rule_small = rule.copy()
        rule_small.scale_to_fit_width(5.9)
        with self.voiceover(file="s3_10", text="Now let's turn this into a picture.") as tracker:
            self.play(FadeOut(VGroup(*arcs.values(), win, prev_vals, prev_lbl, key)),
                      ReplacementTransform(cells, small_cells),
                      ReplacementTransform(indices, small_idx),
                      Transform(rule, panel_at(rule_small, 2.4)),
                      run_time=tracker.duration * 0.5)
            self.play(FadeIn(axes), run_time=tracker.duration * 0.35)
        cells, indices = small_cells, small_idx

        x_hl = axes[5].copy().set_color(TARGET_COLOR)
        y_hl = axes[6].copy().set_color(TARGET_COLOR)
        with self.voiceover(file="s3_11", text="Put the positions on the horizontal axis, and the "
                            "prev values on the vertical axis.") as tracker:
            self.play(Indicate(axes[3], color=TARGET_COLOR), FadeIn(x_hl),
                      run_time=tracker.duration * 0.4)
            self.play(Indicate(axes[4], color=TARGET_COLOR), FadeIn(y_hl),
                      run_time=tracker.duration * 0.4)
            self.remove(x_hl, y_hl)

        dots = VGroup(*[board.dot(k, v, color=MUTED if v < 0 else NUM_COLOR)
                        for k, v in enumerate(prev)])
        coords = VGroup(*[MathTex(f"({k},{v})", font_size=24, color=MUTED)
                          .next_to(dots[k], LEFT, buff=0.08).shift(UP * 0.18)
                          for k, v in enumerate(prev)])
        with self.voiceover(file="s3_12", text="Every letter becomes a dot.") as tracker:
            self.play(LaggedStart(*[TransformFromCopy(cells[k][1], dots[k]) for k in range(N)],
                                  lag_ratio=0.12), run_time=tracker.duration * 0.7)
            self.play(FadeIn(coords[3:6]), run_time=0.4)

        diag = board.diagonal()
        diag_lbl = MathTex(r"y = j", font_size=34).next_to(board.p(6.6, 6.6), UL, buff=0.1)
        earlier = VGroup(Text("a twin always comes earlier:", font_size=26),
                         MathTex(r"\text{prev}[j] < j", font_size=40, color=NUM_COLOR))\
            .arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        panel_at(earlier, 1.2)
        with self.voiceover(file="s3_13", text="And all dots sit below this diagonal, because a twin "
                            "always comes earlier.") as tracker:
            self.play(FadeOut(coords[3:6]), Create(diag), FadeIn(diag_lbl),
                      run_time=tracker.duration * 0.45)
            self.play(FadeIn(earlier, shift=LEFT * 0.2), run_time=tracker.duration * 0.35)

        # ---- choose a window i..j on the picture -------------------------
        J = 5
        state = {"i": 1}

        def zone(i, j, color=ACCENT):
            """Forbidden region: on or above the line y = i, columns 0..j
            (starts a bit under the line so a dot sitting on it is inside)."""
            corners = [board.p(-0.6, i - 0.25), board.p(j + 0.4, i - 0.25),
                       board.p(j + 0.4, board.ymax), board.p(-0.6, board.ymax)]
            return Polygon(*corners, stroke_width=0, fill_color=color, fill_opacity=0.12)

        def dot_colors(i, j, upto=None):
            anims = []
            for k, v in enumerate(prev):
                if k > j:
                    c = MUTED
                elif v >= i and k >= i:
                    c = ACCENT
                else:
                    c = MUTED if v < 0 else NUM_COLOR
                anims.append(dots[k].animate.set_color(c))
            return anims

        line_i = board.level_line(state["i"])
        i_lbl = MathTex(r"i = 1", font_size=34, color=ACCENT)\
            .next_to(line_i, UP, buff=0.08, aligned_edge=RIGHT)
        win = window_box(cells, 1, J, color=ACCENT)
        with self.voiceover(file="s3_14", text="Now choose a start i. Draw a horizontal line at "
                            "height i.") as tracker:
            self.play(FadeOut(earlier), Create(win), run_time=tracker.duration * 0.3)
            self.play(Create(line_i), FadeIn(i_lbl), run_time=tracker.duration * 0.35)

        left_note = VGroup(Text("dots left of i:", font_size=26),
                           MathTex(r"\text{prev}[k] < k < i", font_size=40, color=NUM_COLOR),
                           Text("always below the line", font_size=26, color=MUTED))\
            .arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        panel_at(left_note, 1.0)
        with self.voiceover(file="s3_15", text="Dots to the left of i are always below it anyway, "
                            "because they sit under the diagonal.") as tracker:
            self.play(Indicate(dots[0], color=GOOD, scale_factor=1.8),
                      FadeIn(left_note, shift=LEFT * 0.2), run_time=tracker.duration * 0.6)

        z = zone(1, J)
        rule2 = VGroup(Text("valid  ⇔  every dot up to j", font_size=28),
                       Text("stays below the line", font_size=28))\
            .arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        panel_at(rule2, 1.0)
        with self.voiceover(file="s3_16", text="So the rule becomes simple: every dot up to j must "
                            "stay below the line.") as tracker:
            self.play(FadeIn(z), FadeOut(left_note), *dot_colors(1, J),
                      run_time=tracker.duration * 0.4)
            self.play(FadeIn(rule2, shift=LEFT * 0.2), run_time=tracker.duration * 0.35)

        tall = Circle(radius=0.22, color=TARGET_COLOR, stroke_width=4).move_to(dots[J])
        tall_note = VGroup(Text("all below", font_size=28),
                           MathTex(r"\iff", font_size=36),
                           Text("the tallest is below", font_size=28, color=TARGET_COLOR))\
            .arrange(RIGHT, buff=0.2)
        panel_at(tall_note, -0.1)
        with self.voiceover(file="s3_17", text="And every dot is below the line exactly when the "
                            "tallest one is.") as tracker:
            self.play(Create(tall), run_time=tracker.duration * 0.35)
            self.play(FadeIn(tall_note, shift=LEFT * 0.2), run_time=tracker.duration * 0.35)

        with self.voiceover(file="s3_18", text="So we only care about the tallest dot so far.") as tracker:
            self.play(Indicate(dots[J], color=TARGET_COLOR, scale_factor=1.6),
                      run_time=tracker.duration * 0.6)

        # ---- the running maximum ----------------------------------------
        stair = board.stairs(stairs)
        run_max = VGroup(Text("running maximum", font_size=30, color=STAIR_COLOR, weight=BOLD),
                         MathTex(r"\text{stairs}(j) = \max(\text{prev}[0..j])", font_size=36))\
            .arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        panel_at(run_max, 1.0)
        with self.voiceover(file="s3_19", text="Draw it as we move right. It is called the running "
                            "maximum.") as tracker:
            self.play(FadeOut(VGroup(z, rule2, tall, tall_note, line_i, i_lbl, win)),
                      *[d.animate.set_color(MUTED if v < 0 else NUM_COLOR)
                        for d, v in zip(dots, prev)], run_time=0.5)
            self.play(Create(stair), run_time=max(tracker.duration * 0.6, 1.0))
            self.play(FadeIn(run_max, shift=LEFT * 0.2), run_time=tracker.duration * 0.25)

        never = Text("only goes up or stays flat", font_size=28, color=MUTED)
        panel_at(never, -0.2)
        stair_word = Text("a staircase", font_size=34, color=STAIR_COLOR, weight=BOLD)
        panel_at(stair_word, -0.8)
        with self.voiceover(file="s3_20", text="It can only go up or stay flat, never down. It is a "
                            "staircase.") as tracker:
            self.play(FadeIn(never), stair.animate.set_stroke(width=8),
                      run_time=tracker.duration * 0.4)
            self.play(FadeIn(stair_word, scale=1.3), stair.animate.set_stroke(width=5),
                      run_time=tracker.duration * 0.35)

        # ---- best start: the lowest clear line ---------------------------
        vline = DashedLine(board.p(J, -1.4), board.p(J, board.ymax), color=WHITE,
                           stroke_width=2, dash_length=0.08).set_opacity(0.6)
        j_lbl = MathTex(r"j = 5", font_size=32).next_to(board.p(J, board.ymax), UP, buff=0.05)
        line_i = board.level_line(1)
        i_lbl = MathTex(r"i = 1", font_size=34, color=ACCENT)\
            .next_to(line_i, UP, buff=0.08, aligned_edge=RIGHT)
        win = window_box(cells, 1, J, color=ACCENT)
        smallest = Text("we want i as small as possible", font_size=28)
        panel_at(smallest, 1.0)
        with self.voiceover(file="s3_21", text="Now to make the window as long as possible, we want "
                            "i as small as possible.") as tracker:
            self.play(FadeOut(VGroup(run_max, never, stair_word)), Create(vline), FadeIn(j_lbl),
                      run_time=0.6)
            self.play(Create(line_i), FadeIn(i_lbl), Create(win), *dot_colors(1, J),
                      FadeIn(smallest), run_time=tracker.duration * 0.4)

        def set_i(i, rt):
            ok = stairs[J] < i
            color = GOOD if ok else ACCENT
            new_line = board.level_line(i, color=color)
            new_lbl = MathTex(f"i = {i}", font_size=34, color=color)\
                .next_to(new_line, UP, buff=0.08, aligned_edge=RIGHT)
            self.play(Transform(line_i, new_line), Transform(i_lbl, new_lbl),
                      Transform(win, window_box(cells, i, J, color=color)),
                      *dot_colors(i, J), run_time=rt)

        clear = Text("the lowest line that clears the staircase:\none step above it", font_size=28,
                     line_spacing=0.8)
        panel_at(clear, 0.3)
        with self.voiceover(file="s3_22", text="The lowest line that clears the staircase sits one "
                            "step above it.") as tracker:
            set_i(2, tracker.duration * 0.3)
            set_i(3, tracker.duration * 0.3)
            self.play(FadeIn(clear), Indicate(stair, color=WHITE),
                      run_time=tracker.duration * 0.3)

        best_i = MathTex(r"i_{\text{best}} = \text{stairs}(j) + 1", font_size=40, color=GOOD)
        panel_at(best_i, -0.5)
        with self.voiceover(file="s3_23", text="So the best start is the staircase plus one.") as tracker:
            self.play(Write(best_i), run_time=tracker.duration * 0.7)

        gap = board.gap(J, stairs[J])
        gap_val = Text("3", font_size=34, color=GAP_COLOR, weight=BOLD)\
            .next_to(gap, RIGHT, buff=0.15)
        length = MathTex(r"\text{length} = j - \text{stairs}(j)", font_size=40, color=GAP_COLOR)
        panel_at(length, -1.4)
        gap_word = Text("= the gap between diagonal and staircase", font_size=26, color=GAP_COLOR)
        panel_at(gap_word, -2.0)
        with self.voiceover(file="s3_24", text="And the length, j minus the staircase, is the "
                            "vertical gap between the diagonal and the staircase.") as tracker:
            self.play(Write(length), run_time=tracker.duration * 0.35)
            self.play(FadeOut(line_i), FadeOut(i_lbl),
                      GrowFromPoint(gap, board.p(J, stairs[J])), FadeIn(gap_val),
                      run_time=tracker.duration * 0.3)
            self.play(FadeIn(gap_word), run_time=tracker.duration * 0.2)

        # ---- sweep the gap along the string -----------------------------
        gaps = [j - stairs[j] for j in range(N)]
        tally = VGroup(*[Text(str(g), font_size=36, font=MONO, color=GAP_COLOR)
                         for g in gaps]).arrange(RIGHT, buff=0.35)
        tally_lbl = Text("gaps:", font_size=28, color=MUTED)
        tally_row = VGroup(tally_lbl, tally).arrange(RIGHT, buff=0.3)
        panel_at(tally_row, 0.6)

        def gap_at(j):
            g = board.gap(j, stairs[j])
            v = Text(str(gaps[j]), font_size=34, color=GAP_COLOR, weight=BOLD)\
                .next_to(g, RIGHT, buff=0.15)
            return g, v

        with self.voiceover(file="s3_25", text="Slide along the string, and watch the gap.") as tracker:
            self.play(FadeOut(VGroup(smallest, clear, best_i, gap_word, vline, j_lbl)),
                      *[d.animate.set_color(MUTED if v < 0 else NUM_COLOR)
                        for d, v in zip(dots, prev)], run_time=0.5)
            g0, v0 = gap_at(0)
            self.play(Transform(gap, g0), Transform(gap_val, v0),
                      Transform(win, window_box(cells, stairs[0] + 1, 0, color=GOOD)),
                      FadeIn(tally_lbl), run_time=max(tracker.duration - 0.7, 0.5))
            self.add(tally[0])

        with self.voiceover(file="s3_26", text="One, two, three, three, three, three, two, one.") as tracker:
            step = tracker.duration * 0.9 / (N - 1)
            for j in range(1, N):
                g, v = gap_at(j)
                self.play(Transform(gap, g), Transform(gap_val, v),
                          Transform(win, window_box(cells, stairs[j] + 1, j, color=GOOD)),
                          FadeIn(tally[j], shift=UP * 0.2), run_time=step)

        best_marks = VGroup(*[SurroundingRectangle(tally[j], color=TARGET_COLOR, buff=0.08)
                              for j in range(N) if gaps[j] == max(gaps)])
        answer = MathTex(r"\text{answer} = 3", font_size=52, color=TARGET_COLOR)
        panel_at(answer, -0.4)
        with self.voiceover(file="s3_27", text="The biggest gap is three. That is the answer.") as tracker:
            g, v = gap_at(2)
            self.play(Transform(gap, g), Transform(gap_val, v),
                      Transform(win, window_box(cells, 0, 2, color=TARGET_COLOR)),
                      Create(best_marks), run_time=tracker.duration * 0.45)
            self.play(Write(answer), run_time=tracker.duration * 0.35)

        final = MathTex(r"\text{answer} = \max_j \big(\, j - \text{stairs}(j) \,\big)",
                        font_size=42, color=TARGET_COLOR)
        panel_at(final, -1.6)
        question = Text("How far can the diagonal get\nabove the staircase?", font_size=28,
                        line_spacing=0.8)
        panel_at(question, -2.6)
        with self.voiceover(file="s3_28", text="The whole problem is: how far can the diagonal get "
                            "above the staircase?") as tracker:
            self.play(FadeOut(VGroup(length)), TransformFromCopy(answer, final),
                      run_time=tracker.duration * 0.4)
            self.play(FadeIn(question, shift=UP * 0.2), Indicate(diag, color=WHITE),
                      run_time=tracker.duration * 0.4)

        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
