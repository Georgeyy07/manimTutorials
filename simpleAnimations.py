from manim import *

'''
Teaching how to run animations 
each call = a new chunk of video
self.wait(n) adds n seconds of still footage
'''

class animationDemo(Scene):
    def construct(self):
        c = Circle(radius=1, color=BLUE)
        self.play(Create(c)) 
        self.wait(1)
        self.play(FadeOut(c)) # CREATE AND FADE OUT

        hey = Text("whats up duck")
        self.play(Write(hey))
        self.wait(1)
        self.play(FadeIn(hey)) # WRITE AND FADE IN

        self.play(GrowFromCenter(c))
        self.wait(1) # GROWFROMCENTER

        c.set_fill(color=RED, opacity=1)
        self.play(DrawBorderThenFill(c))
        self.wait(1)
        self.play(Indicate(c, color=BLUE_C))
        self.wait(1) #DRAWBORDERTHENFILL AND INDICATE

        self.clear() # CLEARS ENTIRE BOARD
        self.wait(1)

        a = Circle(radius=1, color=BLUE_D)
        a.shift([2, 0, 0])
        self.add(a) # PLAY IS FOR ANIMATIONS, ADD IS JUST FOR ADDING THE SHAPE
        self.wait(1)
        b = Circle(radius=3, color=RED_B)
        b.shift([-2, 0, 0])
        self.add(b)
        self.wait(1)
        self.play(ReplacementTransform(a, b))
        self.wait(1)
        b.set_color(PURPLE) # REPLACEMENT TRANSFORM
        self.wait(1)

        self.clear()
        self.add(a)
        a.move_to([2, 0, 0])
        self.add(b)
        b.move_to([-2, 0, 0])
        self.play(Transform(a, b)) # TRANSFORM
        self.wait(1)
        self.clear()

        self.add(c)
        self.add(a)
        self.play( # SELF.PLAY, MULTIPLE CALLS
            c.animate.move_to([2, 0, 0]),
            a.animate.move_to([-5, 5, 0]), # YOU NEED COMMAS
            ReplacementTransform(a, c), # dont need self.play as its already there, but everything inside has to be an animation
            run_time = 5   # tells manim how long the animation should last
        ) 
        p1 = Circle(radius=4)
        p2 = Square(4)
        
        self.wait(1)
        p2.move_to([3, 3, 0])
        self.play(Indicate(p2))

        self.add(p1)
        self.play(GrowFromCenter(p1.set_stroke(color=PURPLE)))
        
        
'''
Create(obj) - draws the stroke of the shape progessively 
Write(obj) - traces letters one by one. Best for Text and MathTex
FadeOut(obj) - opacity from 1 to 0
FadeIn(obj) - opacity from 0 to 1
Like transitions^
GrowFromCenter(obj) - scales from 0 to full size from its center, LOOKS GREAT FOR CIRCLES AND DOTS
Indicate(obj) - briefly scales up and flashes to draw attention 
ReplacementTransform(a, b) - morphs a into b, removes a, adds b, work with b afterward
Transform(a, b) - morphs a to look like b, but a stays in the scene graph, work with a afterward
self.play(), you can run multiple animations on it at once, just pass it inside the call
.animate - any method call on .animate becomes an animation, but it has to be added still
'''