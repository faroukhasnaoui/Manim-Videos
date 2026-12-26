"""
Episode 1 - Two Sum | Scene 5: Where the math breaks + outro

Render from the project root (Manim-Videos/):
    make scene EP=01 S=5          # quick preview, 480p
    make scene EP=01 S=5 Q=h      # final quality, 1080p60
"""
from manim import *
from manim_voiceover import VoiceoverScene

from style import *
from voice import RecordedVoice

FALLBACK_CODE = '''if R > 1 << 20:          # range too big
    return hash_map(nums, target)
# otherwise: polynomials + FFT'''


def card(title, width=5.2, height=3.0, color=MUTED):
    box = RoundedRectangle(width=width, height=height, corner_radius=0.2,
                           stroke_color=color, stroke_width=2,
                           fill_color="#161B22", fill_opacity=1)
    t = Text(title, font_size=32, weight=BOLD).move_to(box.get_top() + DOWN * 0.45)
    return VGroup(box, t)


def dice_face(n=5, size=0.7):
    sq = RoundedRectangle(width=size, height=size, corner_radius=0.1,
                          stroke_color=WHITE, stroke_width=2)
    spots = {1: [(0, 0)], 3: [(-1, 1), (0, 0), (1, -1)],
             5: [(-1, 1), (1, 1), (0, 0), (-1, -1), (1, -1)]}[n]
    dots = VGroup(*[Dot(sq.get_center() + size * 0.27 * (x * RIGHT + y * UP), radius=0.05)
                    for x, y in spots])
    return VGroup(sq, dots)


