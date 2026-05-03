# onemin.py
from manim import *
import numpy as np

class OneMinuteLinearAlgebra(Scene):
    def construct(self):
        # -----------------------------
        # HARD TIMING REQUIREMENT: 60s
        # -----------------------------
        timeline = [
            2.0,  # 0 title in
            1.0,  # 1 hold
            2.0,  # 2 move title + axes
            4.0,  # 3 show v,w
            6.0,  # 4 linear combinations (3 changes)
            6.0,  # 5 span{v,w} fills the plane idea
            4.0,  # 6 span{v} is a line idea
            6.0,  # 7 subspace checklist
            5.0,  # 8 basis idea (independent vectors)
            6.0,  # 9 dependent transform
            4.0,  # 10 dimension label
            8.0,  # 11 recap + final message
            6.0,  # 12 fade out
        ]
        total = sum(timeline)
        if abs(total - 60.0) > 1e-6:
            raise ValueError(f"Timeline is {total:.3f}s, not 60.000s")

        i = 0
        def rt():
            nonlocal i
            t = timeline[i]
            i += 1
            return t

        # -----------------------------
        # STYLE / SETUP
        # -----------------------------
        self.camera.background_color = "#0b0f1a"

        title = Text("Linear Algebra in 60 seconds", font_size=56, weight=BOLD)
        subtitle = Text("Vectors • Span • Subspaces • Basis", font_size=34).next_to(title, DOWN)
        header = VGroup(title, subtitle).arrange(DOWN, buff=0.25)

        # 0
        self.play(FadeIn(header, shift=0.3 * UP), run_time=rt())
        # 1
        self.wait(rt())

        axes = Axes(
            x_range=[-5, 5, 1],
            y_range=[-3, 3, 1],
            x_length=10,
            y_length=6,
            tips=False,
        ).to_edge(DOWN, buff=0.7)

        plane_label = MathTex(r"\mathbb{R}^2", font_size=36).next_to(axes, UP, buff=0.2)

        # 2
        self.play(
            header.animate.to_edge(UP, buff=0.4).scale(0.6),
            Create(axes),
            FadeIn(plane_label),
            run_time=rt()
        )

        # Two vectors
        v = np.array([3, 1, 0])
        w = np.array([1, 2, 0])

        vec_v = Arrow(axes.c2p(0, 0), axes.c2p(v[0], v[1]), buff=0, stroke_width=8)
        vec_w = Arrow(axes.c2p(0, 0), axes.c2p(w[0], w[1]), buff=0, stroke_width=8)
        lab_v = MathTex(r"\vec v", font_size=40).next_to(vec_v.get_end(), RIGHT)
        lab_w = MathTex(r"\vec w", font_size=40).next_to(vec_w.get_end(), UP)

        # 3
        self.play(
            GrowArrow(vec_v), FadeIn(lab_v),
            GrowArrow(vec_w), FadeIn(lab_w),
            run_time=rt()
        )

        # Linear combinations (all inside ONE timed segment)
        comb_text = MathTex(r"a\vec v + b\vec w", font_size=44).to_corner(UL, buff=0.6)
        ab = MathTex(r"a=1,\; b=1", font_size=34).next_to(comb_text, DOWN, aligned_edge=LEFT)

        p1 = v + w
        p2 = 2*v - 1*w
        p3 = -1*v + 2*w

        comb_vec = Arrow(axes.c2p(0, 0), axes.c2p(p1[0], p1[1]), buff=0, stroke_width=8)
        comb_lab = MathTex(r"\text{combination}", font_size=30).next_to(comb_vec.get_end(), RIGHT)

        ab2 = MathTex(r"a=2,\; b=-1", font_size=34).next_to(comb_text, DOWN, aligned_edge=LEFT)
        ab3 = MathTex(r"a=-1,\; b=2", font_size=34).next_to(comb_text, DOWN, aligned_edge=LEFT)

        comb_vec2 = Arrow(axes.c2p(0, 0), axes.c2p(p2[0], p2[1]), buff=0, stroke_width=8)
        comb_vec3 = Arrow(axes.c2p(0, 0), axes.c2p(p3[0], p3[1]), buff=0, stroke_width=8)

        # 4
        self.play(
            AnimationGroup(
                FadeIn(comb_text),
                FadeIn(ab),
                GrowArrow(comb_vec),
                FadeIn(comb_lab),
                lag_ratio=0.15
            ),
            run_time=timeline[4] * 0.35
        )
        self.play(
            AnimationGroup(
                Transform(ab, ab2),
                Transform(comb_vec, comb_vec2),
                lag_ratio=0.0
            ),
            run_time=timeline[4] * 0.325
        )
        self.play(
            AnimationGroup(
                Transform(ab, ab3),
                Transform(comb_vec, comb_vec3),
                lag_ratio=0.0
            ),
            run_time=timeline[4] * 0.325
        )
        # (We manually consumed segment 4: mark it as consumed)
        # This keeps the rt() index consistent:
        # We already used timeline[4], so advance i by 1.
        # (We used timeline directly above, so do it explicitly.)
        # NOTE: Because we didn't call rt(), we must increment i here.
        # i currently points to segment 4 if we haven't called rt() for it.
        # We DIDN'T call rt(), so do:
        # But to avoid confusion, we will restructure: we already used timeline[4],
        # so we need to set i accordingly.
        # ----
        # However we already used segments 0..3 via rt() calls (i=4 now).
        # So increment once to skip segment 4:
        i += 1

        span_text = MathTex(r"\mathrm{span}\{\vec v,\vec w\}", font_size=46).to_corner(UR, buff=0.6)

        region = Rectangle(width=9.6, height=5.6).move_to(axes).set_fill(WHITE, opacity=0.06).set_stroke(opacity=0)
        dot = Dot(radius=0.07)
        path = VMobject()
        pts = [axes.c2p(x, y) for (x, y) in [(-4, -2), (4, -1), (2, 2), (-3, 1), (-4, -2)]]
        path.set_points_smoothly(pts)

        # 5
        self.play(
            FadeIn(span_text, shift=0.2 * LEFT),
            FadeIn(region),
            MoveAlongPath(dot, path),
            run_time=rt()
        )

        # One-vector span (line)
        line_text = MathTex(r"\mathrm{span}\{\vec v\}", font_size=46).to_corner(UR, buff=0.6)
        slope = v[1] / v[0]
        line = Line(axes.c2p(-5, -5*slope), axes.c2p(5, 5*slope)).set_stroke(width=8)

        # 6
        self.play(
            FadeOut(vec_w), FadeOut(lab_w),
            Transform(span_text, line_text),
            FadeOut(region), FadeOut(dot),
            FadeOut(comb_vec), FadeOut(comb_lab),
            Create(line),
            run_time=rt()
        )

        # Subspace checklist
        box = RoundedRectangle(corner_radius=0.2, width=6.8, height=2.8).to_edge(LEFT, buff=0.7).shift(0.2*UP)
        subspace_title = Text("Subspace check:", font_size=34, weight=BOLD).move_to(box.get_top()).shift(0.55*DOWN)
        c1 = MathTex(r"0 \in S", font_size=32)
        c2 = MathTex(r"\text{closed under addition}", font_size=32)
        c3 = MathTex(r"\text{closed under scaling}", font_size=32)
        checks = VGroup(c1, c2, c3).arrange(DOWN, aligned_edge=LEFT, buff=0.25).next_to(subspace_title, DOWN, buff=0.25)
        marks = VGroup(*[MathTex(r"\checkmark", font_size=34) for _ in range(3)])
        for k in range(3):
            marks[k].next_to(checks[k], RIGHT, buff=0.3)

        # 7
        self.play(
            FadeIn(box), FadeIn(subspace_title), FadeIn(checks),
            LaggedStart(*[FadeIn(m, shift=0.1*UP) for m in marks], lag_ratio=0.2),
            run_time=rt()
        )

        # Basis idea
        basis_text = Text("A basis spans with no redundancy", font_size=32).to_edge(RIGHT, buff=0.7).shift(0.5*UP)
        indep = MathTex(r"\vec v,\vec w\ \text{independent}", font_size=34).next_to(basis_text, DOWN, aligned_edge=LEFT)

        vec_v2 = Arrow(axes.c2p(0, 0), axes.c2p(v[0], v[1]), buff=0, stroke_width=8)
        vec_w2 = Arrow(axes.c2p(0, 0), axes.c2p(w[0], w[1]), buff=0, stroke_width=8)

        # 8
        self.play(
            GrowArrow(vec_v2), GrowArrow(vec_w2),
            FadeIn(basis_text), FadeIn(indep),
            run_time=rt()
        )

        # Dependent demo: slide w onto v direction
        dep_text = MathTex(r"\vec w = 2\vec v \Rightarrow \text{dependent}", font_size=34).next_to(basis_text, DOWN, aligned_edge=LEFT)
        w_dep = np.array([2*v[0], 2*v[1], 0])
        vec_w_dep = Arrow(axes.c2p(0, 0), axes.c2p(w_dep[0], w_dep[1]), buff=0, stroke_width=8)

        # 9
        self.play(
            Transform(vec_w2, vec_w_dep),
            Transform(indep, dep_text),
            run_time=rt()
        )

        # Dimension
        dim = MathTex(r"\dim(\mathrm{span}\{\vec v,\vec w\}) = 2", font_size=44).to_corner(DR, buff=0.6)

        # 10
        self.play(FadeIn(dim, shift=0.2*UP), run_time=rt())

        # Recap + final message
        recap = VGroup(
            Text("Recap:", font_size=34, weight=BOLD),
            Text("• span = all linear combinations", font_size=30),
            Text("• subspace = closed + contains 0", font_size=30),
            Text("• basis = independent + spans", font_size=30),
            Text("• dimension = size of a basis", font_size=30),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18).to_edge(UP, buff=1.3).shift(0.3*RIGHT)

        final = Text("Now try examples: lines, planes, and solutions to Ax=b!", font_size=30).to_edge(DOWN, buff=0.35)

        # 11
        self.play(
            FadeIn(recap, shift=0.2*DOWN),
            FadeIn(final, shift=0.2*UP),
            run_time=rt()
        )

        # Fade out
        all_mobs = VGroup(
            header, axes, plane_label,
            vec_v, lab_v, span_text, line,
            box, subspace_title, checks, marks,
            basis_text, indep, vec_v2, vec_w2,
            dim, recap, final, comb_text, ab
        )

        # 12
        self.play(FadeOut(all_mobs), run_time=rt())
