from manim import *

# manim: shufflingCards, Factorial

def make_card(value, suit, width=1.4, height=1.6):
    card = VGroup()
    bg = RoundedRectangle(
        width=width, height=height,
        corner_radius=0.1,
        fill_color=WHITE, fill_opacity=1,
        stroke_color=GREY, stroke_width=2
    )
    color = RED if suit in ["♥", "♦"] else "#1A1A1A"
    label_text = Text(f"{value}\n{suit}", font_size=24, color=color, font="Arial", weight=BOLD)
    label_text.set_stroke(color=BLACK, width=0.5)
    
    top_label = label_text.copy().align_to(bg, UP + LEFT).shift(0.15 * (DOWN + RIGHT))
    bottom_label = label_text.copy().rotate(PI).align_to(bg, DOWN + RIGHT).shift(0.15 * (UP + LEFT))
    
    card.add(bg, top_label, bottom_label)
    return card

class shufflingCards(Scene):
    def construct(self):
        # question = Text("Whats The Biggest Number You Can Think Of?", color=WHITE, font_size=40)
        # comeback = Text("I can write a bigger one in two seconds.", color=WHITE, font_size=40)
        
        # question.set_stroke(color=BLACK, width=1)
        # comeback.set_stroke(color=BLACK, width=1)

        # self.play(Write(question))
        # self.wait(3)
        # self.play(FadeOut(question))
        # self.play(Write(comeback)) # Use Write for text instead of Create
        # self.wait(3)
        # self.play(FadeOut(comeback))

        my_card1 = make_card("A", "♥").center()
        c2 = make_card("4", "♣").move_to([2.5, 2.5, 0])
        c3 = make_card("K", "♠").move_to([-2.5, -2.5, 0])
        c4 = make_card("3", "♦").move_to([-2.5, 2.5, 0])
        c5 = make_card("7", "♥").move_to([2.5, -2.5, 0])

        self.play(Create(my_card1), Create(c2), Create(c3), Create(c4), Create(c5))
        self.wait(1)

        # 2. Collapse them into the middle
        # They all slide to the center sitting directly on top of my_card1
        self.play(
            c2.animate.move_to(ORIGIN),
            c3.animate.move_to(ORIGIN),
            c4.animate.move_to(ORIGIN),
            c5.animate.move_to(ORIGIN),
            run_time=0.5
        )

        # swap out the cards cleanly
        next_c1 = make_card("K", "♠").move_to(ORIGIN)
        next_c2 = make_card("2", "♠").move_to(ORIGIN)
        next_c3 = make_card("9", "♣").move_to(ORIGIN)
        next_c4 = make_card("J", "♦").move_to(ORIGIN)
        next_c5 = make_card("8", "♥").move_to(ORIGIN)

        # Fade out the old stack and fade in the new stack instantly
        self.play(
            FadeOut(my_card1), FadeOut(c2), FadeOut(c3), FadeOut(c4), FadeOut(c5),
            FadeIn(next_c1), FadeIn(next_c2), FadeIn(next_c3), FadeIn(next_c4), FadeIn(next_c5),
            run_time=0.2
        )

        # shuffle again
        self.play(
            next_c2.animate.move_to([2.5, 2.5, 0]),
            next_c3.animate.move_to([-2.5, -2.5, 0]),
            next_c4.animate.move_to([-2.5, 2.5, 0]),
            next_c5.animate.move_to([2.5, -2.5, 0]),
            run_time=0.8,
        )
        self.wait(1)

        self.play(
            ReplacementTransform(next_c2, next_c1), 
            ReplacementTransform(next_c3, next_c1), 
            ReplacementTransform(next_c4, next_c1), 
            ReplacementTransform(next_c5, next_c1), 
        )

        # ----------------------------------------- third shuffle
        # swap out the cards cleanly
        last_c1 = make_card("Q", "♠").move_to(ORIGIN)
        last_c2 = make_card("A", "♠").move_to(ORIGIN)
        last_c3 = make_card("5", "♣").move_to(ORIGIN)
        last_c4 = make_card("4", "♦").move_to(ORIGIN)
        last_c5 = make_card("7", "♥").move_to(ORIGIN)

        # Fade out the old stack and fade in the new stack instantly
        self.play(
            FadeOut(next_c1), FadeOut(next_c2), FadeOut(next_c3), FadeOut(next_c4), FadeOut(next_c5),
            FadeIn(last_c1), FadeIn(last_c2), FadeIn(last_c3), FadeIn(last_c4), FadeIn(last_c5),
            run_time=0.2
        )

        # shuffle again
        self.play(
            last_c2.animate.move_to([2.5, 2.5, 0]),
            last_c3.animate.move_to([-2.5, -2.5, 0]),
            last_c4.animate.move_to([-2.5, 2.5, 0]),
            last_c5.animate.move_to([2.5, -2.5, 0]),
            run_time=0.8,
        )
        self.wait(1.5)

        self.play(
            FadeOut(last_c2),
            FadeOut(last_c3),
            FadeOut(last_c4),
            FadeOut(last_c5),
            FadeOut(last_c1),
        )
        self.wait(0.5)