class Outro(VoiceoverScene):
    def construct(self):
        self.camera.background_color = BG
        self.set_speech_service(RecordedVoice())

        header = section_header("5 · Where the math breaks")

        # ================================================================
        # Part A - hash map vs polynomials
        # ================================================================
        left = card("Hash map")
        right = card("Polynomials")
        cards = VGroup(left, right).arrange(RIGHT, buff=1.0).move_to(UP * 1.0)
        vs = Text("vs", font_size=32, color=MUTED).move_to(cards)
        question = Text("faster?", font_size=40, color=TARGET_COLOR).next_to(cards, DOWN, buff=0.5)

        with self.voiceover(file="s5_01", text="So, is this faster than the hash map?") as tracker:
            self.play(FadeIn(header, shift=RIGHT * 0.3), run_time=0.5)
            self.play(FadeIn(left, shift=RIGHT * 0.3), FadeIn(right, shift=LEFT * 0.3),
                      FadeIn(vs), run_time=tracker.duration * 0.4)
            self.play(FadeIn(question, scale=1.3), run_time=tracker.duration * 0.3)

        no = Text("Honestly, no.", font_size=40, color=ACCENT, weight=BOLD).move_to(question)
        with self.voiceover(file="s5_02", text="Honestly, no.") as tracker:
            self.play(ReplacementTransform(question, no), run_time=tracker.duration * 0.6)

        hm_cost = MathTex(r"O(n)", font_size=64, color=GOOD)
        hm_note = Text("n = length of the list", font_size=24, color=MUTED)
        hm_info = VGroup(hm_cost, hm_note).arrange(DOWN, buff=0.25)\
            .move_to(left[0].get_center() + DOWN * 0.3)
        with self.voiceover(file="s5_03", text="The hash map is linear in the length of the list."
        ) as tracker:
            self.play(FadeOut(no), Write(hm_cost), run_time=tracker.duration * 0.45)
            self.play(FadeIn(hm_note), run_time=tracker.duration * 0.3)

        poly_cost = MathTex(r"O(R \log R)", font_size=64, color=TARGET_COLOR)
        poly_note = Text("R = max − min", font_size=24, color=MUTED)
        poly_info = VGroup(poly_cost, poly_note).arrange(DOWN, buff=0.25)\
            .move_to(right[0].get_center() + DOWN * 0.3)

        # number line showing the range R
        line = NumberLine(x_range=[0, 20, 1], length=10, include_numbers=False,
                          color=MUTED, stroke_width=2).move_to(DOWN * 2.2)
        small_vals = [3, 2, 4]
        dots = VGroup(*[Dot(line.n2p(v + 6), color=NUM_COLOR, radius=0.11)
                        for v in small_vals])
        dot_labels = VGroup(*[Text(str(v), font_size=24, color=NUM_COLOR)
                              .next_to(d, UP, buff=0.15) for v, d in zip(small_vals, dots)])
        r_brace = BraceBetweenPoints(line.n2p(min(small_vals) + 6),
                                     line.n2p(max(small_vals) + 6), DOWN, color=TARGET_COLOR)
        r_label = MathTex("R", color=TARGET_COLOR, font_size=40).next_to(r_brace, DOWN, buff=0.1)

        with self.voiceover(file="s5_04", text="Our method costs about R log R, where R is the range of the values: "
                 "the gap between the smallest and the largest number."
        ) as tracker:
            self.play(Write(poly_cost), FadeIn(poly_note), run_time=tracker.duration * 0.3)
            self.play(Create(line), FadeIn(dots), FadeIn(dot_labels),
                      run_time=tracker.duration * 0.25)
            self.play(GrowFromCenter(r_brace), FadeIn(r_label),
                      run_time=tracker.duration * 0.25)

        great = Text("small range: great", font_size=30, color=GOOD)\
            .next_to(line, RIGHT, buff=0.4).shift(UP * 0.1)
        great.next_to(line, UP, buff=0.9).align_to(line, RIGHT)
        with self.voiceover(file="s5_05", text="When the numbers are close together, that is great."
        ) as tracker:
            self.play(r_brace.animate.set_color(GOOD), r_label.animate.set_color(GOOD),
                      poly_cost.animate.set_color(GOOD), FadeIn(great),
                      run_time=tracker.duration * 0.5)

        follow = VGroup(
            Text("Follow-up:", font_size=26, color=MUTED),
            MathTex(r"\text{less than } O(n^2)\text{?}", font_size=40),
            MathTex(r"\checkmark", font_size=44, color=GOOD),
        ).arrange(RIGHT, buff=0.3).move_to(DOWN * 2.2)
        with self.voiceover(file="s5_06", text="It easily beats the n squared brute force, which is exactly the "
                 "follow-up question LeetCode asks."
        ) as tracker:
            self.play(FadeOut(VGroup(line, dots, dot_labels, r_brace, r_label, great)),
                      run_time=0.5)
            self.play(FadeIn(follow[:2], shift=UP * 0.2), run_time=tracker.duration * 0.35)
            self.play(FadeIn(follow[2], scale=1.6), run_time=tracker.duration * 0.25)

        # ================================================================
        # Part B - a billion breaks it
        # ================================================================
        big_line = NumberLine(x_range=[-1, 1, 1], length=11, color=MUTED,
                              stroke_width=2).move_to(UP * 1.4)
        end_labels = VGroup(
            MathTex(r"-10^9", font_size=40).next_to(big_line.n2p(-1), DOWN, buff=0.3),
            MathTex(r"0", font_size=40, color=MUTED).next_to(big_line.n2p(0), DOWN, buff=0.3),
            MathTex(r"10^9", font_size=40).next_to(big_line.n2p(1), DOWN, buff=0.3),
        )
        far_dots = VGroup(Dot(big_line.n2p(-0.97), color=NUM_COLOR, radius=0.11),
                          Dot(big_line.n2p(0.003), color=NUM_COLOR, radius=0.11),
                          Dot(big_line.n2p(0.98), color=NUM_COLOR, radius=0.11))

        with self.voiceover(file="s5_07", text="But LeetCode allows numbers up to one billion, positive or negative."
        ) as tracker:
            self.play(FadeOut(VGroup(cards, vs, hm_info, poly_info, follow), shift=UP * 0.3),
                      run_time=0.6)
            self.play(Create(big_line), FadeIn(end_labels), run_time=tracker.duration * 0.35)
            self.play(LaggedStart(*[GrowFromCenter(d) for d in far_dots], lag_ratio=0.3),
                      run_time=tracker.duration * 0.3)

        big_brace = BraceBetweenPoints(big_line.n2p(-1), big_line.n2p(1), UP, color=ACCENT)
        big_r = MathTex(r"R = 2{,}000{,}000{,}000", font_size=44, color=ACCENT)\
            .next_to(big_brace, UP, buff=0.15)

        # the coefficient array: a strip of cells sliding past
        strip = VGroup(*[Square(side_length=0.35, stroke_color=NUM_COLOR, stroke_width=1.5)
                         for _ in range(30)]).arrange(RIGHT, buff=0).move_to(DOWN * 0.45)
        strip_label = Text("coefficients of P(x)", font_size=24, color=MUTED)\
            .next_to(strip, DOWN, buff=0.2)
        count_value = ValueTracker(0)
        counter_anchor = strip_label.get_bottom() + DOWN * 0.5

        def make_counter():
            n = Text(f"{int(count_value.get_value()):,}", font_size=36, color=ACCENT,
                     font=MONO)
            unit = Text("coefficients", font_size=28, color=MUTED)
            return VGroup(n, unit).arrange(RIGHT, buff=0.25).move_to(counter_anchor)

        counter_group = always_redraw(make_counter)

        with self.voiceover(file="s5_08", text="Then R is two billion, and our polynomial would need two billion "
                 "coefficients."
        ) as tracker:
            self.play(GrowFromCenter(big_brace), Write(big_r), run_time=tracker.duration * 0.3)
            self.add(counter_group)       # redraws itself every frame
            self.play(LaggedStart(*[FadeIn(s) for s in strip], lag_ratio=0.03),
                      FadeIn(strip_label),
                      count_value.animate(rate_func=rush_into).set_value(2_000_000_000),
                      run_time=tracker.duration * 0.6)

        mem_box = Rectangle(width=6.0, height=0.6, stroke_color=WHITE, stroke_width=2)
        mem_fill = Rectangle(width=0.01, height=0.6, stroke_width=0,
                             fill_color=GOOD, fill_opacity=0.8)
        mem_label = Text("memory", font_size=26, color=MUTED)
        mem_needed = Text("needs ≈ 16 GB", font_size=26, color=ACCENT)
        mem = VGroup(mem_box, mem_fill).move_to(DOWN * 2.75 + LEFT * 0.6)
        mem_fill.align_to(mem_box, LEFT)
        mem_label.next_to(mem_box, LEFT, buff=0.3)
        mem_needed.next_to(mem_box, RIGHT, buff=0.3)
        oom = Text("out of memory", font_size=34, color=ACCENT, weight=BOLD)\
            .next_to(mem_box, DOWN, buff=0.3)

        with self.voiceover(file="s5_09", text="That does not fit in memory.") as tracker:
            self.play(FadeIn(mem_label), FadeIn(mem_box),
                      run_time=0.4)
            self.add(mem_fill)
            self.play(mem_fill.animate.stretch_to_fit_width(6.0).align_to(mem_box, LEFT)
                      .set_fill(ACCENT), FadeIn(mem_needed),
                      run_time=tracker.duration * 0.45)
            self.play(Wiggle(VGroup(mem_box, mem_fill)), FadeIn(oom),
                      run_time=tracker.duration * 0.3)

        code = Code(code_string=FALLBACK_CODE, language="python", formatter_style="monokai",
                    background="window",
                    background_config={"fill_color": "#161B22", "stroke_color": MUTED},
                    paragraph_config={"font": MONO, "font_size": 30}).move_to(UP * 0.4)
        submitted = Text("what I submitted", font_size=26, color=MUTED)\
            .next_to(code, UP, buff=0.25)
        with self.voiceover(file="s5_10", text="So the version I submitted falls back to the hash map when the range is huge."
        ) as tracker:
            counter_group.clear_updaters()
            self.play(FadeOut(VGroup(big_line, end_labels, far_dots, big_brace, big_r, strip,
                                     strip_label, counter_group, mem_box, mem_fill, mem_label,
                                     mem_needed, oom)), run_time=0.6)
            self.play(FadeIn(code, shift=UP * 0.2), FadeIn(submitted),
                      run_time=tracker.duration * 0.45)

        humble = Text("The math does not always win.", font_size=40, weight=BOLD)\
            .next_to(code, DOWN, buff=0.8)
        with self.voiceover(file="s5_11", text="The math does not always win.") as tracker:
            self.play(Write(humble), run_time=tracker.duration * 0.6)

        # ================================================================
        # Part C - the bigger idea
        # ================================================================
        rule = MathTex(r"x^{2}", r"\cdot", r"x^{7}", r"=", r"x^{9}", font_size=84)
        rule[0].set_color(NUM_COLOR)
        rule[2].set_color(NUM_COLOR)
        rule[4].set_color(TARGET_COLOR)
        rule.move_to(UP * 1.2)

        with self.voiceover(file="s5_12", text="But it changes how you see the problem."
        ) as tracker:
            self.play(FadeOut(VGroup(code, submitted, humble), shift=UP * 0.3),
                      FadeOut(header), run_time=0.6)
            self.play(Write(rule), run_time=tracker.duration * 0.5)

        searching = Text("searching", font_size=48, color=MUTED)
        multiplication = Text("multiplication", font_size=48, color=TARGET_COLOR, weight=BOLD)
        about = Text("Two Sum is about", font_size=48)
        line1 = VGroup(about, searching).arrange(RIGHT, buff=0.3).move_to(DOWN * 0.6)
        multiplication.move_to(searching, aligned_edge=LEFT)
        strike = Line(searching.get_left(), searching.get_right(), color=ACCENT, stroke_width=5)

        with self.voiceover(file="s5_13", text="Two Sum is not really about searching. It is about multiplication."
        ) as tracker:
            self.play(FadeIn(line1, shift=UP * 0.2), run_time=tracker.duration * 0.3)
            self.play(Create(strike), run_time=tracker.duration * 0.15)
            final = VGroup(about.copy(), multiplication.copy())\
                .arrange(RIGHT, buff=0.3).move_to(line1)
            multiplication.move_to(final[1])
            self.play(FadeOut(VGroup(searching, strike), shift=UP * 0.3),
                      about.animate.move_to(final[0]),
                      FadeIn(multiplication, shift=UP * 0.3),
                      run_time=tracker.duration * 0.3)

        idea = MathTex(r"\text{sums}", r"\;\longrightarrow\;",
                       r"\text{products of polynomials}", font_size=52)
        idea[0].set_color(NUM_COLOR)
        idea[2].set_color(TARGET_COLOR)
        idea.move_to(UP * 1.6)
        with self.voiceover(file="s5_14", text="And this exact idea, turning sums into products of polynomials,"
        ) as tracker:
            self.play(FadeOut(VGroup(about, multiplication)), ReplacementTransform(rule, idea),
                      run_time=tracker.duration * 0.6)

        def problem_card(title, icon):
            box = RoundedRectangle(width=3.6, height=2.6, corner_radius=0.2,
                                   stroke_color=MUTED, stroke_width=2,
                                   fill_color="#161B22", fill_opacity=1)
            t = Text(title, font_size=30, weight=BOLD)
            content = VGroup(icon, t).arrange(DOWN, buff=0.35).move_to(box)
            return VGroup(box, content)

        three = problem_card("Three Sum", MathTex("a + b + c = t", font_size=36,
                                                  color=NUM_COLOR))
        subset = problem_card("Subset Sum", MathTex(r"\{3, 5, 8, \dots\}", font_size=36,
                                                    color=NUM_COLOR))
        dice = problem_card("Dice totals", VGroup(dice_face(3), dice_face(5))
                            .arrange(RIGHT, buff=0.25))
        problems = VGroup(three, subset, dice).arrange(RIGHT, buff=0.6).move_to(DOWN * 1.0)

        with self.voiceover(file="s5_15", text="is how people attack much harder problems, like Three Sum, subset sum, "
                 "and counting the ways to roll a total with dice."
        ) as tracker:
            self.play(LaggedStart(*[FadeIn(p, shift=UP * 0.3) for p in problems],
                                  lag_ratio=0.45), run_time=tracker.duration * 0.8)

        # ================================================================
        # Part D - call to action
        # ================================================================
        sub_box = RoundedRectangle(width=4.2, height=1.1, corner_radius=0.2,
                                   stroke_width=0, fill_color=ACCENT, fill_opacity=1)
        sub_text = Text("SUBSCRIBE", font_size=40, weight=BOLD).move_to(sub_box)
        subscribe = VGroup(sub_box, sub_text).move_to(UP * 1.2)

        with self.voiceover(file="s5_16", text="If this changed the way you think about Two Sum, subscribe."
        ) as tracker:
            self.play(FadeOut(VGroup(idea, problems), shift=UP * 0.3), run_time=0.6)
            self.play(FadeIn(subscribe, scale=0.7), run_time=tracker.duration * 0.3)
            self.play(Indicate(subscribe, color=WHITE, scale_factor=1.1),
                      run_time=tracker.duration * 0.3)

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

        with self.voiceover(file="s5_17", text="And tell me in the comments which LeetCode problem you want to see "
                 "solved the weird way next."
        ) as tracker:
            self.play(FadeIn(bubble, shift=UP * 0.3), run_time=tracker.duration * 0.35)
            self.play(Indicate(bubble_text[1], color=TARGET_COLOR, scale_factor=1.15),
                      run_time=tracker.duration * 0.3)

        end_title = Text("Two Sum", font_size=64, weight=BOLD)
        end_sub = Text("Episode 1 · LeetCode, the weird way", font_size=30, color=MUTED)
        end_card = VGroup(end_title, end_sub).arrange(DOWN, buff=0.3)
        with self.voiceover(file="s5_18", text="See you in the next one.") as tracker:
            self.play(FadeOut(VGroup(subscribe, bubble)), run_time=0.5)
            self.play(FadeIn(end_card, scale=0.9), run_time=max(tracker.duration - 0.5, 0.6))

        self.wait(1.0)
        self.play(FadeOut(end_card), run_time=1.0)
