from manim import *

class boxmovement(Scene):
    def construct(self):
        box = Rectangle(stroke_color=YELLOW, fill_color=YELLOW, fill_opacity=0.5, height=1, width=1)

        axes = Axes(
            x_range=[-10, 10, 1], #from 0 to 10 with step size of 1
            y_range=[-10, 10, 1],
            axis_config={"include_tip": True} # arrow tips
        )
        axes.add_coordinates()

        self.add(axes, box) #add grid n axes first so they appear behind box
        self.play(box.animate.shift(RIGHT*2), run_time=2)
        self.play(box.animate.shift(LEFT*2+UP*2), run_time=2)
        self.play(box.animate.shift(UL), run_time=2)

class FittingObjects(Scene):
    def construct(self):
        
        axes = Axes(x_range=[-7,7,1], y_range=[-4,4,1],
                   x_length=6, y_length=6)
        axes.to_edge(LEFT, buff=0.5)
        
        circle = Circle(stroke_width=6, stroke_color=YELLOW,
                       fill_color=RED_C, fill_opacity=0.8)
        circle.set_width(2).to_edge(DR, buff=0)
        
        triangle = Triangle(stroke_color=ORANGE, stroke_width=10,
                           fill_color=GREY).set_height(2).shift(DOWN*3+RIGHT*3)
        
        self.play(Write(axes))
        self.play(DrawBorderThenFill(circle))
        self.play(circle.animate.set_width(1))
        self.play(Transform(circle, triangle), run_time=3) # < - how to morph one shape into another

class Updater(Scene):
    def construct(self):
        Rectangle = RoundedRectangle(stroke_width=6, stroke_color=YELLOW, width=4.5, height = 2).shift(UP*3+LEFT*4)
        mathtext = MathTex("\\frac{d}{dx}e^{x}=e^{x}").scale(2).shift(DOWN*2+RIGHT*3).set_color_by_gradient(GREEN, PINK).set_height(1.5)
        mathtext.move_to(Rectangle.get_center()) 
        mathtext.add_updater(lambda x : mathtext.move_to(Rectangle.get_center()))
        # latex iis add updater, lambda on its ones is always redraw

        self.play(FadeIn(Rectangle))
        self.play(Write(mathtext))
        self.play(Rectangle.animate.shift(RIGHT*1.5+DOWN*5), run_time=3)
        self.play(Rectangle.animate.shift(LEFT*1.5+UP*5), run_time=3)
        self.wait()
        mathtext.clear_updaters() # stop the number from following the rectangle
        self.play(Rectangle.animate.shift((DR)), FadeOut(mathtext))


class Tuto4(Scene):
    def construct(self):
        
        r = ValueTracker(0.5) #tracks the value of the radius
        
        circle = always_redraw(lambda : # adding the updater but you cant not always redraw anymore
            Circle(radius = r.get_value(), stroke_color = YELLOW,
            stroke_width = 5))
        
        line_radius = always_redraw(lambda : # start at center of cirlce, end at the bottom
            Line(start = circle.get_center(), end = circle.get_bottom(), stroke_color = RED_B, stroke_width = 10)
        )
        
        line_circumference = always_redraw(lambda :
            Line(stroke_color = YELLOW, stroke_width = 5
            ).set_length(2 * r.get_value() * PI).next_to(circle, DOWN, buff=0.2)
        )
        
        triangle = always_redraw(lambda :
            Polygon(circle.get_top(), circle.get_left(), circle.get_right(), fill_color = GREEN_C)
        )
        
        self.play(LaggedStart(
            Create(circle), DrawBorderThenFill(line_radius), DrawBorderThenFill(triangle),
            run_time = 4, lag_ratio = 0.75
        ))
        self.play(ReplacementTransform(circle.copy(), line_circumference), run_time = 2)
        self.play(r.animate.set_value(2), run_time = 5) # zoom in animation