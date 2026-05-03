from manim import *


class RiemannSums(Scene):
    def construct(self):
        # Axes setup
        axes = Axes(
            x_range=[0, 4, 1],
            y_range=[0, 4, 1],
            x_length=7,
            y_length=4,
            axis_config={"include_tip": False}
        )
        labels = axes.get_axis_labels(Tex("x"), Tex("f(x)"))

        self.play(Create(axes), Write(labels))

        # Function to visualize: change this if you like
        def f(x):
            return x ** 2  # you can try x**0.5, sin(x), etc.

        graph = axes.plot(f, x_range=[0, 4], color=YELLOW)
        graph_label = axes.get_graph_label(graph, label=Tex("f(x)"), x_val=3.5)

        self.play(Create(graph), FadeIn(graph_label))
        self.wait(1)

        a, b = 0, 4
        n = 8  # number of rectangles

        # Create left, right, and midpoint Riemann sum rectangles
        left_rects = self.get_riemann_rectangles(axes, f, a, b, n, mode="left", fill_color=BLUE, fill_opacity=0.6)
        right_rects = self.get_riemann_rectangles(axes, f, a, b, n, mode="right", fill_color=GREEN, fill_opacity=0.6)
        mid_rects = self.get_riemann_rectangles(axes, f, a, b, n, mode="mid", fill_color=PURPLE, fill_opacity=0.6)

        left_text = Tex("Left Riemann Sum").to_edge(UP)
        right_text = Tex("Right Riemann Sum").to_edge(UP)
        mid_text = Tex("Midpoint Riemann Sum").to_edge(UP)

        # Show left Riemann sum
        self.play(FadeIn(left_rects), Write(left_text))
        self.wait(2)

        # Transition to right Riemann sum
        self.play(ReplacementTransform(left_rects, right_rects), Transform(left_text, right_text))
        self.wait(2)

        # Transition to midpoint Riemann sum
        self.play(ReplacementTransform(right_rects, mid_rects), Transform(left_text, mid_text))
        self.wait(2)

        # Clean up
        self.play(FadeOut(mid_rects), FadeOut(left_text), FadeOut(graph_label))
        self.wait(1)

    def get_riemann_rectangles(self, axes, func, a, b, n, mode="left",
                               stroke_color=WHITE, fill_color=BLUE, fill_opacity=0.6):
        """
        Build a VGroup of rectangles for left/right/midpoint Riemann sums.

        mode: "left", "right", or "mid"
        """
        dx = (b - a) / n
        rects = VGroup()

        for i in range(n):
            x0 = a + i * dx
            if mode == "left":
                sample_x = x0
            elif mode == "right":
                sample_x = x0 + dx
            elif mode == "mid":
                sample_x = x0 + dx / 2
            else:
                sample_x = x0  # default to left if something weird happens

            height = func(sample_x)

            # Four corners of the rectangle in (x, y), then converted to scene coords
            p1 = axes.c2p(x0, 0)
            p2 = axes.c2p(x0 + dx, 0)
            p3 = axes.c2p(x0 + dx, height)
            p4 = axes.c2p(x0, height)

            rect = Polygon(
                p1, p2, p3, p4,
                stroke_color=stroke_color,
                fill_color=fill_color,
                fill_opacity=fill_opacity
            )
            rects.add(rect)

        return rects