class Factorial(Scene):
    def construct(self):
        self.camera.background_color = "#0A0A0A"

        def num(txt, size=120, col=WHITE):
            m = Text(txt, font_size=size, color=col, weight=BOLD)
            m.set_stroke(BLACK, width=3, background=True)
            return m

        def mul(size=70):
            m = Text("×", font_size=size, color="#666666", weight=BOLD)
            m.set_stroke(BLACK, width=2, background=True)
            return m

        # ── STEP 1: 52 fades in centered ─────────────────────────────────
        n52 = num("52", 130)
        n52.move_to(ORIGIN)
        self.play(FadeIn(n52), run_time=0.7)

        sub52 = Text("choices for the 1st card", font_size=26, color="#888888")
        sub52.set_stroke(BLACK, width=1, background=True)
        sub52.next_to(n52, DOWN, buff=0.35)
        self.play(FadeIn(sub52, shift=UP*0.1), run_time=0.5)
        self.wait(1.0)

        # ── STEP 2: 52 drifts left, × 51 eases in from the right ─────────
        x1  = mul(80)
        n51 = num("51", 130)

        row1_ref = VGroup(num("52",130), mul(80), num("51",130))
        row1_ref.arrange(RIGHT, buff=0.45).move_to(ORIGIN)

        x1.move_to(row1_ref[1].get_center() + RIGHT * 7)
        n51.move_to(row1_ref[2].get_center() + RIGHT * 9)

        self.play(
            FadeOut(sub52, shift=DOWN*0.08, run_time=0.3),
            n52.animate(rate_func=rate_functions.ease_in_out_quad)
               .move_to(row1_ref[0].get_center()),
            x1.animate(rate_func=rate_functions.ease_out_cubic)
              .move_to(row1_ref[1].get_center()),
            n51.animate(rate_func=rate_functions.ease_out_cubic)
               .move_to(row1_ref[2].get_center()),
            run_time=0.75,
        )

        sub51 = Text("choices for the 2nd card", font_size=26, color="#888888")
        sub51.set_stroke(BLACK, width=1, background=True)
        sub51.next_to(n51, DOWN, buff=0.35)
        self.play(FadeIn(sub51, shift=UP*0.1), run_time=0.5)
        self.wait(1.0)

        # ── STEP 3: row drifts left, × 50 glides in ──────────────────────
        x2  = mul(65)
        n50 = num("50", 110)

        row2_ref = VGroup(num("52",110), mul(65), num("51",110), mul(65), num("50",110))
        row2_ref.arrange(RIGHT, buff=0.35).move_to(ORIGIN)

        x2.move_to(row2_ref[3].get_center() + RIGHT * 7)
        n50.move_to(row2_ref[4].get_center() + RIGHT * 9)

        self.play(
            FadeOut(sub51, shift=DOWN*0.08, run_time=0.3),
            n52.animate(rate_func=rate_functions.ease_in_out_quad)
               .move_to(row2_ref[0].get_center())
               .scale(row2_ref[0].height / n52.height),
            x1.animate(rate_func=rate_functions.ease_in_out_quad)
              .move_to(row2_ref[1].get_center())
              .scale(row2_ref[1].height / x1.height),
            n51.animate(rate_func=rate_functions.ease_in_out_quad)
               .move_to(row2_ref[2].get_center())
               .scale(row2_ref[2].height / n51.height),
            x2.animate(rate_func=rate_functions.ease_out_cubic)
              .move_to(row2_ref[3].get_center()),
            n50.animate(rate_func=rate_functions.ease_out_cubic)
               .move_to(row2_ref[4].get_center()),
            run_time=0.8,
        )

        sub50 = Text("choices for the 3rd card", font_size=24, color="#888888")
        sub50.set_stroke(BLACK, width=1, background=True)
        sub50.next_to(n50, DOWN, buff=0.3)
        self.play(FadeIn(sub50, shift=UP*0.1), run_time=0.5)
        self.wait(1.0)

        # ── STEP 4: × 49 eases in ─────────────────────────────────────────
        x3  = mul(55)
        n49 = num("49", 95)

        row3_ref = VGroup(
            num("52",95), mul(55), num("51",95), mul(55),
            num("50",95), mul(55), num("49",95)
        )
        row3_ref.arrange(RIGHT, buff=0.28).move_to(ORIGIN)

        x3.move_to(row3_ref[5].get_center() + RIGHT * 7)
        n49.move_to(row3_ref[6].get_center() + RIGHT * 9)

        self.play(
            FadeOut(sub50, shift=DOWN*0.08, run_time=0.3),
            n52.animate(rate_func=rate_functions.ease_in_out_quad)
               .move_to(row3_ref[0].get_center())
               .scale(row3_ref[0].height / n52.height),
            x1.animate(rate_func=rate_functions.ease_in_out_quad)
              .move_to(row3_ref[1].get_center())
              .scale(row3_ref[1].height / x1.height),
            n51.animate(rate_func=rate_functions.ease_in_out_quad)
               .move_to(row3_ref[2].get_center())
               .scale(row3_ref[2].height / n51.height),
            x2.animate(rate_func=rate_functions.ease_in_out_quad)
              .move_to(row3_ref[3].get_center())
              .scale(row3_ref[3].height / x2.height),
            n50.animate(rate_func=rate_functions.ease_in_out_quad)
               .move_to(row3_ref[4].get_center())
               .scale(row3_ref[4].height / n50.height),
            x3.animate(rate_func=rate_functions.ease_out_cubic)
              .move_to(row3_ref[5].get_center()),
            n49.animate(rate_func=rate_functions.ease_out_cubic)
               .move_to(row3_ref[6].get_center()),
            run_time=0.8,
        )
        self.wait(0.7)

        # ── STEP 5: whole row floats up, dots fade in beside it ───────────
        dots = Text("× 48 × 47 × 46 × ··· × 2 × 1",
                    font_size=32, color="#666666")
        dots.set_stroke(BLACK, width=1, background=True)

        all_mobs = [n52, x1, n51, x2, n50, x3, n49]

        compact_ref = VGroup(
            num("52",50), mul(36), num("51",50), mul(36),
            num("50",50), mul(36), num("49",50),
        )
        compact_ref.arrange(RIGHT, buff=0.16)

        full_line_ref = VGroup(compact_ref, dots.copy()).arrange(RIGHT, buff=0.2)
        full_line_ref.move_to(UP * 1.3)

        dots.move_to(full_line_ref[1].get_center())
        dots.set_opacity(0)

        self.play(
            *[all_mobs[i].animate(rate_func=rate_functions.ease_in_out_sine)
                .move_to(full_line_ref[0][i].get_center())
                .scale(full_line_ref[0][i].height / all_mobs[i].height)
              for i in range(len(all_mobs))],
            dots.animate.set_opacity(1),
            run_time=0.85,
        )
        self.wait(0.3)

        # ── STEP 6: = 52! fades up from below ────────────────────────────
        eq_text  = Text("=", font_size=46, color="#555555")
        fact_lbl = Text("52!", font_size=62, color="#FFD700", weight=BOLD)
        fact_lbl.set_stroke(BLACK, width=2, background=True)

        eq_row = VGroup(eq_text, fact_lbl).arrange(RIGHT, buff=0.3)
        eq_row.next_to(full_line_ref, DOWN, buff=0.5)

        self.play(
            FadeIn(eq_row, shift=UP*0.2),
            rate_func=rate_functions.ease_out_cubic,
            run_time=0.6,
        )
        self.wait(0.8)

        # ── STEP 7: everything dissolves, 52! drifts to center and grows ──
        all_except_fact = VGroup(*all_mobs, dots, eq_text)
        self.play(
            FadeOut(all_except_fact),
            fact_lbl.animate(rate_func=rate_functions.ease_in_out_sine)
                    .scale(2.3).move_to(ORIGIN),
            run_time=0.8,
        )
        self.wait(0.7)

        # ── STEP 8: 52! drifts to top, number rows fade in one by one ────
        self.play(
            fact_lbl.animate(rate_func=rate_functions.ease_in_out_cubic)
                    .scale(0.42).to_edge(UP, buff=0.5),
            run_time=0.6,
        )

        eq2 = Text("=", font_size=30, color="#555555")
        eq2.set_stroke(BLACK, width=1, background=True)

        row_strs = [
            "80,658,175,170,943,",
            "878,571,660,636,856,",
            "403,766,975,289,505,",
            "440,883,277,824,000,",
            "000,000,000,000",
        ]
        number_rows = VGroup(*[
            Text(r, font_size=29, color=WHITE, font="Courier New")
            for r in row_strs
        ])
        number_rows.set_stroke(BLACK, width=1, background=True)
        number_rows.arrange(DOWN, buff=0.15, aligned_edge=LEFT)

        block = VGroup(eq2, number_rows).arrange(RIGHT, buff=0.3, aligned_edge=UP)
        block.move_to(DOWN * 0.25)

        self.play(FadeIn(eq2, shift=UP*0.1), run_time=0.35)

        for row in number_rows:
            self.play(
                FadeIn(row, shift=UP*0.08),
                rate_func=rate_functions.ease_out_sine,
                run_time=0.28,
            )

        self.wait(0.7)

        # ── STEP 9: "67 digits" fades in at bottom ────────────────────────
        digit_note = Text("67 digits.", font_size=24, color="#FFD700", weight=BOLD)
        digit_note.set_stroke(BLACK, width=1, background=True)
        digit_note.to_edge(DOWN, buff=0.5)
        self.play(FadeIn(digit_note, shift=UP*0.1), run_time=0.5)
        self.wait(1.0)

        # ── STEP 10: possibilities line fades in below the number ─────────
        poss_line = Text(
            "80,658,175,170,943,878,571,660,636,856,403,766,975,\n"
            "289,505,440,883,277,824,000,000,000,000\n"
            "possible ways to shuffle a deck of cards.",
            font_size=20, color="#AAAAAA", line_spacing=1.4,
        )
        poss_line.set_stroke(BLACK, width=1, background=True)
        poss_line.next_to(number_rows, DOWN, buff=0.35)

        self.play(FadeIn(poss_line, shift=UP*0.1), run_time=0.7)
        self.wait(2.0)

        # ── STEP 11: fade everything out, chess line fades in ─────────────
        self.play(
            FadeOut(VGroup(fact_lbl, eq2, number_rows, digit_note, poss_line)),
            run_time=0.8,
        )

        chess_line = Text(
            "But not more than the possibilities of chess.",
            font_size=38, color=WHITE, weight=BOLD,
        )
        chess_line.set_stroke(BLACK, width=2, background=True)
        chess_line.move_to(ORIGIN)

        self.play(FadeIn(chess_line, shift=UP*0.15), run_time=0.9)
        self.wait(2.5)
        self.play(FadeOut(chess_line), run_time=0.6)