'''
Every shape in Manim is a
VMobject - a vector path 
has two layers, the stroke(exterior)
 and the fill(interior)
'''

from manim import *

class myShapes(Scene):
    def construct(self):
        # Creating Shapes
        # c = Circle(radius=1)
        # sq = Square(side_length=2)
        # tri = Triangle() # <- Equilateral triangle
        # rect = Rectangle(width=2, height=4, color=BLUE)
        # hex = RegularPolygon(6) # hexagon, 5 is pentagon
        # penta = RegularPolygon(5)
        # line = Line(LEFT * 2, RIGHT * 2)
        # arrow = Arrow(LEFT, RIGHT)
        # dot = Dot(ORIGIN)

        # # styling shapes
        # c.set_fill(RED, opacity=0.5)
        # sq.set_stroke(GREEN, width=5)
        # # or can initialize in constructor
        # c = Circle(radius = 1, color=RED, fill_opacity=0.5)

        # self.add(c)
        # self.wait()
        # self.add(sq)
        # self.wait(2)
        # self.add(tri)
        # self.wait(2)
        # self.add(penta)
        # self.wait(2)
        # self.add(line)
        # self.wait(2)
        # self.add(arrow)
        # self.wait(2)
        # self.add(dot)
        # self.wait(2)

        # making manim logo with newfound knowledge

        # circle
        c = Circle(radius=1)
        c.set_fill(color=GREEN, opacity=1).set_stroke(color=GREEN)
        self.add(c)
        c.move_to([-1,-1,0]) # now dir to put it more down
        self.wait(2)
        '''
        Opacity works like this:
        opacity = 0 - completely invisible
        opacity = 0.5 - partially visible
        opacity = 1 - solid, the same
        only thru 0-1
        '''

        # the big M complete opacity
        bigM = Text("M", font_size=175, stroke_color=WHITE)
        bigM.move_to([-1.5,0.25,0])
        self.add(bigM)
        self.wait(2)

        # triangle
        tr = Triangle()
        self.add(tr)
        tr.set_fill(color=RED, opacity=1).set_stroke(color=RED)
        tr.move_to([1,-1.5,0])
        self.wait(2)

        # rect
        sq = Square(2)
        self.add(sq)
        sq.set_fill(color=DARK_BLUE, opacity=1).set_stroke(color=DARK_BLUE) 
        sq.move_to([1, 0,0])
        self.wait(2)

        # good enough

