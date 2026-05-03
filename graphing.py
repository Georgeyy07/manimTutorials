from manim import *

class Graphing(Scene):
    def construct(self):
        plane = NumberPlane(x_range=[-4, 4, 2], x_length=7, y_range=[0, 16, 4], y_length=8).to_edge(DOWN).add_coordinates()
        parab = plane.get_graph(lambda x: x**2, x_range=[-4, 4], color=GREEN)

        area=plane.get_riemann_rectangles(graph=parab, x_range=[-2, 3], dx=0.2, stroke_width=0.1, color=WHITE)

        labels=plane.get_axis_labels(x_label="x", y_label="y")
        self.play(DrawBorderThenFill(plane))
        self.play(Create(VGroup(parab, labels)))
        self.wait()
