from manim import *

# ---------- Shared helpers ----------
def build_row(data, y=0, spacing=1.2, box_color=BLUE, fill=0.25):
    nodes = VGroup()
    start_x = - (len(data)-1) * spacing / 2
    for i, val in enumerate(data):
        box = Rectangle(width=1.0, height=1.0, color=box_color).set_fill(box_color, fill)
        num = Text(str(val)).scale(0.9)
        cell = VGroup(box, num)
        cell.move_to([start_x + i*spacing, y, 0])
        nodes.add(cell)
    return nodes, spacing

def get_value(node):
    # node is VGroup(box, Text)
    return int(node[1].text)

def move_boundary(scene, nodes, end_index, boundary, label):
    scene.play(
        boundary.animate.move_to(nodes[end_index].get_right() + RIGHT*0.2),
        label.animate.next_to(boundary, UP, buff=0.05),
        run_time=0.3
    )

def set_sorted(scene, node, color=GREEN, alpha=0.35, rt=0.2):
    scene.play(node[0].animate.set_color(color).set_fill(color, alpha), run_time=rt)

def highlight_pair(scene, nodes, i, j, on=True, rt=0.25):
    col = RED if on else BLUE
    alpha = 0.6 if on else 0.25
    scene.play(
        nodes[i][0].animate.set_color(col).set_fill(col, alpha),
        nodes[j][0].animate.set_color(col).set_fill(col, alpha),
        run_time=rt
    )

# ---------- Scene 1: Selection Sort ----------
class SelectionSort(Scene):
    def construct(self):
        self.camera.background_color = "#0b0b0b"
        data = [7, 2, 5, 1, 9, 3]

        title = Text("Selection Sort", color=YELLOW).scale(0.9).to_edge(UP)
        self.play(Write(title), run_time=0.8)

        nodes, spacing = build_row(data)
        self.play(LaggedStart(*[Create(n[0]) for n in nodes], lag_ratio=0.1), run_time=0.6)
        self.play(LaggedStart(*[Write(n[1]) for n in nodes], lag_ratio=0.1), run_time=0.6)

        # Sorted boundary (moves left as the sorted prefix grows)
        boundary = Line(ORIGIN, UP*1.4, color=GREEN).move_to(nodes[-1].get_right()+RIGHT*0.2)
        boundary_label = Text("sorted", color=GREEN).scale(0.4).next_to(boundary, UP, buff=0.05)
        self.play(Create(boundary), FadeIn(boundary_label, shift=UP*0.1))

        n = len(nodes)
        for pos in range(n):
            # Move boundary to current "end" (rightmost element)
            move_boundary(self, nodes, n-1, boundary, boundary_label)

            # Assume min is at pos
            min_idx = pos
            # Highlight current position
            self.play(
                nodes[pos][0].animate.set_color(YELLOW).set_fill(YELLOW, 0.35),
                run_time=0.2
            )

            for j in range(pos+1, n):
                highlight_pair(self, nodes, min_idx, j, on=True, rt=0.2)
                if get_value(nodes[j]) < get_value(nodes[min_idx]):
                    # Un-highlight old min, mark new min
                    self.play(
                        nodes[min_idx][0].animate.set_color(BLUE).set_fill(BLUE, 0.25),
                        nodes[j][0].animate.set_color(YELLOW).set_fill(YELLOW, 0.35),
                        run_time=0.2
                    )
                    min_idx = j
                else:
                    highlight_pair(self, nodes, min_idx, j, on=False, rt=0.15)

            # Swap into place if needed
            if min_idx != pos:
                p_pos = nodes[pos].get_center()
                p_min = nodes[min_idx].get_center()
                self.play(
                    nodes[pos].animate.move_to(p_min),
                    nodes[min_idx].animate.move_to(p_pos),
                    run_time=0.45
                )
                nodes[pos], nodes[min_idx] = nodes[min_idx], nodes[pos]

            # Mark this position as sorted
            set_sorted(self, nodes[pos])

            # Reset colors of the rest to default blue
            for k in range(pos+1, n):
                self.play(
                    nodes[k][0].animate.set_color(BLUE).set_fill(BLUE, 0.25),
                    run_time=0.08
                )

        done = Text("Done!", color=GREEN).scale(0.8).to_edge(DOWN)
        self.play(FadeIn(done, shift=UP*0.2), run_time=0.4)
        self.wait(0.6)

