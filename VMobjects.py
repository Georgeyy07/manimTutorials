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
        c = Circle(radius=1)
        sq = Square(side_length=2)
        tri = Triangle() # <- Equilateral triangle
        rect = Rectangle(width=2, height=4, color=BLUE)
        hex = RegularPolygon(6) # hexagon, 5 is pentagon
        penta = RegularPolygon(5)
        line = Line(LEFT * 2, RIGHT * 2)
        arrow = Arrow(LEFT, RIGHT)
        dot = Dot(ORIGIN)

        # styling shapes


        self.add(c)
        self.wait()
        self.add(sq)
        self.wait(2)
        self.add(tri)
        self.wait(2)
        self.add(penta)
        self.wait(2)
        self.add(line)
        self.wait(2)
        self.add(arrow)
        self.wait(2)
        self.add(dot)
        self.wait(2)
