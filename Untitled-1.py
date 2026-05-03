from manim import *

class Pith(Scene):
    def construct(self): # what you have to do so far what every scene needs
        sq = Square(side_length=5, stroke_color=GREEN, fill_color=BLUE, fill_opacity=0.75)

        self.play(Create(sq), run_time = 3)
        self.wait()