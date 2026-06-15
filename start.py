from manim import * 

class MyScene(Scene):
    def construct(self):
        # code goes here
        text = Text("Hello, Manim!")
        self.play(Write(text))
        self.wait(2)

        # ALSO HOW TO CLEAR WHOLE SCREEN QUICKLY
        # could do self.remove() self.unwrite, self.fadeout()
        # OR FOR EVERYTHING: self.play(*[FadeOut(mob) for mob in self.mobjects])

# to render: manim -pql start.py MyScene
# -p = preview after render
# -q = quality (l = low, m = medium, h = high) low good for testing


if __name__ == "__main__":    
    scene = MyScene()
    scene.render()