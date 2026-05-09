from manim import * 

class MyScene(Scene):
    def construct(self):
        # code goes here
        text = Text("Hello, Manim!")
        self.play(Write(text))
        self.wait(2)

# to render: manim -pql start.py MyScene

if __name__ == "__main__":    
    scene = MyScene()
    scene.render()