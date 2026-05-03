from manim import *

class Getters(Scene):
    def construct(self): # getters, 
        rect = Rectangle(color=WHITE, height=3, width=2.5).to_edge(UL)
        circ= Circle().to_edge(DOWN)
        arrow = always_redraw(lambda: 
                              Line(
                                  start = rect.get_bottom(), end = circ.get_top(), buff=0.2
                                  ).add_tip())

        self.play(Create(VGroup(rect, circ, arrow)))
        self.wait()
        self.play(rect.animate.to_edge(UR), circ.animate.scale(0.5), run_time = 4)

class Updaters(Scene):
    def construct(self):
        num = MathTex("ln2")
        box = always_redraw(lambda: SurroundingRectangle(num, color=BLUE, fill_opacity = 0.4, fill_color=RED, buff = 2))
        name = always_redraw(lambda: Text("George").next_to(box, DOWN, buff=0.25))
        self.play(Create(VGroup(num, box, name)))
        self.play(num.animate.shift(RIGHT*2), run_time=2)
        self.wait()