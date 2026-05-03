from manim import *

class ForLoopExplained(Scene):
    def construct(self):
        self.camera.background_color = "#0b0b0b"

        # --- Intro title ---
        title = Text("How a for-loop works", color=YELLOW).scale(0.9)
        self.play(Write(title), run_time=1)
        self.wait(0.3)
        self.play(title.animate.to_edge(UP))

        # --- Write code using Text (since Code style not supported) ---
        code_text = Text(
            "for i in range(5):\n    print(i)",
            font="Consolas",
            color=WHITE
        ).scale(0.6).next_to(title, DOWN).shift(LEFT*2.5)
        self.play(Write(code_text), run_time=1)
        self.wait(0.3)

        # --- Visual representation of the loop ---
        numbers = VGroup(
            *[Circle(radius=0.3, color=BLUE, fill_opacity=0.6) for _ in range(5)]
        ).arrange(RIGHT, buff=0.6).shift(DOWN * 1.5)

        labels = VGroup(
            *[Text(str(i)).scale(0.7).move_to(numbers[i]) for i in range(5)]
        )

        group = VGroup(numbers, labels)
        self.play(FadeIn(group, shift=UP * 0.3))

        pointer = Arrow(UP, DOWN, buff=0.2, color=YELLOW)
        pointer.next_to(numbers[0], UP)
        self.play(GrowArrow(pointer))

        # --- Animate each iteration ---
        for i in range(5):
            self.play(
                pointer.animate.next_to(numbers[i], UP),
                numbers[i].animate.set_fill(GREEN, 0.9),
                run_time=0.7,
            )
            txt = Text(f"i = {i}", color=YELLOW).next_to(code_text, RIGHT)
            self.play(Write(txt), run_time=0.4)
            self.play(FadeOut(txt), run_time=0.2)

        # --- End summary ---
        summary = Text(
            "For-loops repeat code for each item!", color=GREEN
        ).scale(0.7).to_edge(DOWN)

        self.play(FadeIn(summary, shift=UP * 0.3))
        self.wait(1.2)
