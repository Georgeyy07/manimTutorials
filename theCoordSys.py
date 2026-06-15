from manim import * # <- also imports numpy

'''
Manims Canvas is 14 units wide
and 8 units tall
Centered at ORIGIN
Everything is a numpy array [x, y, z], in 2D ignore it
'''

class CoordScenes(Scene):
    def construct(self):
        # ORIGIN = [0, 0, 0]
        # UP = [0, 1, 0]
        # LEFT = [-1, 0, 0] < - already built in manim
        # RIGHT = [1, 0, 0]

        # DIAGONALS
        # UL = [-1, 1, 0] # OR JUST UP + LEFT
        # UR, DL, DR
        ax = Axes(
            x_range = [-5, 5, 1],
            y_range = [-5, 5, 1],
            x_length = 10,
            y_length = 10,
        )

        plane = NumberPlane() # in manim you 'hire' the shape
        self.add(plane) # then add it

        # .shift(direction) - moves obj relative to where it currently is
        circle = Circle()
        circle.shift(RIGHT * 3)
        circle.shift(UP * 2)
        self.add(circle) # you gotta move it then add
        self.wait(2)

        # .to_edge(direction) - snaps to the edge with a small buffer
        title = Text("Hello George", color=YELLOW)
        title.to_edge(DOWN)
        self.add(title)
        self.wait(2) # <- most important fucker, everything appears after it

        # .move_to(point) - moves pt to exact coord
        circle.move_to([3,3,0])
        self.wait(2)