from manim import *

class Pith(Scene):
    def construct(self): # what you have to do so far what every scene needs
        sq = RoundedRectangle(
            corner_radius=5, stroke_color=GREEN, fill_color=BLUE, fill_opacity=0.75)

        self.play(Create(sq), run_time = 3)
        self.wait()

class Testing(Scene):
    def construct(self):
        name = Text("Amedee").to_edge(UL, buff=0.5)
        sq = Square(side_length=0.5, fill_color="GREEN", fill_opacity = 0.5).shift(LEFT*3)
        tri = Triangle().scale(0.6).to_edge(DR) 

        self.play(Write(name))
        self.play(DrawBorderThenFill(sq), run_time = 2)
        self.play(Unwrite(name))
        self.play(Create(tri))
        self.wait(1)

        self.play(name.animate.to_edge(UR), run_time=2)
        self.play(sq.animate.scale(2), tri.animate.to_edge(DL), run_time = 3)
        self.wait()