# ---------- Scene 2: Insertion Sort ----------
class InsertionSort(Scene):
    def construct(self):
        self.camera.background_color = "#0b0b0b"
        data = [6, 4, 8, 1, 3, 5]

        title = Text("Insertion Sort", color=YELLOW).scale(0.9).to_edge(UP)
        self.play(Write(title), run_time=0.8)

        nodes, spacing = build_row(data)
        self.play(LaggedStart(*[Create(n[0]) for n in nodes], lag_ratio=0.1), run_time=0.6)
        self.play(LaggedStart(*[Write(n[1]) for n in nodes], lag_ratio=0.1), run_time=0.6)

        # Helper to compute a target position for an index
        def pos_for(index):
            start_x = - (len(nodes)-1) * spacing / 2
            return np.array([start_x + index*spacing, 0, 0])

        # Mark the first element as "sorted"
        set_sorted(self, nodes[0])

        n = len(nodes)
        for i in range(1, n):
            # Pick up the "key" node
            key_node = nodes[i]
            key_val = get_value(key_node)

            # Lift key a bit for visual clarity
            self.play(key_node.animate.shift(UP*0.6), run_time=0.2)

            j = i - 1
            # Shift larger elements to the right
            while j >= 0 and get_value(nodes[j]) > key_val:
                # Highlight comparison
                self.play(
                    nodes[j][0].animate.set_color(RED).set_fill(RED, 0.6),
                    run_time=0.15
                )
                # Move node j one slot to the right
                target = pos_for(j+1)
                self.play(nodes[j].animate.move_to(target), run_time=0.25)

                # Also move it down slightly to show motion, then back up
                self.play(nodes[j].animate.shift(DOWN*0.2), run_time=0.08)
                self.play(nodes[j].animate.shift(UP*0.2), run_time=0.08)

                # Reorder list
                nodes[j], nodes[j+1] = nodes[j+1], nodes[j]

                # Reset color
                self.play(
                    nodes[j+1][0].animate.set_color(GREEN).set_fill(GREEN, 0.35),
                    run_time=0.1
                )

                j -= 1

            # Insert key at position j+1
            insert_target = pos_for(j+1)
            self.play(key_node.animate.move_to(insert_target), run_time=0.3)
            # Drop it back down to baseline
            self.play(key_node.animate.shift(DOWN*0.6), run_time=0.2)

            # Put key_node into the list structure
            # Find its current index in nodes (it hasn't moved in list yet)
            cur_idx = nodes.submobjects.index(key_node)
            # Remove and insert to correct spot
            nodes.submobjects.pop(cur_idx)
            nodes.submobjects.insert(j+1, key_node)

            # Mark sorted prefix up to i
            for k in range(0, i+1):
                self.play(
                    nodes[k][0].animate.set_color(GREEN).set_fill(GREEN, 0.35),
                    run_time=0.06
                )

        done = Text("Done!", color=GREEN).scale(0.8).to_edge(DOWN)
        self.play(FadeIn(done, shift=UP*0.2), run_time=0.4)
        self.wait(0.6)


class BubbleSort(Scene):
    def construct(self):
        self.camera.background_color = "#0b0b0b"

        # --- data to sort (change these to try other arrays) ---
        data = [6, 3, 8, 2, 5, 1]

        title = Text("Bubble Sort", color=YELLOW).scale(0.9).to_edge(UP)
        self.play(Write(title), run_time=0.8)

        # --- build row of boxes with numbers ---
        nodes = VGroup()
        spacing = 1.2
        start_x = - (len(data)-1) * spacing / 2

        for i, val in enumerate(data):
            box = Rectangle(width=1.0, height=1.0, color=BLUE).set_fill(BLUE, 0.25)
            num = Text(str(val)).scale(0.9)
            cell = VGroup(box, num)
            cell.move_to([start_x + i*spacing, 0, 0])
            nodes.add(cell)

        self.play(LaggedStart(*[Create(n[0]) for n in nodes], lag_ratio=0.1), run_time=0.6)
        self.play(LaggedStart(*[Write(n[1]) for n in nodes], lag_ratio=0.1), run_time=0.6)

        # --- "sorted boundary" marker that moves left each pass ---
        boundary = Line(ORIGIN, UP*1.4, color=GREEN).move_to(nodes[-1].get_right()+RIGHT*0.2)
        boundary_label = Text("sorted", color=GREEN).scale(0.4).next_to(boundary, UP, buff=0.05)
        self.play(Create(boundary), FadeIn(boundary_label, shift=UP*0.1))

        # helpers
        def highlight(i, j, on=True):
            cols = (RED, RED) if on else (BLUE, BLUE)
            alphas = (0.6, 0.6) if on else (0.25, 0.25)
            return AnimationGroup(
                nodes[i][0].animate.set_color(cols[0]).set_fill(cols[0], alphas[0]),
                nodes[j][0].animate.set_color(cols[1]).set_fill(cols[1], alphas[1]),
                lag_ratio=0.0, run_time=0.25
            )

        def unhighlight(i, j):
            return highlight(i, j, on=False)

        def swap(i, j):
            # animate positions swapping, then swap in our list
            pi, pj = nodes[i].get_center(), nodes[j].get_center()
            return AnimationGroup(
                nodes[i].animate.move_to(pj),
                nodes[j].animate.move_to(pi),
                lag_ratio=0.0, run_time=0.45
            )

        # bubble sort animation
        n = len(data)
        for end in range(n-1, 0, -1):
            # move boundary to the new sorted end
            self.play(
                boundary.animate.move_to(nodes[end].get_right()+RIGHT*0.2),
                boundary_label.animate.next_to(boundary, UP, buff=0.05),
                run_time=0.3
            )

            for i in range(end):
                self.play(highlight(i, i+1), run_time=0.25)

                # compare values
                vi = int(nodes[i][1].text)
                vj = int(nodes[i+1][1].text)

                if vi > vj:
                    # swap visuals
                    self.play(swap(i, i+1))
                    # swap in the VGroup list
                    nodes[i], nodes[i+1] = nodes[i+1], nodes[i]
                self.play(unhighlight(i, i+1), run_time=0.2)

            # mark the last element as sorted (green)
            self.play(
                nodes[end][0].animate.set_color(GREEN).set_fill(GREEN, 0.35),
                run_time=0.2
            )

        # first element is now sorted too
        self.play(
            nodes[0][0].animate.set_color(GREEN).set_fill(GREEN, 0.35),
            run_time=0.2
        )

        done = Text("Done!", color=GREEN).scale(0.8).to_edge(DOWN)
        self.play(FadeIn(done, shift=UP*0.2), run_time=0.4)
        self.wait(0.6)
