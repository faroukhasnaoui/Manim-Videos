"""
Episode 4 - Knight Dialer | Scene 2: The usual solution (dynamic programming)

Render from the project root (Manim-Videos/):
    make scene EP=04 S=2          # quick preview, 480p
    make scene EP=04 S=2 Q=h      # final quality, 1080p60
"""
from manim import *
from manim_voiceover import VoiceoverScene

from style import *
from voice import RecordedVoice
from kd import *


PY_CODE = '''class Solution:
    def knightDialer(self, n: int) -> int:
        M = 10**9 + 7
        jumps = [[4, 6], [6, 8], [7, 9], [4, 8], [3, 9, 0],
                 [], [1, 7, 0], [2, 6], [1, 3], [2, 4]]
        count = [1] * 10
        for _ in range(n - 1):
            count = [sum(count[p] for p in jumps[key]) % M
                     for key in range(10)]
        return sum(count) % M'''


class DynamicProgramming(VoiceoverScene):
    def construct(self):
        self.camera.background_color = BG
        self.set_speech_service(RecordedVoice())
        header = section_header("2 · The usual solution")
        title = Text("Dynamic programming", font_size=34, weight=BOLD)
        pad = Keypad(center=[-3.6, -0.5, 0], step=1.4)
        edges = pad.make_edges(width=3).set_opacity(0.45)
        px = 0.6
        panel_at(title, px, 2.6)
        C = counts_by_length(4)

        with self.voiceover(file="s2_01", text="The usual way is dynamic programming.") as tracker:
            self.play(FadeIn(header, shift=RIGHT * 0.3), FadeIn(title), FadeIn(pad.group), FadeIn(edges),
                      run_time=tracker.duration * 0.6)

        # small digit labels stay next to the keys; the big number inside becomes the count
        tags = VGroup(*[Text(str(d), font_size=18, color=MUTED)
                        .move_to(pad.at(d) + np.array([-0.5, 0.42, 0])) for d in range(10)])
        vals = VGroup(*[pad.value(d, C[0][d]) for d in range(10)])
        mean = panel_at(Text("on each key:\nhow many numbers end here", font_size=30,
                             line_spacing=0.8), px, 1.6)
        with self.voiceover(file="s2_02", text="On every key, store how many numbers end there. For length "
                            "one, that is one each.") as tracker:
            self.play(FadeIn(mean), *[Transform(pad.keys[d][1], tags[d]) for d in range(10)],
                      run_time=tracker.duration * 0.4)
            self.play(FadeIn(vals), run_time=tracker.duration * 0.3)

        def key_ring(d, color):
            return Circle(radius=pad.r + 0.07, color=color, stroke_width=5).move_to(pad.at(d))\
                .set_z_index(5)

        src = VGroup(*[key_ring(d, NUM_COLOR) for d in JUMPS[4]])
        dst = key_ring(4, TARGET_COLOR)
        rec = panel_at(MathTex(r"\text{new}[4]", "=", r"\text{old}[3] + \text{old}[9] + \text{old}[0]",
                               font_size=42), px, 0.6)
        rec[0].set_color(TARGET_COLOR)
        rec[2].set_color(NUM_COLOR)
        with self.voiceover(file="s2_03", text="For one more jump, each key adds up its neighbours. Key four "
                            "gets three, nine and zero.") as tracker:
            self.play(Create(dst), run_time=tracker.duration * 0.2)
            self.play(LaggedStart(*[Create(s) for s in src], lag_ratio=0.3), Write(rec),
                      run_time=tracker.duration * 0.6)

        tot = panel_at(MathTex("n = 1:", r"\ \text{total}", "=", "10", font_size=46), px, -0.7)
        tot[3].set_color(TARGET_COLOR)

        def step(k, rt):
            nonlocal vals, tot
            new = VGroup(*[pad.value(d, C[k][d], color=MUTED if C[k][d] == 0 else WHITE)
                           for d in range(10)])
            t2 = panel_at(MathTex(f"n = {k + 1}:", r"\ \text{total}", "=", str(sum(C[k])),
                                  font_size=46), px, -0.7)
            t2[3].set_color(TARGET_COLOR)
            self.play(FadeOut(vals, scale=0.6), FadeIn(new, scale=1.3), FadeOut(tot), FadeIn(t2),
                      run_time=rt)
            vals, tot = new, t2

        with self.voiceover(file="s2_04", text="Do it for every key. Length two gives twenty.") as tracker:
            self.play(FadeOut(VGroup(src, dst)), FadeIn(tot), run_time=tracker.duration * 0.3)
            step(1, tracker.duration * 0.45)
        with self.voiceover(file="s2_05", text="Length three, forty-six. Length four, one hundred and "
                            "four.") as tracker:
            step(2, tracker.duration * 0.35)
            self.wait(tracker.duration * 0.12)
            step(3, tracker.duration * 0.35)

        code = code_block(PY_CODE, max_w=11.0, max_h=4.6).move_to(DOWN * 0.1)
        with self.voiceover(file="s2_06", text="Here is the code.") as tracker:
            self.play(FadeOut(VGroup(pad.group, edges, vals, tot, rec, mean, title)),
                      run_time=tracker.duration * 0.35)
            self.play(FadeIn(code, shift=UP * 0.3), run_time=tracker.duration * 0.5)

        hl = line_box(code, 6, 8)
        cost = VGroup(Text("n = 5000:  4,999 rounds", font_size=32),
                      MathTex("O(n)", font_size=50, color=ACCENT)).arrange(RIGHT, buff=0.5)\
            .next_to(code, DOWN, buff=0.35)
        with self.voiceover(file="s2_07", text="One round for every jump. So for five thousand, about five "
                            "thousand rounds.") as tracker:
            self.play(Create(hl), run_time=tracker.duration * 0.35)
            self.play(FadeIn(cost, shift=UP * 0.2), run_time=tracker.duration * 0.35)

        with self.voiceover(file="s2_08", text="It works, and LeetCode accepts it. But it tells you "
                            "nothing about the numbers.") as tracker:
            self.play(hl.animate.set_stroke(opacity=0.3), run_time=tracker.duration * 0.4)
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.7)
