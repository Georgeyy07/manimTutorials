from manim import *
import numpy as np

'''
WEEK 3: Graping and coordinate planes
Days 15-17
axes, NumberPlane, and plotting functions
axes - clean coord system, best for calculus graphs
numberplane - adds a grid behind the axes, 
best for lin alg and geometry
'''

class Graphing(Scene):
    def construct(self):

        # how to put js a idle graph in there

        # axes - clean coord system best for calculus graphs
        # NumberPlane - adds a grind behind the axes, best for lin alg and geometry
        ax = Axes(
            x_range = [-3, 3, 1], # [min, max, increment step]
            y_range = [-2, 6, 1],
            x_length=8, # how wide in screen
            y_length = 5, 
            axis_config={"include_numbers": True, "color": GREY,},
            tips=False # no arrowheads
        )
        self.add(ax)
        self.wait(2)

        # plotting a func
        parabola = ax.plot(
            lambda x: x**2,
            color=YELLOW,
            x_range = [-3, 3], # comma not needed here its more of a coder practice(makes adding new args easier)
        )
        
        #self.play(GrowFromCenter(parabola)) # create is also a nice animation for it
        #self.wait(2)

        # labelling the graph
        curve_label = ax.get_graph_label(
            parabola, 
            label= ("f(x) = x^2"),
            x_val = 2, # where along the curve to put the label
            direction=UR,
        )
        self.play(Create(curve_label))
        self.wait(1)

        # axis labels
        axis_labels = ax.get_axis_labels(x_label="x", y_label="y")
        self.play(Create(axis_labels))
        self.wait(2)

        # plotting multiple curves (im using numpy)
        sin_curve = ax.plot(lambda x: np.sin(x), color=BLUE) # numpy as np
        cos_curve = ax.plot(lambda x: np.cos(x), color=RED) # numpy as np
        tan_curve = ax.plot(lambda x: np.tan(x), color=GREEN) # numpy as np
        self.play(Create(sin_curve))
        self.play(Create(cos_curve))
        self.play(Create(tan_curve))

        self.wait(4)

        self.play(*[FadeOut(mob) for mob in self.mobjects])
        self.wait(1)

        # NumberPlane 
        plane = NumberPlane(
            x_range=[-7, 7], # no increment just size
            y_range=[-6, 6],
            background_line_style={
                "stroke_color": RED,
                "stroke_width": 1,
                "stroke_opacity": 1,
            }
        )
        self.play(Create(plane))
        self.wait(2)