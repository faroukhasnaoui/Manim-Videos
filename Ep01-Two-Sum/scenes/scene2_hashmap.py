"""
Episode 1 - Two Sum | Scene 2: The normal solution (brute force -> hash map)

Render from the project root (Manim-Videos/):
    make scene EP=01 S=2          # quick preview, 480p
    make scene EP=01 S=2 Q=h      # final quality, 1080p60
"""
from manim import *
from manim_voiceover import VoiceoverScene

from style import *
from voice import RecordedVoice

PY_CODE = '''def twoSum(nums, target):
    seen = {}
    for j, x in enumerate(nums):
        if target - x in seen:
            return [seen[target - x], j]
        seen[x] = j'''


class HashMapSolution(VoiceoverScene):
    def construct(self):
        self.camera.background_color = BG
        self.set_speech_service(RecordedVoice())

        header = section_header("2 · The normal solution")
        values = [2, 7, 11, 15]
        target_value = 9
        cells, indices = array_boxes(values, size=1.2, font_size=44)
        array = VGroup(cells, indices).move_to(UP * 0.6)
        target = VGroup(
            Text("target =", font_size=32, font=MONO),
            Text(str(target_value), font_size=32, font=MONO, color=TARGET_COLOR),
        ).arrange(RIGHT, buff=0.25).to_corner(UR, buff=0.6)

        # ================================================================
        # Part A - brute force: every pair
        # ================================================================
        pairs = [(i, j) for i in range(4) for j in range(i + 1, 4)]
        arcs = VGroup(*[
            ArcBetweenPoints(cells[i].get_top() + UP * 0.05,
                             cells[j].get_top() + UP * 0.05,
                             angle=-PI * 0.7, color=MUTED, stroke_width=3)
            for i, j in pairs
        ])
        counter_label = Text("pairs checked:", font_size=28, color=MUTED)
        counter = Integer(0, font_size=40, color=WHITE)
        counter_group = VGroup(counter_label, counter).arrange(RIGHT, buff=0.25)\
            .next_to(array, DOWN, buff=0.7)
        brute = Text("Brute force", font_size=34, weight=BOLD)\
            .next_to(header, DOWN, aligned_edge=LEFT, buff=0.4)

        with self.voiceover(file="s2_01", text="The most obvious approach is to try every pair."
        ) as tracker:
            self.play(FadeIn(header, shift=RIGHT * 0.3), FadeIn(brute),
                      FadeIn(array), FadeIn(target), FadeIn(counter_group),
                      run_time=0.8)
            step = (tracker.duration - 0.8) * 0.85 / len(pairs)
            for k, (i, j) in enumerate(pairs):
                is_answer = values[i] + values[j] == target_value
                self.play(Create(arcs[k]),
                          counter.animate.set_value(k + 1),
                          run_time=step)
                if is_answer:
                    arcs[k].set_color(TARGET_COLOR)

        formula = MathTex(r"\frac{n(n-1)}{2}", r"\approx", r"\frac{n^2}{2}",
                          r"\text{ pairs}", font_size=52)
        big_o = MathTex(r"O(n^2)", font_size=52, color=ACCENT)
        formula_row = VGroup(formula, big_o).arrange(RIGHT, buff=1.0)\
            .next_to(counter_group, DOWN, buff=0.6)

        with self.voiceover(file="s2_02", text="That works, but with n numbers there are about "
                 "n squared over two pairs."
        ) as tracker:
            self.play(Write(formula), run_time=tracker.duration * 0.5)
            self.play(FadeIn(big_o, scale=1.3), run_time=tracker.duration * 0.3)

        scale_line = MathTex(r"n = 10{,}000", r"\;\Rightarrow\;",
                             r"50{,}000{,}000", r"\text{ checks}", font_size=48)
        scale_line[2].set_color(ACCENT)
        too_slow = Text("Too slow.", font_size=40, color=ACCENT, weight=BOLD)
        VGroup(scale_line, too_slow).arrange(DOWN, buff=0.4).move_to(formula_row)

        with self.voiceover(file="s2_03", text="For ten thousand numbers, that is fifty million checks. Too slow."
        ) as tracker:
            self.play(FadeOut(formula_row, shift=UP * 0.3), run_time=0.4)
            self.play(Write(scale_line), run_time=tracker.duration * 0.45)
            self.play(FadeIn(too_slow, scale=1.4), run_time=tracker.duration * 0.25)

        # ================================================================
        # Part B - the hash map walk-through
        # ================================================================
        smart = Text("Hash map", font_size=34, weight=BOLD).move_to(brute, aligned_edge=LEFT)

        # array moves left, dictionary table on the right
        dict_title = Text("seen", font_size=30, font=MONO, color=MUTED)
        dict_header = VGroup(
            Text("value", font_size=24, color=MUTED),
            Text("index", font_size=24, color=MUTED),
        ).arrange(RIGHT, buff=0.9)
        dict_box = RoundedRectangle(width=3.4, height=2.6, corner_radius=0.2,
                                    stroke_color=MUTED, stroke_width=2,
                                    fill_color="#161B22", fill_opacity=1)
        dict_title.next_to(dict_box, UP, buff=0.15)
        dict_header.move_to(dict_box.get_top() + DOWN * 0.4)
        divider = Line(dict_box.get_left() + RIGHT * 0.2, dict_box.get_right() + LEFT * 0.2,
                       color=MUTED, stroke_width=1).next_to(dict_header, DOWN, buff=0.12)
        dict_group = VGroup(dict_box, dict_title, dict_header, divider)

        pointer = Triangle(color=TARGET_COLOR, fill_opacity=1).scale(0.15).rotate(PI)
        pointer_label = Text("x", font_size=26, font=MONO, color=TARGET_COLOR)

        def place_pointer(k):
            p = pointer.copy().next_to(cells[k], UP, buff=0.15)
            lbl = pointer_label.copy().next_to(p, UP, buff=0.08)
            return VGroup(p, lbl)

        def dict_row(value, index, row):
            r = VGroup(
                Text(str(value), font_size=30, font=MONO, color=NUM_COLOR),
                Text(str(index), font_size=30, font=MONO),
            )
            r[0].move_to([dict_header[0].get_x(), 0, 0])
            r[1].move_to([dict_header[1].get_x(), 0, 0])
            r.set_y(divider.get_y() - 0.4 - 0.5 * row)
            return r

        with self.voiceover(file="s2_04", text="The standard trick is to walk through the list once."
        ) as tracker:
            self.play(FadeOut(VGroup(arcs, counter_group, scale_line, too_slow)),
                      ReplacementTransform(brute, smart), run_time=0.6)
            self.play(array.animate.move_to(LEFT * 2.6 + UP * 0.2),
                      run_time=tracker.duration * 0.3)
            dict_group.move_to(RIGHT * 3.6 + DOWN * 0.1)
            ptr = place_pointer(0)
            self.play(FadeIn(dict_group, shift=LEFT * 0.3), FadeIn(ptr, shift=DOWN * 0.2),
                      run_time=tracker.duration * 0.35)

        need_pos = array.get_bottom() + DOWN * 1.0

        def need_text(x):
            t = MathTex(r"\text{need} = ", f"{target_value}", "-", f"{x}", "=",
                        f"{target_value - x}", font_size=46)
            t[1].set_color(TARGET_COLOR)
            t[3].set_color(NUM_COLOR)
            t[5].set_color(NUM_COLOR)
            return t.move_to(need_pos)

        # first element: 2 -> need 7 -> not there -> store it
        need0 = need_text(2)
        row0 = dict_row(2, 0, 0)
        miss = Text("not seen yet", font_size=24, color=ACCENT)\
            .next_to(dict_box, DOWN, buff=0.25)

        with self.voiceover(file="s2_05", text="For each number, ask: what number would I need to reach the target?"
        ) as tracker:
            self.play(Write(need0), run_time=tracker.duration * 0.4)
            self.play(FadeIn(miss), Indicate(dict_box, color=ACCENT, scale_factor=1.03),
                      run_time=tracker.duration * 0.2)
            self.play(FadeOut(miss), TransformFromCopy(cells[0][1], row0[0]),
                      TransformFromCopy(indices[0], row0[1]),
                      run_time=tracker.duration * 0.3)

        # second element: 7 -> need 2
        need1 = need_text(7)
        with self.voiceover(file="s2_06", text="At the seven, I need nine minus seven, which is two."
        ) as tracker:
            self.play(ptr.animate.next_to(cells[1], UP, buff=0.15)
                      .shift(UP * 0.0), run_time=tracker.duration * 0.25)
            self.play(ReplacementTransform(need0, need1), run_time=tracker.duration * 0.5)

        lookup_arrow = Arrow(need1[5].get_right(), row0[0].get_left(),
                             color=GOOD, buff=0.15, stroke_width=4)
        row_hl = SurroundingRectangle(row0, color=GOOD, buff=0.12, corner_radius=0.08)

        with self.voiceover(file="s2_07", text="Have I seen a two already?") as tracker:
            self.play(GrowArrow(lookup_arrow), run_time=tracker.duration * 0.45)
            self.play(Create(row_hl), row0[0].animate.set_color(GOOD),
                      run_time=tracker.duration * 0.35)

        answer = Text("return [0, 1]", font_size=32, font=MONO, color=TARGET_COLOR)\
            .next_to(need1, DOWN, buff=0.5)
        o1 = Text("lookup: O(1)", font_size=24, color=GOOD)\
            .next_to(dict_box, DOWN, buff=0.25)

        with self.voiceover(file="s2_08", text="To answer that instantly, we keep a dictionary of every number "
                 "we have seen, and its index."
        ) as tracker:
            self.play(Indicate(dict_group, color=WHITE, scale_factor=1.04),
                      FadeIn(o1, shift=UP * 0.2), run_time=tracker.duration * 0.45)
            self.play(FadeIn(answer, shift=UP * 0.2), run_time=tracker.duration * 0.3)

        # ================================================================
        # Part C - the code
        # ================================================================
        code = Code(
            code_string=PY_CODE, language="python", formatter_style="monokai",
            background="window",
            background_config={"fill_color": "#161B22", "stroke_color": MUTED},
            paragraph_config={"font": MONO, "font_size": 28},
        ).move_to(DOWN * 0.2)
        lines = code.code_lines

        def line_box(*line_ids):
            group = VGroup(*[lines[i] for i in line_ids])
            return SurroundingRectangle(group, color=TARGET_COLOR, buff=0.08,
                                        corner_radius=0.06, stroke_width=3)

        walk = VGroup(array, ptr, dict_group, need1, lookup_arrow, row0, row_hl,
                      answer, o1)

        with self.voiceover(file="s2_09", text="In Python, that is five lines.") as tracker:
            self.play(FadeOut(walk, shift=UP * 0.3), run_time=0.6)
            self.play(FadeIn(code, shift=UP * 0.3), run_time=tracker.duration * 0.5)

        box_check = line_box(2, 3)
        with self.voiceover(file="s2_10", text="For each number, check whether its partner is already in the dictionary."
        ) as tracker:
            self.play(Create(box_check), run_time=tracker.duration * 0.35)

        box_return = line_box(4)
        with self.voiceover(file="s2_11", text="If it is, return both indices.") as tracker:
            self.play(ReplacementTransform(box_check, box_return),
                      run_time=tracker.duration * 0.4)

        box_store = line_box(5)
        with self.voiceover(file="s2_12", text="If not, store the number and move on."
        ) as tracker:
            self.play(ReplacementTransform(box_return, box_store),
                      run_time=tracker.duration * 0.4)

        complexity = VGroup(
            MathTex(r"O(n)", font_size=56, color=GOOD),
            Text("time", font_size=28, color=MUTED),
        ).arrange(RIGHT, buff=0.25)
        with self.voiceover(file="s2_13", text="One pass through the list, so the time is linear."
        ) as tracker:
            self.play(FadeOut(box_store),
                      code.animate.scale(0.8).to_edge(LEFT, buff=0.5),
                      run_time=tracker.duration * 0.35)
            complexity.next_to(code, RIGHT, buff=0.6)
            self.play(FadeIn(complexity, scale=1.3), run_time=tracker.duration * 0.35)

        badges = VGroup(*[
            VGroup(Text("✓", font_size=30, color=GOOD), Text(t, font_size=28))
            .arrange(RIGHT, buff=0.2)
            for t in ("fast", "simple", "interview classic")
        ]).arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(complexity, DOWN,
                                                              aligned_edge=LEFT, buff=0.6)
        with self.voiceover(file="s2_14", text="It is fast, it is simple, and it is the answer every interviewer expects."
        ) as tracker:
            self.play(LaggedStart(*[FadeIn(b, shift=RIGHT * 0.2) for b in badges],
                                  lag_ratio=0.5), run_time=tracker.duration * 0.8)

        # ================================================================
        # Part D - the twist: it is always searching
        # ================================================================
        array.move_to(UP * 0.8)
        ptr = place_pointer(0)
        search_q = Text("partner?", font_size=26, color=TARGET_COLOR)

        with self.voiceover(file="s2_15", text="But notice what it is really doing. For every number, "
                 "it goes looking for a partner."
        ) as tracker:
            self.play(FadeOut(VGroup(code, complexity, badges), shift=UP * 0.3),
                      run_time=0.6)
            self.play(FadeIn(array), FadeIn(ptr), run_time=0.5)
            step = (tracker.duration - 1.1) * 0.85 / 4
            q = search_q.copy().next_to(cells[0], DOWN, buff=0.7)
            self.add(q)
            for k in range(4):
                self.play(ptr.animate.next_to(cells[k], UP, buff=0.15),
                          q.animate.next_to(cells[k], DOWN, buff=0.7),
                          Wiggle(cells[k][1]),
                          run_time=step)

        never = Text("What if we never searched?", font_size=44, weight=BOLD)\
            .move_to(DOWN * 1.6)
        with self.voiceover(file="s2_16", text="Today, we will find the pair without ever looking for a partner."
        ) as tracker:
            self.play(FadeOut(q), FadeOut(ptr), run_time=0.4)
            self.play(Write(never), run_time=tracker.duration * 0.5)

        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
