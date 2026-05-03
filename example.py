from manim import *

# A simple Manim scene
class HelloSquare(Scene):
    def construct(self):
        # Create a blue square
        square = Square(color=BLUE, fill_opacity=0.5)
        
        # Create text
        text = Text("Hello, Manim!", font_size=48)
        text.next_to(square, DOWN)

        # Animate the square and text
        self.play(Create(square))
        self.play(Write(text))
        self.play(square.animate.rotate(PI / 4))
        self.play(FadeOut(square), FadeOut(text))
