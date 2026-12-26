"""
Episode 2 - Longest Substring Without Repeating Characters | Scene 5: Honest verdict + outro

Render from the project root (Manim-Videos/):
    make scene EP=02 S=5          # quick preview, 480p
    make scene EP=02 S=5 Q=h      # final quality, 1080p60
"""
from manim import *
from manim_voiceover import VoiceoverScene

from style import *
from voice import RecordedVoice
from lss import *


def card(title, width=5.2, height=3.0, color=MUTED):
    box = RoundedRectangle(width=width, height=height, corner_radius=0.2,
                           stroke_color=color, stroke_width=2,
                           fill_color="#161B22", fill_opacity=1)
    t = Text(title, font_size=32, weight=BOLD).move_to(box.get_top() + DOWN * 0.45)
    return VGroup(box, t)


class Outro(VoiceoverScene):
    def construct(self):
        self.camera.background_color = BG
        self.set_speech_service(RecordedVoice())

        header = section_header("5 · What the math gave us")

        # ================================================================
        # Part A - honest verdict
        # ================================================================
        left = card("Sliding window")
        right = card("Staircase")
        cards = VGroup(left, right).arrange(RIGHT, buff=1.0).move_to(UP * 0.8)
        vs = Text("vs", font_size=32, color=MUTED).move_to(cards)
        question = Text("faster?", font_size=40, color=TARGET_COLOR).next_to(cards, DOWN, buff=0.5)
        for c in (left, right):
            c.add(MathTex(r"O(n)", font_size=60, color=GOOD).move_to(c[0].get_center() + DOWN * 0.3))

        with self.voiceover(file="s5_01", text="So, is the staircase faster than the sliding "
                            "window?") as tracker:
            self.play(FadeIn(header, shift=RIGHT * 0.3), run_time=0.5)
            self.play(FadeIn(left, shift=RIGHT * 0.3), FadeIn(right, shift=LEFT * 0.3),
                      FadeIn(vs), run_time=tracker.duration * 0.4)
            self.play(FadeIn(question, scale=1.3), run_time=tracker.duration * 0.3)

        same = MathTex(r"=", font_size=72, color=TARGET_COLOR).move_to(vs)
        no = Text("No. It is the same algorithm.", font_size=38, color=TARGET_COLOR,
                  weight=BOLD).move_to(question)
        with self.voiceover(file="s5_02", text="No. It is the same algorithm.") as tracker:
            self.play(ReplacementTransform(vs, same), ReplacementTransform(question, no),
                      run_time=tracker.duration * 0.5)

        faster = Text("faster code", font_size=40, color=MUTED)
        explained = Text("understanding", font_size=40, color=GOOD, weight=BOLD)
        gave = Text("The math gave us", font_size=40)
        line1 = VGroup(gave, faster).arrange(RIGHT, buff=0.3).move_to(DOWN * 2.6)
        strike = Line(faster.get_left(), faster.get_right(), color=ACCENT, stroke_width=5)
        with self.voiceover(file="s5_03", text="This time, the math did not make the code faster. "
                            "It explained it.") as tracker:
            self.play(FadeOut(no), FadeIn(line1, shift=UP * 0.2), run_time=tracker.duration * 0.3)
            self.play(Create(strike), run_time=tracker.duration * 0.15)
            final = VGroup(gave.copy(), explained.copy()).arrange(RIGHT, buff=0.3).move_to(line1)
            explained.move_to(final[1])
            self.play(FadeOut(VGroup(faster, strike), shift=UP * 0.3),
                      gave.animate.move_to(final[0]), FadeIn(explained, shift=UP * 0.3),
                      run_time=tracker.duration * 0.3)

        memo = Text("left = max(left, last[ch] + 1)", font_size=36, font=MONO).move_to(UP * 1.4)
        memo[5:8].set_color(TARGET_COLOR)
        board = Board(8, origin=[-2.0, -3.3, 0], ux=0.55, uy=0.33)
        st = staircase(prev_array("abcabcbb"))
        mini = VGroup(board.diagonal(), board.stairs(st))
        see = Text("memorise  →  see", font_size=32, color=MUTED).next_to(memo, DOWN, buff=0.3)
        with self.voiceover(file="s5_04", text="Instead of memorising a max, you can see why it has "
                            "to be there.") as tracker:
            self.play(FadeOut(VGroup(cards, same, gave, explained)), run_time=0.5)
            self.play(FadeIn(memo), run_time=tracker.duration * 0.25)
            self.play(FadeIn(see), Create(mini), run_time=tracker.duration * 0.45)

        # ================================================================
        # Part B - the prime teaser
        # ================================================================
        fun = Text("One more weird way", font_size=34, weight=BOLD, color=TARGET_COLOR)\
            .next_to(header, DOWN, aligned_edge=LEFT, buff=0.4)
        with self.voiceover(file="s5_05", text="Here is one more weird way, just for fun.") as tracker:
            self.play(FadeOut(VGroup(memo, see, mini)), FadeIn(fun, shift=DOWN * 0.2),
                      run_time=tracker.duration * 0.6)

        W = "abca"
        cells, _ = char_cells(W, size=1.1, font_size=50)
        cells.move_to(UP * 1.2)
        primes = {"a": 2, "b": 3, "c": 5}
        plabels = VGroup(*[MathTex(str(primes[ch]), font_size=48, color=TARGET_COLOR)
                           .next_to(cells[k], DOWN, buff=0.3) for k, ch in enumerate(W)])
        with self.voiceover(file="s5_06", text="Give every letter its own prime number. a is two, b "
                            "is three, c is five.") as tracker:
            self.play(FadeIn(cells[:3]), run_time=tracker.duration * 0.25)
            self.play(LaggedStart(*[FadeIn(plabels[k], shift=DOWN * 0.2) for k in range(3)],
                                  lag_ratio=0.4), run_time=tracker.duration * 0.55)

        p1 = MathTex(r"\text{abc}", r"\;\to\;", r"2 \cdot 3 \cdot 5 = 30", font_size=48)
        p1.move_to(DOWN * 1.2)
        with self.voiceover(file="s5_07", text="Multiply the primes of a substring.") as tracker:
            self.play(Write(p1), run_time=tracker.duration * 0.6)

        p2 = MathTex(r"\text{abca}", r"\;\to\;", r"2 \cdot 3 \cdot 5 \cdot 2 = 60 = ",
                     r"2^2", r"\cdot 3 \cdot 5", font_size=48)
        p2[3].set_color(ACCENT)
        p2.next_to(p1, DOWN, buff=0.45)
        ok = Text("no prime twice ✓", font_size=28, color=GOOD).next_to(p1, RIGHT, buff=0.4)
        bad = Text("✗", font_size=36, color=ACCENT).next_to(p2, RIGHT, buff=0.3)
        with self.voiceover(file="s5_08", text="The substring has no repeats exactly when no prime "
                            "appears twice in that product.") as tracker:
            self.play(FadeIn(ok), run_time=tracker.duration * 0.2)
            self.play(FadeIn(cells[3]), FadeIn(plabels[3]),
                      cells[3][1].animate.set_color(ACCENT), cells[0][1].animate.set_color(ACCENT),
                      run_time=tracker.duration * 0.2)
            self.play(Write(p2), run_time=tracker.duration * 0.35)
            self.play(FadeIn(bad, scale=1.5), run_time=tracker.duration * 0.15)

        ftoa = Text("unique prime factorisation", font_size=32, color=TARGET_COLOR)
        huge = MathTex(r"\text{50{,}000 letters} \Rightarrow \text{a number with thousands of digits}",
                       font_size=36, color=MUTED)
        fact = VGroup(ftoa, huge).arrange(DOWN, buff=0.3).move_to(DOWN * 1.6)
        with self.voiceover(file="s5_09", text="That is unique prime factorisation. But the products "
                            "get huge, so it stays a fun fact.") as tracker:
            self.play(FadeOut(VGroup(p1, p2, ok, bad)), run_time=0.4)
            self.play(FadeIn(ftoa, shift=UP * 0.2), run_time=tracker.duration * 0.3)
            self.play(FadeIn(huge), run_time=tracker.duration * 0.3)

        # ---- Trapping Rain Water: the same staircase --------------------
        H = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]
        u = 0.62
        base = np.array([-3.7, -2.9, 0])
        bars = VGroup(*[Rectangle(width=u, height=max(h, 0.001) * u, stroke_width=1,
                                  stroke_color=WHITE, fill_color=MUTED, fill_opacity=0.8)
                        .move_to(base + RIGHT * u * (k + 0.5) + UP * h * u / 2)
                        for k, h in enumerate(H)])
        lmax = [max(H[:k + 1]) for k in range(len(H))]
        rmax = [max(H[k:]) for k in range(len(H))]
        water = VGroup(*[Rectangle(width=u, height=(min(lmax[k], rmax[k]) - H[k]) * u,
                                   stroke_width=0, fill_color=NUM_COLOR, fill_opacity=0.5)
                         .move_to(base + RIGHT * u * (k + 0.5)
                                  + UP * (H[k] + min(lmax[k], rmax[k])) * u / 2)
                         for k in range(len(H)) if min(lmax[k], rmax[k]) > H[k]])
        pts = [base + UP * lmax[0] * u]
        for k in range(1, len(H)):
            pts += [base + RIGHT * u * k + UP * lmax[k - 1] * u, base + RIGHT * u * k + UP * lmax[k] * u]
        pts.append(base + RIGHT * u * len(H) + UP * lmax[-1] * u)
        stair = VMobject(color=STAIR_COLOR, stroke_width=5).set_points_as_corners(pts)
        rain = VGroup(bars, water, stair)
        rain_title = Text("Trapping Rain Water", font_size=32, weight=BOLD)\
            .next_to(rain, UP, buff=0.4)
        rain_note = Text("running maximum again", font_size=26, color=STAIR_COLOR)\
            .next_to(rain_title, DOWN, buff=0.15)
        with self.voiceover(file="s5_10", text="Running maximums like this staircase show up in "
                            "other problems too, like Trapping Rain Water.") as tracker:
            self.play(FadeOut(VGroup(cells, plabels, fact, fun)), run_time=0.5)
            self.play(FadeIn(rain_title), LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars],
                                                      lag_ratio=0.05),
                      run_time=tracker.duration * 0.35)
            self.play(FadeIn(water), Create(stair), FadeIn(rain_note),
                      run_time=tracker.duration * 0.4)

        # ================================================================
        # Part C - call to action
        # ================================================================
        sub_box = RoundedRectangle(width=4.2, height=1.1, corner_radius=0.2,
                                   stroke_width=0, fill_color=ACCENT, fill_opacity=1)
        sub_text = Text("SUBSCRIBE", font_size=40, weight=BOLD).move_to(sub_box)
        subscribe = VGroup(sub_box, sub_text).move_to(UP * 1.2)
        with self.voiceover(file="s5_11", text="If you liked seeing a problem as a picture, "
                            "subscribe.") as tracker:
            self.play(FadeOut(VGroup(rain, rain_title, rain_note, header), shift=UP * 0.3),
                      run_time=0.6)
            self.play(FadeIn(subscribe, scale=0.7), run_time=tracker.duration * 0.3)
            # pulse: button turns white and grows, text turns red so it stays readable
            self.play(sub_box.animate.set_fill(WHITE).scale(1.1),
                      sub_text.animate.set_color(ACCENT).scale(1.1),
                      run_time=tracker.duration * 0.15)
            self.play(sub_box.animate.set_fill(ACCENT).scale(1 / 1.1),
                      sub_text.animate.set_color(WHITE).scale(1 / 1.1),
                      run_time=tracker.duration * 0.15)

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
        with self.voiceover(file="s5_12", text="And tell me in the comments which problem you want "
                            "to see solved the weird way next.") as tracker:
            self.play(FadeIn(bubble, shift=UP * 0.3), run_time=tracker.duration * 0.35)
            self.play(Indicate(bubble_text[1], color=TARGET_COLOR, scale_factor=1.15),
                      run_time=tracker.duration * 0.3)

        end_title = Text("Longest Substring", font_size=64, weight=BOLD)
        end_sub = Text("Episode 2 · LeetCode, the weird way", font_size=30, color=MUTED)
        end_card = VGroup(end_title, end_sub).arrange(DOWN, buff=0.3)
        with self.voiceover(file="s5_13", text="See you in the next one.") as tracker:
            self.play(FadeOut(VGroup(subscribe, bubble)), run_time=0.5)
            self.play(FadeIn(end_card, scale=0.9), run_time=max(tracker.duration - 0.5, 0.6))

        self.wait(1.0)
        self.play(FadeOut(end_card), run_time=1.0)
