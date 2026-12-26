"""
Episode 2 - Longest Substring Without Repeating Characters | Scene 4: The staircase solution
(code -> it IS the sliding window -> the max on the picture -> pigeonhole bonus)

Render from the project root (Manim-Videos/):
    make scene EP=02 S=4          # quick preview, 480p
    make scene EP=02 S=4 Q=h      # final quality, 1080p60
"""
from manim import *
from manim_voiceover import VoiceoverScene

from style import *
from voice import RecordedVoice
from lss import *

PY_CODE = '''class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        last = {}
        stairs = -1
        best = 0
        for j, ch in enumerate(s):
            stairs = max(stairs, last.get(ch, -1))
            best = max(best, j - stairs)
            last[ch] = j
        return best'''


class StaircaseSolution(VoiceoverScene):
    def construct(self):
        self.camera.background_color = BG
        self.set_speech_service(RecordedVoice())

        header = section_header("4 · The staircase solution")
        code = Code(code_string=PY_CODE, language="python", formatter_style="monokai",
                    background="window",
                    background_config={"fill_color": "#161B22", "stroke_color": MUTED},
                    paragraph_config={"font": MONO, "font_size": 26})
        code.scale_to_fit_width(min(code.width, 11.5)).move_to(UP * 0.4)
        lines = code.code_lines

        def box(*ids, color=TARGET_COLOR):
            return SurroundingRectangle(VGroup(*[lines[i] for i in ids]), color=color,
                                        buff=0.08, corner_radius=0.06, stroke_width=3)

        def note(text, color):
            return Text(text, font_size=30, color=color).next_to(code, DOWN, buff=0.45)

        with self.voiceover(file="s4_01", text="Now the code.") as tracker:
            self.play(FadeIn(header, shift=RIGHT * 0.3), run_time=0.4)
            self.play(FadeIn(code, shift=UP * 0.3), run_time=max(tracker.duration - 0.5, 0.6))

        hl = box(5)
        n1 = note("one pass over the string", WHITE)
        with self.voiceover(file="s4_02", text="We walk through the string once.") as tracker:
            self.play(Create(hl), FadeIn(n1), run_time=tracker.duration * 0.5)

        n2 = note("last[ch] = height of the next dot of ch", NUM_COLOR)
        with self.voiceover(file="s4_03", text="A dictionary remembers the last index of every "
                            "letter, so we know each dot's height.") as tracker:
            self.play(Transform(hl, box(2, color=NUM_COLOR)), Transform(n1, n2),
                      run_time=tracker.duration * 0.35)
            self.play(Transform(hl, box(8, color=NUM_COLOR)), run_time=tracker.duration * 0.35)

        n3 = note("stairs = running maximum of the dot heights", STAIR_COLOR)
        with self.voiceover(file="s4_04", text="The staircase is the running maximum of those "
                            "heights.") as tracker:
            self.play(Transform(hl, box(6, color=STAIR_COLOR)), Transform(n1, n3),
                      run_time=tracker.duration * 0.5)

        n4 = note("j - stairs = the gap", GAP_COLOR)
        with self.voiceover(file="s4_05", text="And the answer is the biggest gap.") as tracker:
            self.play(Transform(hl, box(7, color=GAP_COLOR)), Transform(n1, n4),
                      run_time=tracker.duration * 0.5)

        cx = VGroup(MathTex(r"O(n)", font_size=56, color=GOOD),
                    Text("time", font_size=28, color=MUTED)).arrange(RIGHT, buff=0.25)
        cx.next_to(code, DOWN, buff=0.4)
        with self.voiceover(file="s4_06", text="Three lines inside the loop. Linear time.") as tracker:
            self.play(Transform(hl, box(6, 7, 8, color=WHITE)), FadeOut(n1),
                      run_time=tracker.duration * 0.4)
            self.play(FadeIn(cx, scale=1.3), run_time=tracker.duration * 0.35)

        # ================================================================
        # Part B - the reveal: it is the sliding window
        # ================================================================
        with self.voiceover(file="s4_07", text="Now look closely.") as tracker:
            self.play(FadeOut(hl), FadeOut(cx),
                      code.animate.scale(0.52).next_to(header, DOWN, buff=0.3).set_x(0), run_time=tracker.duration * 0.7)

        rename = MathTex(r"\text{left}", r"=", r"\text{stairs}", r"+ 1", font_size=60)
        rename[0].set_color(GOOD)
        rename[2].set_color(STAIR_COLOR)
        rename.move_to(DOWN * 0.05)
        with self.voiceover(file="s4_08", text="If we call staircase plus one left...") as tracker:
            self.play(Write(rename), run_time=tracker.duration * 0.6)

        def mono(t, color=WHITE, size=28):
            return Text(t, font_size=size, font=MONO, color=color)

        old1 = mono("stairs = max(stairs, last.get(ch, -1))", STAIR_COLOR)
        new1 = mono("left = max(left, last[ch] + 1)", GOOD)
        old2 = mono("best = max(best, j - stairs)", STAIR_COLOR)
        new2 = mono("best = max(best, j - left + 1)", GOOD)
        olds = VGroup(old1, old2).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        news = VGroup(new1, new2).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        olds.move_to(DOWN * 1.35)
        news.move_to(DOWN * 2.75)
        arrow = Arrow(olds.get_bottom(), news.get_top(), buff=0.08, color=MUTED, stroke_width=3)
        with self.voiceover(file="s4_09", text="this is exactly the sliding window jump.") as tracker:
            self.play(rename.animate.scale(0.75), run_time=0.4)
            self.play(TransformFromCopy(lines[6], old1), TransformFromCopy(lines[7], old2),
                      run_time=tracker.duration * 0.3)
            self.play(GrowArrow(arrow), TransformFromCopy(olds, news),
                      run_time=tracker.duration * 0.35)
            # a Transform re-splits the target's glyphs, so swap in a clean copy
            # before indexing letters (the "max" box below)
            fresh = VGroup(mono("left = max(left, last[ch] + 1)", GOOD),
                           mono("best = max(best, j - left + 1)", GOOD))\
                .arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(news)
            self.remove(news)
            self.add(fresh)
            news = fresh
            new1 = fresh[0]

        allalong = Text("The sliding window was a staircase all along.", font_size=36,
                        weight=BOLD, color=TARGET_COLOR).move_to(DOWN * 0.05)
        with self.voiceover(file="s4_10", text="The sliding window was a staircase all along.") as tracker:
            self.play(FadeOut(rename), FadeIn(allalong, scale=1.1), run_time=tracker.duration * 0.6)

        mx = new1[5:8]   # "max" (Text drops spaces: l,e,f,t,=,m,a,x)
        mx_box = SurroundingRectangle(mx, color=TARGET_COLOR, buff=0.06)
        never = Text("max = a staircase never goes down", font_size=32, color=TARGET_COLOR)\
            .move_to(allalong)
        with self.voiceover(file="s4_11", text="And the max? It is just the rule that a staircase "
                            "never goes down.") as tracker:
            self.play(Create(mx_box), mx.animate.set_color(TARGET_COLOR),
                      run_time=tracker.duration * 0.35)
            self.play(ReplacementTransform(allalong, never), run_time=tracker.duration * 0.4)

        # ================================================================
        # Part C - abba on the picture
        # ================================================================
        A = "abba"
        prev = prev_array(A)          # [-1, -1, 1, 0]
        st = staircase(prev)          # [-1, -1, 1, 1]
        board = Board(4, origin=[-4.8, -3.3, 0], ux=1.1, uy=0.68, ymax=3.5)
        axes = board.axes(x_label="position", y_label="prev")
        cells, idx = char_cells(A, size=1.1, font_size=48)
        crow = VGroup(cells, idx).move_to([board.p(1.5, 0)[0], 1.75, 0])
        dots = VGroup(*[board.dot(k, v, color=MUTED if v < 0 else NUM_COLOR, radius=0.13)
                        for k, v in enumerate(prev)])
        diag = board.diagonal()
        stair = board.stairs(st, extend=0.5)
        px = 0.8

        def panel(mob, y):
            if mob.width > 6.0:
                mob.scale_to_fit_width(6.0)
            return mob.move_to([0, y, 0]).align_to([px, 0, 0], LEFT)

        with self.voiceover(file="s4_12", text="Back to a, b, b, a.") as tracker:
            self.play(FadeOut(VGroup(code, olds, news, arrow, never, mx_box)), run_time=0.5)
            self.play(FadeIn(crow), FadeIn(axes), run_time=tracker.duration * 0.35)
            self.play(LaggedStart(*[TransformFromCopy(cells[k][1], dots[k]) for k in range(4)],
                                  lag_ratio=0.2), Create(diag), Create(stair),
                      run_time=tracker.duration * 0.45)

        ring = Circle(radius=0.25, color=TARGET_COLOR, stroke_width=4).move_to(dots[3])
        arc = twin_arc(cells, 0, 3, color=TARGET_COLOR, width=4)
        info = VGroup(MathTex(r"\text{prev}[3] = 0", font_size=40, color=NUM_COLOR),
                      MathTex(r"\text{stairs so far} = 1", font_size=40, color=STAIR_COLOR))\
            .arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        panel(info, 1.4)
        with self.voiceover(file="s4_13", text="The last a has a twin at zero, but the staircase is "
                            "already at one.") as tracker:
            self.play(Create(arc), Create(ring), FadeIn(info[0]), run_time=tracker.duration * 0.4)
            self.play(FadeIn(info[1]), Indicate(stair, color=WHITE), run_time=tracker.duration * 0.4)

        # what would happen without the max: the line drops to the dot
        wrong = VMobject(color=ACCENT, stroke_width=4).set_points_as_corners(
            [board.p(3, 1), board.p(3, 0), board.p(3.5, 0)])
        wrong = DashedVMobject(wrong, num_dashes=10)
        wrong_gap = board.gap(3, 0).set_color(ACCENT).set_stroke(width=6).set_opacity(0.6)
        wrong_txt = VGroup(Text("without max: drops to 0", font_size=28, color=ACCENT),
                           Text('gap 3 → "bba"  ✗', font_size=28, color=ACCENT))\
            .arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        panel(wrong_txt, -0.1)
        right_gap = board.gap(3, 1)
        right_txt = VGroup(Text("with max: stays flat", font_size=28, color=GOOD),
                           Text('gap 2 → "ba"  ✓', font_size=28, color=GOOD))\
            .arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        panel(right_txt, -1.4)
        with self.voiceover(file="s4_14", text="That dot is below the staircase, so the staircase "
                            "stays flat. That is the max doing its job.") as tracker:
            self.play(Create(wrong), FadeIn(wrong_gap), FadeIn(wrong_txt),
                      run_time=tracker.duration * 0.3)
            self.play(FadeIn(right_gap), FadeIn(right_txt), stair.animate.set_stroke(width=8),
                      run_time=tracker.duration * 0.3)
            self.play(FadeOut(wrong), FadeOut(wrong_gap), stair.animate.set_stroke(width=5),
                      run_time=tracker.duration * 0.2)

        # ================================================================
        # Part D - complexity + pigeonhole bonus
        # ================================================================
        cplx = VGroup(
            VGroup(MathTex(r"O(n)", font_size=60, color=GOOD),
                   Text("time", font_size=30, color=MUTED)).arrange(RIGHT, buff=0.3),
            VGroup(MathTex(r"O(\min(n,\ |\Sigma|))", font_size=60, color=GOOD),
                   Text("memory", font_size=30, color=MUTED)).arrange(RIGHT, buff=0.3),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.5).move_to(UP * 0.3)
        sigma = Text("|Σ| = number of different characters", font_size=26, color=MUTED)\
            .next_to(cplx, DOWN, buff=0.5)
        with self.voiceover(file="s4_15", text="Time is linear. Memory is the number of distinct "
                            "characters.") as tracker:
            self.play(FadeOut(VGroup(crow, axes, dots, diag, stair, ring, arc, info, right_gap,
                                     wrong_txt, right_txt)), run_time=0.5)
            self.play(FadeIn(cplx[0], shift=UP * 0.2), run_time=tracker.duration * 0.3)
            self.play(FadeIn(cplx[1], shift=UP * 0.2), FadeIn(sigma),
                      run_time=tracker.duration * 0.35)

        bonus = Text("Bonus: the pigeonhole principle", font_size=36, weight=BOLD,
                     color=TARGET_COLOR).next_to(header, DOWN, aligned_edge=LEFT, buff=0.4)
        with self.voiceover(file="s4_16", text="One bonus, from the pigeonhole principle.") as tracker:
            self.play(FadeOut(VGroup(cplx, sigma)), FadeIn(bonus, shift=DOWN * 0.2),
                      run_time=tracker.duration * 0.6)

        # five holes, six letters
        holes = VGroup(*[VGroup(RoundedRectangle(width=1.2, height=1.4, corner_radius=0.12,
                                                 stroke_color=MUTED, stroke_width=2),
                                Text(ch, font_size=26, color=MUTED))
                         for ch in "abcde"]).arrange(RIGHT, buff=0.35)
        for h in holes:
            h[1].next_to(h[0], DOWN, buff=0.12)
        holes.move_to(DOWN * 1.5)
        W = "abcdea"
        wcells, _ = char_cells(W, size=0.85, font_size=40)
        wcells.move_to(UP * 0.9)
        wlbl = Text("window of 6 letters", font_size=26, color=MUTED).next_to(wcells, UP, buff=0.2)
        with self.voiceover(file="s4_17", text="If there are only five different letters, a window "
                            "of six must repeat one of them.") as tracker:
            self.play(FadeIn(holes), FadeIn(wcells), FadeIn(wlbl), run_time=tracker.duration * 0.25)
            moves = []
            for k, ch in enumerate(W):
                h = holes["abcde".index(ch)][0]
                target = h.get_center() + (UP * 0.3 if k < 5 else DOWN * 0.3)
                moves.append(wcells[k][1].animate.move_to(target).set_color(
                    ACCENT if ch == "a" and k == 5 else NUM_COLOR))
            self.play(LaggedStart(*moves, lag_ratio=0.2), run_time=tracker.duration * 0.45)
            self.play(holes[0][0].animate.set_stroke(ACCENT, width=4),
                      wcells[0][1].animate.set_color(ACCENT), run_time=tracker.duration * 0.15)

        bound = VGroup(Text("95 printable characters", font_size=32),
                       MathTex(r"\Rightarrow", font_size=48),
                       MathTex(r"\text{answer} \le 95", font_size=52, color=TARGET_COLOR))\
            .arrange(RIGHT, buff=0.35).move_to(UP * 0.2)
        with self.voiceover(file="s4_18", text="LeetCode strings use at most ninety-five printable "
                            "characters, so the answer is never more than ninety-five.") as tracker:
            self.play(FadeOut(VGroup(holes, wcells, wlbl)), run_time=0.5)
            self.play(FadeIn(bound[0]), run_time=tracker.duration * 0.25)
            self.play(FadeIn(bound[1:]), run_time=tracker.duration * 0.35)

        brute = VGroup(Text("brute force only looks 95 letters ahead:", font_size=30),
                       MathTex(r"O(95\,n) = O(n)", font_size=52, color=GOOD))\
            .arrange(DOWN, buff=0.3).next_to(bound, DOWN, buff=0.8)
        with self.voiceover(file="s4_19", text="That means even brute force only has to look "
                            "ninety-five letters ahead. Linear, with a big constant.") as tracker:
            self.play(FadeIn(brute[0], shift=UP * 0.2), run_time=tracker.duration * 0.35)
            self.play(Write(brute[1]), run_time=tracker.duration * 0.4)

        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
