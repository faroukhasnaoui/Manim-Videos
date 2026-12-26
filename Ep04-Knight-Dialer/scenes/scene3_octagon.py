"""
Episode 4 - Knight Dialer | Scene 3: The math (octagon, symmetry, Cayley-Hamilton, golden ratio, Fibonacci)

Render from the project root (Manim-Videos/):
    make scene EP=04 S=3          # quick preview, 480p
    make scene EP=04 S=3 Q=h      # final quality, 1080p60
"""
from manim import *
from manim_voiceover import VoiceoverScene

from style import *
from voice import RecordedVoice
from kd import *


class Octagon(VoiceoverScene):
    def construct(self):
        self.camera.background_color = BG
        self.set_speech_service(RecordedVoice())
        header = section_header("3 · The weird way")
        pad = Keypad(center=[-3.6, -0.4, 0], step=1.4)
        px = 0.4

        # ================================================================
        # Part A - untangle the keypad
        # ================================================================
        edges = pad.make_edges()
        with self.voiceover(file="s3_01", text="Let's stop counting, and look at the jumps.") as tracker:
            self.play(FadeIn(header, shift=RIGHT * 0.3), FadeIn(pad.group), run_time=tracker.duration * 0.35)
            self.play(LaggedStart(*[Create(e) for e in edges], lag_ratio=0.12),
                      run_time=tracker.duration * 0.55)

        mess = panel_at(Text("Can we untangle this?", font_size=38, weight=BOLD), px, 1.6)
        with self.voiceover(file="s3_02", text="It looks like a mess. So let's untangle it.") as tracker:
            self.play(FadeIn(mess, shift=UP * 0.2), run_time=tracker.duration * 0.5)

        with self.voiceover(file="s3_03", text="Five has no jumps, so it can leave.") as tracker:
            self.play(FadeOut(pad.keys[5], shift=RIGHT * 0.5, scale=0.5), run_time=tracker.duration * 0.6)

        how = panel_at(VGroup(
            MathTex(r"1 \leftrightarrow 9 \qquad 3 \leftrightarrow 7", font_size=52, color=TARGET_COLOR),
            Text("0 moves to the middle", font_size=30, color=MUTED))
            .arrange(DOWN, aligned_edge=LEFT, buff=0.35), px, 0.3)
        pad.follow()
        with self.voiceover(file="s3_04", text="Now swap the opposite corners. One with nine, three with "
                            "seven. And pull zero into the middle.") as tracker:
            self.play(FadeIn(how), run_time=tracker.duration * 0.2)
            self.play(*[pad.keys[d].animate(path_arc=PI * 0.7).move_to(pad.octagon(d))
                        for d in (1, 9, 3, 7)],
                      *[pad.keys[d].animate.move_to(pad.octagon(d)) for d in (2, 4, 6, 8, 0)],
                      run_time=tracker.duration * 0.7)
        pad.follow(False)

        loop = [1, 6, 7, 2, 9, 4, 3, 8, 1]
        order = panel_at(Text("one loop of 8 keys", font_size=34, color=TARGET_COLOR, weight=BOLD), px, 1.6)
        bridge = panel_at(Text("+ a bridge: 4 - 0 - 6", font_size=34, color=GROUP_COLOR["w"]), px, 0.7)
        ring = [pad.edges.get((a, b)) or pad.edges[(b, a)] for a, b in zip(loop, loop[1:])]
        with self.voiceover(file="s3_05", text="And the mess is an octagon. One loop of eight keys, with zero "
                            "as a bridge across it.") as tracker:
            self.play(FadeOut(VGroup(mess, how)), FadeIn(order), run_time=tracker.duration * 0.15)
            self.play(LaggedStart(*[e.animate.set_stroke(TARGET_COLOR, 6) for e in ring], lag_ratio=0.2),
                      run_time=tracker.duration * 0.45)
            self.play(FadeIn(bridge), *[pad.edges[(0, k)].animate.set_stroke(GROUP_COLOR["w"], 6)
                                        for k in (4, 6)], run_time=tracker.duration * 0.25)

        # ================================================================
        # Part B - symmetry: ten counts become four
        # ================================================================
        def paint(g):
            return [pad.keys[d][0].animate.set_stroke(GROUP_COLOR[g], 6) for d in GROUPS[g]]

        letters = {d: pad.value(d, GROUP_OF[d], color=GROUP_COLOR[GROUP_OF[d]], font_size=38)
                   for d in GROUP_OF}
        same = panel_at(VGroup(
            Text("same shape, same count", font_size=32, weight=BOLD),
            Text("each corner touches\none of 2, 8 and one of 4, 6", font_size=28, color=MUTED,
                 line_spacing=0.8)).arrange(DOWN, aligned_edge=LEFT, buff=0.3), px, 1.3)
        with self.voiceover(file="s3_06", text="Now use the symmetry. One, three, seven and nine all sit in "
                            "the same kind of place, so they always have the same count. Call it x.") as tracker:
            self.play(FadeOut(VGroup(order, bridge)), *[e.animate.set_stroke(MUTED, 4) for e in edges],
                      *paint("x"), run_time=tracker.duration * 0.25)
            self.play(FadeIn(same), run_time=tracker.duration * 0.25)
            self.play(*[ReplacementTransform(pad.keys[d][1], letters[d]) for d in GROUPS["x"]],
                      run_time=tracker.duration * 0.25)

        with self.voiceover(file="s3_07", text="Two and eight share a count, y. Four and six share z. And zero "
                            "is w.") as tracker:
            for g in "yzw":
                self.play(*paint(g), *[ReplacementTransform(pad.keys[d][1], letters[d]) for d in GROUPS[g]],
                          run_time=tracker.duration * 0.28)

        def eq(parts, y, size=46):
            m = MathTex(*parts, font_size=size)
            for p in m:
                for g, col in GROUP_COLOR.items():
                    if p.get_tex_string().strip(" 0123456789'") == g:
                        p.set_color(col)
            return panel_at(m, px, y)

        one = VGroup(eq(["x'", "=", "y", "+", "z"], 1.3), eq(["y'", "=", "2x"], 0.55),
                     eq(["z'", "=", "2x", "+", "w"], -0.2), eq(["w'", "=", "2z"], -0.95))
        one_t = panel_at(Text("after one jump", font_size=28, color=MUTED), px, 2.1)
        with self.voiceover(file="s3_08", text="So ten counts become four. And one jump is just four tiny "
                            "sums.") as tracker:
            self.play(FadeOut(same), FadeIn(one_t), run_time=tracker.duration * 0.2)
            self.play(LaggedStart(*[FadeIn(e, shift=LEFT * 0.2) for e in one], lag_ratio=0.3),
                      run_time=tracker.duration * 0.6)

        # ================================================================
        # Part C - two jumps, a 2x2 matrix, Cayley-Hamilton
        # ================================================================
        two_t = panel_at(Text("after two jumps", font_size=28, color=MUTED), px, 2.1)
        xx = eq(["x''", "=", "y'", "+", "z'", "=", "4x", "+", "w"], 1.3)
        ww = eq(["w''", "=", "2z'", "=", "4x", "+", "2w"], 0.4)
        with self.voiceover(file="s3_09", text="Now jump twice. Put the sums inside each other, and look: x and "
                            "w only need x and w.") as tracker:
            self.play(FadeOut(one_t), FadeIn(two_t), ReplacementTransform(one[0], xx),
                      ReplacementTransform(one[3], ww), FadeOut(VGroup(one[1], one[2])),
                      run_time=tracker.duration * 0.45)
            self.play(Circumscribe(VGroup(*xx[6:]), color=WHITE), Circumscribe(VGroup(*ww[4:]), color=WHITE),
                      run_time=tracker.duration * 0.4)

        M = Matrix([[4, 1], [4, 2]], h_buff=1.0, v_buff=0.8).scale(0.85)
        mlab = VGroup(MathTex("M =", font_size=44), M).arrange(RIGHT, buff=0.2)
        panel_at(mlab, px, -1.1)
        with self.voiceover(file="s3_10", text="That is a two by two matrix: four, one, four, two.") as tracker:
            self.play(Write(mlab), run_time=tracker.duration * 0.7)

        ent = M.get_entries()
        tr = MathTex(r"4 + 2 = ", "6", font_size=38)
        de = MathTex(r"4 \cdot 2 - 1 \cdot 4 = ", "4", font_size=38)
        tr[1].set_color(TARGET_COLOR)
        de[1].set_color(ACCENT)
        VGroup(tr, de).arrange(DOWN, aligned_edge=LEFT, buff=0.4).next_to(mlab, RIGHT, buff=0.35)
        with self.voiceover(file="s3_11", text="Add the diagonal: six. Take the determinant, eight minus four: "
                            "four. Remember those two numbers.") as tracker:
            self.play(ent[0].animate.set_color(TARGET_COLOR), ent[3].animate.set_color(TARGET_COLOR),
                      FadeIn(tr), run_time=tracker.duration * 0.35)
            self.play(FadeIn(de), run_time=tracker.duration * 0.3)

        everything = VGroup(pad.group, edges, *letters.values())
        ch_name = Text("Cayley-Hamilton theorem", font_size=36, color=TARGET_COLOR, weight=BOLD)
        ch = MathTex("M^2", "=", "6", "M", "-", "4", "I", font_size=80)
        ch[2].set_color(TARGET_COLOR)
        ch[5].set_color(ACCENT)
        VGroup(ch_name, ch).arrange(DOWN, buff=0.5).move_to(UP * 1.6)
        with self.voiceover(file="s3_12", text="The Cayley Hamilton theorem says that a matrix always obeys its "
                            "own equation. M squared is six M minus four.") as tracker:
            self.play(FadeOut(VGroup(two_t, xx, ww, mlab)), FadeOut(everything),
                      run_time=tracker.duration * 0.15)
            self.play(FadeIn(ch_name), run_time=tracker.duration * 0.2)
            self.play(ReplacementTransform(tr[1], ch[2]), ReplacementTransform(de[1], ch[5]),
                      FadeOut(VGroup(tr[0], de[0])), FadeIn(VGroup(ch[0], ch[1], ch[3], ch[4], ch[6])),
                      run_time=tracker.duration * 0.4)

        T = MathTex("T(n)", "=", "6", r"\,T(n-2)", "-", "4", r"\,T(n-4)", font_size=68)
        T[2].set_color(TARGET_COLOR)
        T[5].set_color(ACCENT)
        T.move_to(DOWN * 0.7)
        with self.voiceover(file="s3_13", text="Y and z give the same six and four, so the total obeys it too. Six times the answer two steps back, "
                            "minus four times the answer four steps back.") as tracker:
            self.play(TransformFromCopy(ch, T), run_time=tracker.duration * 0.4)

        chk = MathTex(r"T(6) = 6 \cdot 104 - 4 \cdot 20 = ", "544", r"\ \checkmark", font_size=50)
        chk[1].set_color(GOOD)
        chk[2].set_color(GOOD)
        chk.move_to(DOWN * 2.2)
        with self.voiceover(file="s3_14", text="Check it. Six times one hundred four, minus four times twenty, "
                            "is five hundred forty-four.") as tracker:
            self.play(Write(chk), run_time=tracker.duration * 0.7)

        # ================================================================
        # Part D - the golden ratio
        # ================================================================
        quad = MathTex(r"\lambda^2 = 6\lambda - 4", font_size=60).move_to(UP * 1.0)
        root = MathTex(r"\lambda = 3 + \sqrt{5}", "=", r"2\,\varphi^2", font_size=76).move_to(DOWN * 0.4)
        root[2].set_color(TARGET_COLOR)
        phi = MathTex(r"\varphi = \tfrac{1+\sqrt5}{2} \approx 1.618", font_size=44, color=MUTED)\
            .move_to(DOWN * 1.8)
        with self.voiceover(file="s3_15", text="Solve that equation, and you get three plus the square root of "
                            "five. That is two times the golden ratio squared.") as tracker:
            self.play(FadeOut(VGroup(ch_name, chk)), ReplacementTransform(ch, quad),
                      T.animate.scale(0.6).move_to(UP * 2.4), run_time=tracker.duration * 0.25)
            self.play(Write(root[0]), run_time=tracker.duration * 0.25)
            self.play(Write(root[1:]), FadeIn(phi), run_time=tracker.duration * 0.3)

        vals = totals(12)
        dots = MathTex(r"20", r"\to", "104", r"\to", "544", r"\to", "2848", r"\to", "14912", font_size=50)
        dots.arrange(RIGHT, buff=0.55).move_to(DOWN * 0.1)
        rat = VGroup(*[Text(f"×{vals[k + 2] / vals[k]:.3f}", font_size=26, color=TARGET_COLOR)
                       .next_to(dots[2 * i + 1], UP, buff=0.35) for i, k in enumerate((1, 3, 5, 7))])
        lim = MathTex(r"2\varphi^2 \approx 5.236", font_size=56, color=TARGET_COLOR).move_to(DOWN * 1.7)
        with self.voiceover(file="s3_16", text="So every two jumps, the count is multiplied by about five point "
                            "two three six. The golden ratio lives in your phone.") as tracker:
            self.play(FadeOut(VGroup(quad, root, phi)), FadeIn(dots), run_time=tracker.duration * 0.2)
            self.play(LaggedStart(*[FadeIn(r, shift=DOWN * 0.1) for r in rat], lag_ratio=0.4),
                      run_time=tracker.duration * 0.35)
            self.play(Write(lim), run_time=tracker.duration * 0.25)

        # ================================================================
        # Part E - and so does Fibonacci
        # ================================================================
        seq = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]
        fib = VGroup(*[Text(str(v), font_size=40, weight=BOLD) for v in seq]).arrange(RIGHT, buff=0.42)\
            .move_to(UP * 1.1)
        with self.voiceover(file="s3_17", text="And where there is a golden ratio, there is Fibonacci. Each number "
                            "is the sum of the two before it.") as tracker:
            self.play(FadeOut(VGroup(dots, rat, lim)), run_time=tracker.duration * 0.12)
            self.play(LaggedStart(*[FadeIn(f, shift=UP * 0.2) for f in fib], lag_ratio=0.15),
                      run_time=tracker.duration * 0.6)

        skip = [4, 6, 8, 10]
        f_rule = MathTex(r"34 = 3 \cdot 13 - 5", font_size=56, color=TARGET_COLOR).move_to(DOWN * 0.3)
        with self.voiceover(file="s3_18", text="Take every second one. Five, thirteen, thirty-four. Each is three "
                            "times the last, minus the one before.") as tracker:
            self.play(*[f.animate.set_color(TARGET_COLOR) if k in skip else f.animate.set_opacity(0.25)
                        for k, f in enumerate(fib)], run_time=tracker.duration * 0.35)
            self.play(Write(f_rule), run_time=tracker.duration * 0.4)

        k_rule = MathTex(r"544 = 6 \cdot 104 - 4 \cdot 20", font_size=56, color=NUM_COLOR)\
            .move_to(DOWN * 1.9)
        arr = Arrow(f_rule.get_bottom(), k_rule.get_top(), buff=0.12, color=MUTED, stroke_width=4)
        arr_t = Text("double at every step", font_size=26, color=MUTED).next_to(arr, RIGHT, buff=0.25)
        with self.voiceover(file="s3_19", text="Now double at every step. Three becomes six, one becomes four. It "
                            "is exactly the keypad's rule.") as tracker:
            self.play(GrowArrow(arr), FadeIn(arr_t), run_time=tracker.duration * 0.3)
            self.play(Write(k_rule), run_time=tracker.duration * 0.45)

        table = VGroup(*[MathTex(str(t), "=", str(p), r"\times", str(f), font_size=54)
                         for t, p, f in ((20, 4, 5), (104, 8, 13), (544, 16, 34), (2848, 32, 89))])
        for r in table:
            r[4].set_color(TARGET_COLOR)
        table.arrange(DOWN, buff=0.35).move_to(DOWN * 0.6)
        for r in table:                                 # line up the equal signs
            r.shift(RIGHT * (0 - r[1].get_x()))
        forever = Text("same start + same rule  =  same numbers, forever", font_size=30, weight=BOLD)\
            .move_to(DOWN * 3.0)
        with self.voiceover(file="s3_20", text="Same start, same rule. So they are the same numbers, "
                            "forever.") as tracker:
            self.play(FadeOut(VGroup(f_rule, arr, arr_t, k_rule)),
                      fib.animate.scale(0.75).move_to(UP * 1.6), run_time=tracker.duration * 0.2)
            self.play(LaggedStart(*[FadeIn(r, shift=UP * 0.15) for r in table], lag_ratio=0.25),
                      run_time=tracker.duration * 0.4)
            self.play(FadeIn(forever), run_time=tracker.duration * 0.25)
        self.wait(0.4)
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
