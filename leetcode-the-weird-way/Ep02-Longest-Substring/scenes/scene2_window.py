"""
Episode 2 - Longest Substring Without Repeating Characters | Scene 2: The normal solution
(brute force -> sliding window -> the jump with max)

Render from the project root (Manim-Videos/):
    make scene EP=02 S=2          # quick preview, 480p
    make scene EP=02 S=2 Q=h      # final quality, 1080p60
"""
from manim import *
from manim_voiceover import VoiceoverScene

from style import *
from voice import RecordedVoice
from lss import *

S = "abcabcbb"

PY_CODE = '''class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        last = {}
        left = best = 0
        for right, ch in enumerate(s):
            if ch in last:
                left = max(left, last[ch] + 1)
            last[ch] = right
            best = max(best, right - left + 1)
        return best'''


class SlidingWindow(VoiceoverScene):
    def construct(self):
        self.camera.background_color = BG
        self.set_speech_service(RecordedVoice())

        header = section_header("2 · The normal solution")
        cells, indices = char_cells(S, size=0.95, font_size=46)
        row = VGroup(cells, indices).move_to(UP * 0.9)

        # ================================================================
        # Part A - brute force
        # ================================================================
        brute = Text("Brute force", font_size=34, weight=BOLD)\
            .next_to(header, DOWN, aligned_edge=LEFT, buff=0.4)
        counter_label = Text("substrings checked:", font_size=28, color=MUTED)
        counter = Integer(0, font_size=40)
        counter_group = VGroup(counter_label, counter).arrange(RIGHT, buff=0.25)\
            .move_to(DOWN * 0.6)
        subs = [(i, j) for i in range(len(S)) for j in range(i, len(S))]

        with self.voiceover(file="s2_01", text="The brute force way: check every substring.") as tracker:
            self.play(FadeIn(header, shift=RIGHT * 0.3), FadeIn(brute), FadeIn(row),
                      FadeIn(counter_group), run_time=0.8)
            win = window_box(cells, 0, 0, color=MUTED)
            self.add(win)
            shown = subs[:14]
            step = max((tracker.duration - 0.8) * 0.9 / len(shown), 0.08)
            for k, (i, j) in enumerate(shown):
                self.play(Transform(win, window_box(cells, i, j, color=MUTED)),
                          counter.animate.set_value(k + 1), run_time=step)

        formula = MathTex(r"\underbrace{\tfrac{n(n+1)}{2}}_{\text{substrings}}", r"\times",
                          r"\underbrace{O(n)}_{\text{check}}", r"=", r"O(n^3)", font_size=50)
        formula[4].set_color(ACCENT)
        formula.next_to(counter_group, DOWN, buff=0.5)
        too_slow = Text("Too slow.", font_size=38, color=ACCENT, weight=BOLD)\
            .next_to(formula, RIGHT, buff=0.6)
        with self.voiceover(file="s2_02", text="There are about n squared over two of them, and "
                            "checking each one costs up to n more. Too slow.") as tracker:
            self.play(counter.animate.set_value(len(subs)), Transform(
                win, window_box(cells, 0, len(S) - 1, color=MUTED)), run_time=0.6)
            self.play(Write(formula), run_time=tracker.duration * 0.55)
            self.play(FadeIn(too_slow, scale=1.4), run_time=tracker.duration * 0.2)

        # ================================================================
        # Part B - the sliding window with a set
        # ================================================================
        smart = Text("Sliding window", font_size=34, weight=BOLD).move_to(brute, aligned_edge=LEFT)

        def r_ptr(k):
            tri = Triangle(color=TARGET_COLOR, fill_opacity=1).scale(0.13).rotate(PI)
            tri.next_to(cells[k], UP, buff=0.12)
            lbl = Text("right", font_size=22, color=TARGET_COLOR).next_to(tri, UP, buff=0.06)
            return VGroup(tri, lbl)

        def l_ptr(k, color=GOOD):
            tri = Triangle(color=color, fill_opacity=1).scale(0.13)
            tri.next_to(indices[k], DOWN, buff=0.1)
            lbl = Text("left", font_size=22, color=color).next_to(tri, DOWN, buff=0.06)
            return VGroup(tri, lbl)

        # fixed labels; only the value after "=" changes
        win_label = Text("window =", font_size=32, font=MONO)\
            .move_to(DOWN * 1.4).to_edge(LEFT, buff=1.2)
        best_label = Text("best =", font_size=32, font=MONO)\
            .move_to(DOWN * 1.4).to_edge(RIGHT, buff=1.8)

        def seen_text(letters, conflict=None):
            inner = ", ".join(letters) if letters else ""
            t = Text("{" + inner + "}", font_size=32, font=MONO)
            if conflict is not None:
                c = Text(f"+ {conflict} ?", font_size=32, font=MONO, color=ACCENT)
                t = VGroup(t, c).arrange(RIGHT, buff=0.3)
            return t.next_to(win_label, RIGHT, buff=0.25)

        def best_text(b):
            return Text(str(b), font_size=32, font=MONO, color=TARGET_COLOR)\
                .next_to(best_label, RIGHT, buff=0.25)

        state = {"L": 0, "R": 0, "best": 0}
        Lp, Rp = l_ptr(0), r_ptr(0)
        seen = seen_text([])
        best = best_text(0)

        def show(left, right, conflict=False, best_v=None, rt=0.5):
            color = ACCENT if conflict else GOOD
            letters = list(S[left:right]) if conflict else list(S[left:right + 1])
            anims = [Transform(win, window_box(cells, left, right, color=color)),
                     Transform(Lp, l_ptr(left)), Transform(Rp, r_ptr(right)),
                     Transform(seen, seen_text(letters, S[right] if conflict else None))]
            if best_v is not None and best_v != state["best"]:
                anims.append(Transform(best, best_text(best_v)))
                state["best"] = best_v
            self.play(*anims, run_time=rt)

        with self.voiceover(file="s2_03", text="The better idea is a window that slides.") as tracker:
            self.play(FadeOut(VGroup(counter_group, formula, too_slow)),
                      ReplacementTransform(brute, smart), run_time=0.5)
            self.play(Transform(win, window_box(cells, 0, 2)), run_time=tracker.duration * 0.25)
            self.play(Transform(win, window_box(cells, 3, 5)), run_time=tracker.duration * 0.25)

        with self.voiceover(file="s2_04", text="Two pointers, left and right, and a set of the "
                            "letters inside the window.") as tracker:
            self.play(Transform(win, window_box(cells, 0, 0)), run_time=0.4)
            self.play(FadeIn(Lp, shift=UP * 0.2), FadeIn(Rp, shift=DOWN * 0.2),
                      run_time=tracker.duration * 0.35)
            seen.become(seen_text(["a"]))
            best.become(best_text(1))
            state["best"] = 1
            self.play(FadeIn(win_label), FadeIn(seen), FadeIn(best_label), FadeIn(best),
                      run_time=tracker.duration * 0.3)

        with self.voiceover(file="s2_05", text="Move right one step at a time, and add the new "
                            "letter.") as tracker:
            show(0, 1, best_v=2, rt=tracker.duration * 0.5)

        with self.voiceover(file="s2_06", text="a, b, c. Window of size three.") as tracker:
            show(0, 2, best_v=3, rt=tracker.duration * 0.5)

        with self.voiceover(file="s2_07", text="Now the next letter is a, and a is already in "
                            "the set.") as tracker:
            show(0, 3, conflict=True, rt=tracker.duration * 0.4)
            arc = twin_arc(cells, 0, 3, color=ACCENT, width=5)
            self.play(Create(arc), run_time=tracker.duration * 0.3)

        with self.voiceover(file="s2_08", text="So we shrink from the left until the old a is "
                            "gone.") as tracker:
            self.play(FadeOut(arc), run_time=0.3)
            show(1, 3, rt=tracker.duration * 0.5)

        # fast-forward the rest: (left, right, conflict, best)
        rest = [(1, 4, True), (2, 4, False), (2, 5, True), (3, 5, False),
                (3, 6, True), (4, 6, True), (5, 6, False),
                (5, 7, True), (6, 7, True), (7, 7, False)]
        with self.voiceover(file="s2_09", text="Then keep going, and remember the best size we "
                            "have seen.") as tracker:
            step = tracker.duration * 0.9 / len(rest)
            for left, right, c in rest:
                show(left, right, conflict=c, rt=step)

        lin = VGroup(Text("each letter enters once, leaves once  →", font_size=30),
                     MathTex(r"O(n)", font_size=52, color=GOOD)).arrange(RIGHT, buff=0.3)\
            .move_to(DOWN * 2.7)
        with self.voiceover(file="s2_10", text="Every letter enters the window once and leaves it "
                            "once, so this is linear.") as tracker:
            self.play(Indicate(VGroup(best_label, best), color=TARGET_COLOR), run_time=tracker.duration * 0.3)
            self.play(FadeIn(lin, shift=UP * 0.2), run_time=tracker.duration * 0.4)

        # ================================================================
        # Part C - the jump version
        # ================================================================
        jump = Text("Jump with last[ch]", font_size=34, weight=BOLD).move_to(smart, aligned_edge=LEFT)
        with self.voiceover(file="s2_11", text="There is a faster version. Instead of shrinking one "
                            "step at a time, remember where each letter was last seen,") as tracker:
            self.play(FadeOut(lin), FadeOut(seen), FadeOut(win_label), ReplacementTransform(smart, jump),
                      run_time=0.5)
            self.play(Transform(win, window_box(cells, 0, 3, color=ACCENT)),
                      Transform(Lp, l_ptr(0)), Transform(Rp, r_ptr(3)), run_time=0.6)
            arc = twin_arc(cells, 0, 3, color=ACCENT, width=5)
            last_lbl = Text("last[a] = 0", font_size=30, font=MONO, color=ACCENT)\
                .move_to(DOWN * 1.4).to_edge(LEFT, buff=1.2)
            self.play(Create(arc), FadeIn(last_lbl), run_time=tracker.duration * 0.4)

        with self.voiceover(file="s2_12", text="and jump left straight past it.") as tracker:
            # 'a' at 3 -> left jumps to 0 + 1
            self.play(Transform(Lp, l_ptr(1)), Transform(win, window_box(cells, 1, 3)),
                      FadeOut(arc), run_time=tracker.duration * 0.3)
            # later: 'b' at 6, last[b] = 4 -> left jumps 3 -> 5 in one move
            self.play(Transform(Lp, l_ptr(3)), Transform(Rp, r_ptr(6)),
                      Transform(win, window_box(cells, 3, 6, color=ACCENT)),
                      Transform(last_lbl, Text("last[b] = 4", font_size=30, font=MONO,
                                               color=ACCENT).move_to(last_lbl, aligned_edge=LEFT)),
                      run_time=tracker.duration * 0.25)
            arc = twin_arc(cells, 4, 6, color=ACCENT, width=5)
            self.add(arc)
            self.play(Transform(Lp, l_ptr(5)), Transform(win, window_box(cells, 5, 6)),
                      FadeOut(arc), run_time=tracker.duration * 0.3)

        code = Code(code_string=PY_CODE, language="python", formatter_style="monokai",
                    background="window",
                    background_config={"fill_color": "#161B22", "stroke_color": MUTED},
                    paragraph_config={"font": MONO, "font_size": 24})
        code.scale_to_fit_width(min(code.width, 11.5)).move_to(DOWN * 0.2)
        lines = code.code_lines
        hl = SurroundingRectangle(lines[6], color=TARGET_COLOR, buff=0.08,
                                  corner_radius=0.06, stroke_width=3)
        with self.voiceover(file="s2_13", text="That is the famous line: left equals max of left, "
                            "and last of ch plus one.") as tracker:
            self.play(FadeOut(VGroup(row, win, Lp, Rp, last_lbl, best_label, best)), run_time=0.5)
            self.play(FadeIn(code, shift=UP * 0.3), run_time=tracker.duration * 0.35)
            self.play(Create(hl), run_time=tracker.duration * 0.3)

        # ---- The abba trap ---------------------------------------------
        A = "abba"
        cells, indices = char_cells(A, size=1.1, font_size=52)
        row = VGroup(cells, indices).move_to(UP * 0.9)
        why = Text("Why the max?", font_size=34, weight=BOLD).move_to(jump, aligned_edge=LEFT)
        with self.voiceover(file="s2_14", text="Why the max? Try a, b, b, a.") as tracker:
            self.play(FadeOut(code), FadeOut(hl), ReplacementTransform(jump, why), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.3) for c in cells], lag_ratio=0.15),
                      FadeIn(indices), run_time=tracker.duration * 0.5)

        Lp, Rp = l_ptr(2), r_ptr(3)
        win = window_box(cells, 2, 3)
        arc = twin_arc(cells, 0, 3, color=MUTED, width=4)
        info = VGroup(Text("left = 2", font_size=30, font=MONO, color=GOOD),
                      Text("last[a] = 0", font_size=30, font=MONO, color=MUTED))\
            .arrange(RIGHT, buff=1.0).move_to(DOWN * 1.5)
        with self.voiceover(file="s2_15", text="At the last a, its old copy is at index zero, but "
                            "left is already at two.") as tracker:
            self.play(FadeIn(Lp), FadeIn(Rp), Create(win), run_time=tracker.duration * 0.3)
            self.play(Create(arc), FadeIn(info), run_time=tracker.duration * 0.4)

        ghost = l_ptr(1, color=ACCENT)
        bad = window_box(cells, 1, 3, color=ACCENT)
        bb = twin_arc(cells, 1, 2, color=ACCENT, width=5)
        oops = Text("left = 0 + 1 = 1  →  two b's  ✗", font_size=30, font=MONO, color=ACCENT)\
            .move_to(DOWN * 2.4)
        with self.voiceover(file="s2_16", text="Without the max, left would jump backwards, and "
                            "the window would contain two b's.") as tracker:
            self.play(Transform(Lp, ghost), Transform(win, bad), run_time=tracker.duration * 0.35)
            self.play(Create(bb), FadeIn(oops), run_time=tracker.duration * 0.35)

        fix = MathTex(r"\max(2,\; 0+1) = 2", font_size=48, color=GOOD).move_to(oops)
        big = Text("But why does it work?", font_size=44, weight=BOLD, color=TARGET_COLOR)\
            .move_to(DOWN * 2.4)
        with self.voiceover(file="s2_17", text="So we add a max, and it works. But why does it "
                            "work? Most people stop here. We will not.") as tracker:
            self.play(Transform(Lp, l_ptr(2)), Transform(win, window_box(cells, 2, 3)),
                      FadeOut(bb), ReplacementTransform(oops, fix), run_time=tracker.duration * 0.3)
            self.play(FadeOut(fix), FadeIn(big, scale=1.2), run_time=tracker.duration * 0.3)

        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
