from manim import *


class MaxSumSubarraySlidingWindow(Scene):
    """
    Educational animation demonstrating the Sliding Window algorithm
    for finding maximum sum of subarray of size K.

    Problem: Given array [2, 1, 5, 1, 3, 2] and K=3,
    find the maximum sum of any contiguous subarray of size K.
    """

    def construct(self):
        # -------------------------
        # CONFIGURATION (edit here)
        # -------------------------
        self.array = [2, 1, 5, 1, 3, 2]
        self.k = 3

        # Visual layout config
        self.box_size = 0.8
        self.spacing = 0.2
        self.array_y = 1.0  # vertical shift for array row

        # Colors
        self.title_color = BLUE
        self.window_color = YELLOW
        self.value_color = WHITE
        self.index_color = GRAY
        self.sum_color = GREEN
        self.max_color = RED

        # Highlight style
        self.highlight_opacity = 0.3
        self.window_stroke_width = 4

        # Animation timing
        self.step_wait = 0.5
        self.section_wait = 1.0

        # -------------------------
        # Title + Problem statement
        # -------------------------
        title = Text(
            "Maximum Sum Subarray - Sliding Window",
            font_size=36,
            color=self.title_color
        ).to_edge(UP)

        self.play(Write(title))
        self.wait(1)

        problem = VGroup(
            Text(f"Array: {self.array}", font_size=28),
            Text(f"K = {self.k} (window size)", font_size=28),
            Text("Find: Maximum sum of subarray of size K", font_size=24, color=YELLOW),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        problem.next_to(title, DOWN, buff=0.5)

        self.play(Write(problem))
        self.wait(2)

        # Save references so we can fade them safely later
        self.title = title
        self.problem = problem

        # Create the array visualization
        self.create_array_visualization()

        # Show the algorithm
        self.demonstrate_sliding_window()

        # Display complexity analysis (fixed formatting)
        self.show_complexity_analysis()

        self.wait(2)

    def create_array_visualization(self):
        """Create visual representation of the array with indices"""
        # Clear problem statement (keep the title)
        self.play(FadeOut(self.problem))

        self.boxes = VGroup()
        self.values = VGroup()
        self.indices = VGroup()

        # Auto-center the array row
        n = len(self.array)
        step = self.box_size + self.spacing
        total_width = n * self.box_size + (n - 1) * self.spacing
        start_x = -total_width / 2 + self.box_size / 2

        for i, val in enumerate(self.array):
            box = Square(side_length=self.box_size, color=WHITE)
            box.move_to(RIGHT * (start_x + i * step) + UP * self.array_y)
            self.boxes.add(box)

            value_text = Text(str(val), font_size=32, color=self.value_color)
            value_text.move_to(box.get_center())
            self.values.add(value_text)

            index_text = Text(str(i), font_size=20, color=self.index_color)
            index_text.next_to(box, DOWN, buff=0.2)
            self.indices.add(index_text)

        self.array_group = VGroup(self.boxes, self.values, self.indices)

        self.play(LaggedStart(*[Create(box) for box in self.boxes], lag_ratio=0.1))
        self.play(LaggedStart(*[Write(val) for val in self.values], lag_ratio=0.1))
        self.play(LaggedStart(*[Write(idx) for idx in self.indices], lag_ratio=0.1))
        self.wait(self.section_wait)

    def demonstrate_sliding_window(self):
        """Demonstrate the sliding window algorithm step by step"""
        # Sum displays
        current_sum_label = Text("Current Sum:", font_size=24)
        current_sum_value = Text("0", font_size=24, color=self.sum_color)
        current_sum_group = VGroup(current_sum_label, current_sum_value).arrange(RIGHT, buff=0.3)
        current_sum_group.to_edge(LEFT).shift(DOWN * 2)

        max_sum_label = Text("Max Sum:", font_size=24)
        max_sum_value = Text("0", font_size=24, color=self.max_color)
        max_sum_group = VGroup(max_sum_label, max_sum_value).arrange(RIGHT, buff=0.3)
        max_sum_group.next_to(current_sum_group, DOWN, buff=0.3)

        self.play(Write(current_sum_group), Write(max_sum_group))

        window_sum = 0
        max_sum = 0

        # Window rectangle (derived from config)
        window_rect = Rectangle(
            width=self.k * self.box_size + (self.k - 1) * self.spacing + 0.2,
            height=self.box_size + 0.6,
            color=self.window_color,
            stroke_width=self.window_stroke_width
        )

        # Step 1
        step1_text = Text(
            "Step 1: Sum the first K elements",
            font_size=22,
            color=BLUE
        ).to_edge(RIGHT).shift(UP * 1.5)
        self.play(Write(step1_text))

        window_rect.move_to(self.boxes[0:self.k].get_center())
        self.play(Create(window_rect))

        for i in range(self.k):
            self.play(
                self.boxes[i].animate.set_fill(self.window_color, opacity=self.highlight_opacity),
                self.values[i].animate.set_color(self.window_color)
            )
            window_sum += self.array[i]
            new_sum = Text(str(window_sum), font_size=24, color=self.sum_color)
            new_sum.move_to(current_sum_value.get_center())
            self.play(Transform(current_sum_value, new_sum))
            self.wait(self.step_wait)

        max_sum = window_sum
        new_max = Text(str(max_sum), font_size=24, color=self.max_color)
        new_max.move_to(max_sum_value.get_center())
        self.play(Transform(max_sum_value, new_max))
        self.wait(self.section_wait)

        self.play(FadeOut(step1_text))

        # Step 2
        step2_text = Text(
            "Step 2: Slide the window (remove left, add right)",
            font_size=22,
            color=BLUE
        ).to_edge(RIGHT).shift(UP * 1.5)
        self.play(Write(step2_text))

        for i in range(1, len(self.array) - self.k + 1):
            outgoing = self.array[i - 1]
            incoming = self.array[i + self.k - 1]

            formula = MathTex(
                r"\text{New Sum} = \text{Old Sum} - " + str(outgoing) + " + " + str(incoming),
                font_size=28
            )
            formula.next_to(step2_text, DOWN, buff=0.3)
            self.play(Write(formula))

            # remove outgoing highlight
            self.play(
                self.boxes[i - 1].animate.set_fill(opacity=0),
                self.values[i - 1].animate.set_color(self.value_color)
            )

            # add incoming highlight
            self.play(
                self.boxes[i + self.k - 1].animate.set_fill(self.window_color, opacity=self.highlight_opacity),
                self.values[i + self.k - 1].animate.set_color(self.window_color)
            )

            # move window
            self.play(window_rect.animate.move_to(self.boxes[i:i + self.k].get_center()))

            # update sum
            window_sum = window_sum - outgoing + incoming
            new_sum = Text(str(window_sum), font_size=24, color=self.sum_color)
            new_sum.move_to(current_sum_value.get_center())
            self.play(Transform(current_sum_value, new_sum))

            # update max
            if window_sum > max_sum:
                max_sum = window_sum
                new_max = Text(str(max_sum), font_size=24, color=self.max_color)
                new_max.move_to(max_sum_value.get_center())
                self.play(
                    Transform(max_sum_value, new_max),
                    Flash(max_sum_value, color=self.max_color)
                )

            self.wait(self.step_wait)
            self.play(FadeOut(formula))

        self.wait(0.5)

        # Final result
        result = Text(f"Maximum Sum = {max_sum}", font_size=32, color=GOLD)
        result.next_to(max_sum_group, DOWN, buff=0.6)
        self.play(Write(result), Flash(result, color=GOLD))
        self.wait(2)

        # Save for cleanup
        self.status_group = VGroup(current_sum_group, max_sum_group)

        self.play(
            FadeOut(step2_text),
            FadeOut(window_rect),
            FadeOut(result)
        )

    def show_complexity_analysis(self):
        """Clean, non-overlapping complexity slide (less AI-ish)"""
        # Clear previous visuals (keep title)
        if hasattr(self, "array_group"):
            self.play(FadeOut(self.array_group))
        if hasattr(self, "status_group"):
            self.play(FadeOut(self.status_group))

        # Replace title text (same position)
        new_title = Text("Complexity Analysis", font_size=36, color=BLUE).to_edge(UP)
        self.play(Transform(self.title, new_title))
        self.wait(0.5)

        # Brute Force block
        brute_title = Text("Brute Force Approach", font_size=30, color=RED)
        brute_points = BulletedList(
            "Compute each window independently",
            "For every position, sum K elements",
            "Overlapping windows cause repeated work",
            font_size=22
        )
        brute_cost = Text("Time: O(n × k)    Space: O(1)", font_size=22, color=RED)

        brute_group = VGroup(brute_title, brute_points, brute_cost).arrange(
            DOWN, aligned_edge=LEFT, buff=0.35
        ).to_edge(LEFT).shift(UP * 0.7)

        # Sliding Window block
        slide_title = Text("Sliding Window Approach", font_size=30, color=GREEN)
        slide_points = BulletedList(
            "Compute first window sum once",
            "Slide: remove left, add right",
            "Reuse previous sum",
            "Each element processed once",
            font_size=22
        )
        slide_cost = Text("Time: O(n)    Space: O(1)", font_size=22, color=GREEN)

        slide_group = VGroup(slide_title, slide_points, slide_cost).arrange(
            DOWN, aligned_edge=LEFT, buff=0.35
        ).to_edge(LEFT).shift(DOWN * 1.4)

        self.play(Write(brute_group))
        self.wait(1)
        self.play(Write(slide_group))
        self.wait(1.5)

        takeaway = Text(
            "Sliding Window avoids repeated work — that’s the optimization.",
            font_size=24,
            color=YELLOW
        ).to_edge(DOWN, buff=0.5)

        self.play(Write(takeaway))
        self.wait(2)
