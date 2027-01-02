"""The revision maps as pictures for the students, one class per video. No voice, not a scene file.

Render from the project root (Manim-Videos/):
    make map SERIES=engmath EP=01 V=1.1      # -> 01-Arithmetic/output/1.1-Integers/
"""
from manim import *

from style import *
from arith import *


class MapPage(Scene):
    video = 0

    def construct(self):
        self.camera.background_color = BG
        self.add(RevisionMap(self.video).shown)
        title = REVISION[self.video][0].replace("\n", " ")
        name = f"1.{self.video} · {title}" if self.video else "· Course map"
        foot = Text(f"Arithmetic {name}   |   Farouk Hasnaoui   "
                    "|   @farouk.hasnaoui", font_size=22, color=MUTED)
        self.add(foot.move_to([0, -3.65, 0]))


class Map0(MapPage):
    video = 0


class Map1(MapPage):
    video = 1


class Map2(MapPage):
    video = 2


class Map3(MapPage):
    video = 3


class Map4(MapPage):
    video = 4


class Map5(MapPage):
    video = 5
