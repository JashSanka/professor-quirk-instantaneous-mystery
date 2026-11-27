import manim as m
from components import (
    COLOR_BG,
    COLOR_CYAN,
    COLOR_GOLD,
    COLOR_GREEN,
    COLOR_ORANGE,
    COLOR_PANEL_BG,
    COLOR_RED,
    COLOR_SURFACE,
    COLOR_TEXT_WHITE,
    DialoguePanel,
    ProfessorQuirk,
    configure_camera,
    create_scene_header,
    fit_mobject_in_width,
)


# ==============================================================================
# SCENE 4: UNDERSTANDING THE LIMIT (Synced to Global 179.30s -> 259.40s; Target: 80.1s)
# ==============================================================================
class Scene4UnderstandingTheLimit(m.Scene):
    def setup(self):
        configure_camera(self)

    def construct(self):
        # 1. Background
        bg = m.FullScreenRectangle(color=COLOR_BG, fill_color=COLOR_BG, fill_opacity=1)
        self.add(bg)

        # 2. Episode Title
        title, title_line = create_scene_header("SCENE 4: UNDERSTANDING THE LIMIT")

        # 3. Dialogue Panel & Professor Quirk (VO local 0.91s -> 9.50s)
        dialogue = DialoguePanel(
            "Here lies the heart of calculus! The formal definition of the derivative."
        ).to_edge(m.DOWN, buff=0.35)

        quirk = ProfessorQuirk().scale(0.85).move_to([-4.8, -1.4, 0])

        self.play(
            m.FadeIn(title),
            m.Create(title_line),
            m.FadeIn(dialogue),
            m.FadeIn(quirk, shift=m.UP * 0.3),
            run_time=1.8,
        )

        # 4. Derivative Definition Banner
        def_card = m.VGroup(
            m.RoundedRectangle(
                corner_radius=0.2,
                width=10.0,
                height=1.35,
                color=COLOR_GOLD,
                fill_color=COLOR_SURFACE,
                fill_opacity=0.95,
                stroke_width=2.5,
            ),
            m.MathTex(
                r"f'(a) = \lim_{h \to 0} \frac{f(a+h) - f(a)}{h}",
                font_size=32,
                color=COLOR_GOLD,
            ),
        ).move_to([1.2, 2.15, 0])
        def_card[1].move_to(def_card[0].get_center())

        self.play(m.FadeIn(def_card, shift=m.DOWN * 0.2), run_time=1.8)
        self.play(m.Indicate(def_card[1], color=COLOR_CYAN), run_time=1.2)
        self.wait(5.50)

        # 5. Why direct substitution fails: Indeterminate Form 0 / 0 (VO local 10.52s -> 18.08s)
        dialogue.set_line(
            self,
            "Why can't we plug h = 0 directly into the original fraction? Look what happens!",
        )

        sub_fail = m.MathTex(
            r"\text{Direct substitution } (h = 0) \implies \frac{(2+0)^2 - 4}{0} = \frac{0}{0} \quad (\text{Indeterminate Form!})",
            font_size=21,
            color=COLOR_RED,
        ).move_to([1.2, 0.95, 0])
        fit_mobject_in_width(sub_fail, max_width=10.2)

        fail_box = m.SurroundingRectangle(
            sub_fail, color=COLOR_RED, buff=0.16, stroke_width=2
        )

        self.play(
            m.Write(sub_fail),
            m.Create(fail_box),
            run_time=2.2,
        )
        self.wait(5.35)

        # 6. Explanation: 0/0 is indeterminate (VO local 18.66s -> 29.35s)
        dialogue.set_line(
            self,
            "We cannot divide by zero! But h is approaching zero \u2014 getting closer and closer without ever being zero. So we simplify first!",
        )
        self.wait(9.95)

        self.play(
            m.FadeOut(sub_fail),
            m.FadeOut(fail_box),
            run_time=0.9,
        )

        # 7. Step-by-Step Algebraic Derivation (VO local 30.10s -> 36.67s)
        dialogue.set_line(
            self,
            "Let us evaluate f'(2) for f(x) = x\u00b2 step by step through rigorous algebra!",
        )

        step1 = m.MathTex(
            r"\mathbf{Step\ 1:\ Substitute} \quad f'(2) = \lim_{h \to 0} \frac{(2+h)^2 - 4}{h}",
            font_size=23,
            color=COLOR_CYAN,
        ).move_to([1.1, 1.15, 0])
        fit_mobject_in_width(step1, max_width=10.2)

        self.play(m.Write(step1), run_time=2.0)
        self.wait(5.25)

        # Step 2: Expand binomial (VO local 37.95s -> 46.22s)
        dialogue.set_line(
            self,
            "Step 2: Expand the binomial (2 + h)\u00b2 = 4 + 4h + h\u00b2.",
        )

        step2 = m.MathTex(
            r"\mathbf{Step\ 2:\ Expand} \quad\quad = \lim_{h \to 0} \frac{4 + 4h + h^2 - 4}{h}",
            font_size=23,
            color=COLOR_TEXT_WHITE,
        ).next_to(step1, m.DOWN, buff=0.28, aligned_edge=m.LEFT)

        self.play(m.Write(step2), run_time=2.0)
        self.wait(6.15)

        # Step 3: Simplify (VO local 46.66s -> 55.73s)
        dialogue.set_line(
            self,
            "The h terms cancel! Since h approaches zero but is not equal to zero, we can safely cancel h from the numerator and denominator.",
        )

        step3a = m.MathTex(
            r"\mathbf{Step\ 3:\ Simplify} \quad\quad = \lim_{h \to 0} \frac{4h + h^2}{h} = \lim_{h \to 0} \frac{h(4+h)}{h} \quad (h \neq 0)",
            font_size=22,
            color=COLOR_ORANGE,
        ).next_to(step2, m.DOWN, buff=0.28, aligned_edge=m.LEFT)
        fit_mobject_in_width(step3a, max_width=10.4)

        step3b = m.MathTex(
            r"= \lim_{h \to 0} (4 + h)",
            font_size=24,
            color=COLOR_GOLD,
        ).next_to(step3a, m.DOWN, buff=0.24, aligned_edge=m.LEFT).shift(m.RIGHT * 2.3)

        self.play(m.Write(step3a), run_time=2.2)
        self.wait(2.5)
        self.play(m.Write(step3b), run_time=1.6)
        self.play(m.Indicate(step3b, color=COLOR_GOLD), run_time=0.9)
        self.wait(1.75)

        # Step 4: Evaluate the limit as h -> 0 (VO local 56.21s -> 70.09s)
        dialogue.set_line(
            self,
            "We are now evaluating the limit of the simplified expression, not substituting zero into the original fraction.",
        )

        step4 = m.MathTex(
            r"\mathbf{Step\ 4:\ Evaluate} \quad\quad f'(2) = 4 + 0 = \mathbf{4}",
            font_size=26,
            color=COLOR_GREEN,
        ).next_to(step3b, m.DOWN, buff=0.28, aligned_edge=m.LEFT).shift(m.LEFT * 2.3)

        result_box = m.SurroundingRectangle(
            step4, color=COLOR_GREEN, buff=0.15, stroke_width=2.5
        )

        self.play(
            m.Write(step4),
            m.Create(result_box),
            run_time=2.2,
        )
        self.wait(11.85)

        # 8. Quirk's grand triumph (VO local 70.94s -> 76.83s)
        dialogue.set_line(
            self,
            "The number four! Exactly the tangent slope we observed as secants approached the tangent on our graph!",
        )
        self.play(quirk.animate.shift(m.UP * 0.18), run_time=0.4)
        self.play(quirk.animate.shift(m.DOWN * 0.18), run_time=0.4)
        self.wait(5.25)

        # 9. Transition to Real-World Application (VO local 77.52s -> 79.64s)
        dialogue.set_line(
            self,
            "Now let us harness this mathematical power to conquer real-world speed and motion!",
        )

        summary_card = m.VGroup(
            m.RoundedRectangle(
                corner_radius=0.18,
                width=8.4,
                height=1.6,
                color=COLOR_GOLD,
                fill_color=COLOR_PANEL_BG,
                fill_opacity=0.98,
                stroke_width=2,
            ),
            m.Text(
                "Limit Solves the Mystery:\n"
                "Algebraically resolves indeterminate 0/0 before evaluating h \u2192 0!",
                font_size=18,
                weight=m.BOLD,
                color=COLOR_GOLD,
                line_spacing=0.9,
            ),
        ).move_to([1.2, 0.25, 0])
        summary_card[1].move_to(summary_card[0].get_center())

        self.play(
            m.FadeOut(def_card),
            m.FadeOut(step1),
            m.FadeOut(step2),
            m.FadeOut(step3a),
            m.FadeOut(step3b),
            m.FadeOut(step4),
            m.FadeOut(result_box),
            m.FadeIn(summary_card, shift=m.UP * 0.2),
            run_time=2.2,
        )
        self.wait(0.1)
