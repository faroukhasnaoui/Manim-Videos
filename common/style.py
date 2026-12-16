"""Shared channel style: colours and helpers used by every scene."""
from manim import *

BG = "#0E1117"
NUM_COLOR = "#58C4DD"      # array values / exponents
TARGET_COLOR = "#FFD166"   # target and results
ACCENT = "#EF476F"         # "wrong" / crossed out
GOOD = "#06D6A0"           # "correct" / accepted
MUTED = "#8B949E"
MONO = "Monospace"


def array_boxes(values, color=NUM_COLOR, size=1.0, font_size=36):
    """Row of square cells, each holding a number, with indices underneath.
    Returns (cells, indices); cells[k] = VGroup(square, number)."""
    cells = VGroup()
    for v in values:
        box = Square(side_length=size, stroke_color=WHITE, stroke_width=2)
        num = Text(str(v), font_size=font_size, color=color).move_to(box)
        cells.add(VGroup(box, num))
    cells.arrange(RIGHT, buff=0)
    indices = VGroup(*[
        Text(str(i), font_size=22, color=MUTED).next_to(c, DOWN, buff=0.15)
        for i, c in enumerate(cells)
    ])
    return cells, indices


def section_header(text):
    """Small label in the top-left corner naming the part of the video."""
    return Text(text, font_size=28, color=MUTED).to_corner(UL, buff=0.5)
