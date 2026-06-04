# Day 8-10: MathTex - Rendering Equations
# Using Latex and Mathematical Expressions

# Whats the difference?

from manim import *

class animationDemo(Scene):
    def construct(self):
        t1 = Tex("some $x^{2^{3^4}}$ text")
        t1.move_to([3, 2, 0])
        self.play(Write(t1))
        
        self.wait(2)
        eq = MathTex(r"\int_0^\infty e^{-x^2}\, dx = \frac{\sqrt{\pi}}{2}")
        # mathtex should be used for math mode, best for equations, always use r " " strings to avoid escape issues 
        eq.scale(1.2)
        self.play(Write(eq))
        self.wait(2)
        # this is sick
        self.play(Unwrite(t1)) # exact opposite of write, unwrite
        self.wait(1)
        self.play(Unwrite(eq))

        # multi argument MathTex
        eq4 = MathTex(r"f(x)", r"=", r"x^2", r"-", r"3x")
        eq4.move_to([-1, -2, 0])
        eq4[2].set_color(YELLOW) # <- would be x^2
        self.wait(1)
        self.play(Write(eq4))
        self.wait(1)
        

        # coloring with substrings_to_isolate is the cleaner way for most cases
        eq = MathTex(
        r"E = mc^2",
        substrings_to_isolate=["E", "m", "c"]
        )   
        eq.set_color_by_tex("E", YELLOW)
        eq.set_color_by_tex("m", RED) # can easily isolate like this
        eq.set_color_by_tex("c", BLUE)
        eq.move_to([2, 1, 0])
        self.play(Write(eq))
        self.wait(1)
        self.play(Unwrite(eq))


        # braces and annotation
        eq3 = MathTex(r"ax^2 + 2ab + b^2")
        self.play(Write(eq3))

        br = Brace(eq3, DOWN) # like the little { } but pointing down
        label = br.get_text("Perfect Square Trinomial")
        self.play(Write(br), FadeIn(label))
        self.wait(1)

        self.play(*[FadeOut(obj) for obj in self.mobjects]) # how to unwrite everything
        # however use FadeOut and Unwrite, depending on the obj
        # self.clear() is a brute force method, that absolutely clears everything
        # but it has no animation so it looks bad

        self.wait(1)
        self.play(Create(eq3))
        box = SurroundingRectangle(eq3, color="YELLOW", buff=0.15) # eq gotta be manually put inside tho
        self.play(Create(box))
        self.wait(1)

        # not too shabby!!!