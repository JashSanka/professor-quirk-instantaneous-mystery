import manim as m
from components import (
    COLOR_BG,
    COLOR_BLUE,
    COLOR_CYAN,
    COLOR_GOLD,
    COLOR_GREEN,
    COLOR_ORANGE,
    COLOR_PANEL_BG,
    COLOR_RED,
    COLOR_SURFACE,
    COLOR_TEXT_MUTED,
    COLOR_TEXT_WHITE,
    DialoguePanel,
    ProfessorQuirk,
    clamp_to_screen,
    configure_camera,
    create_scene_header,
)


# ==============================================================================
# SCENE 3: SECANTS APPROACH TANGENTS (Synced to Global 101.10s -> 179.30s; Target: 78.2s)
# ==============================================================================
class Scene3SecantsBecomeTangents(m.Scene):
    def setup(self):
        configure_camera(self)

    def _make_rise_run(self, axes: m.Axes, x1: float, y1: float, x2: float, y2: float) -> m.VGroup:
        """Create dashed horizontal (h) and vertical (Δy) legs between P and Q."""
        corner = axes.c2p(x2, y1)
        p_pt = axes.c2p(x1, y1)
        q_pt = axes.c2p(x2, y2)
        run_line = m.DashedLine(p_pt, corner, color=COLOR_GOLD, stroke_width=2)
        rise_line = m.DashedLine(corner, q_pt, color=COLOR_ORANGE, stroke_width=2)
        return m.VGroup(run_line, rise_line)

    def construct(self):
        # 1. Background
        bg = m.FullScreenRectangle(color=COLOR_BG, fill_color=COLOR_BG, fill_opacity=1)
        self.add(bg)

        # 2. Episode Title
        title, title_line = create_scene_header("SCENE 3: SECANTS APPROACH TANGENTS")

        # 3. Dialogue Panel & Professor Quirk (VO local 0.70s -> 7.50s)
        dialogue = DialoguePanel(
            "Welcome to the geometry laboratory! Let us investigate the parabola f(x) = x\u00b2."
        ).to_edge(m.DOWN, buff=0.35)

        quirk = ProfessorQuirk().scale(0.85).move_to([-4.8, -1.4, 0])

        self.play(
            m.FadeIn(title),
            m.Create(title_line),
            m.FadeIn(dialogue),
            m.FadeIn(quirk, shift=m.UP * 0.3),
            run_time=1.4,
        )

        # 4. Construct Coordinate System and Parabola
        axes = m.Axes(
            x_range=[0, 4, 1],
            y_range=[0, 16, 4],
            x_length=4.6,
            y_length=3.6,
            axis_config={
                "color": COLOR_TEXT_MUTED,
                "stroke_width": 2,
                "include_numbers": True,
                "font_size": 16,
            },
        ).move_to([-0.3, 0.7, 0])

        x_lbl = m.MathTex("x", font_size=18, color=COLOR_TEXT_MUTED).next_to(
            axes.x_axis.get_right(), m.DOWN, buff=0.18
        )
        y_lbl = m.MathTex("f(x)", font_size=18, color=COLOR_TEXT_MUTED).next_to(
            axes.y_axis.get_top(), m.LEFT, buff=0.18
        )

        curve = axes.plot(lambda x: x**2, x_range=[0, 3.8], color=COLOR_CYAN, stroke_width=3)
        func_label = m.MathTex(r"f(x) = x^2", font_size=24, color=COLOR_CYAN).next_to(
            axes.c2p(3.5, 12.25), m.UP + m.LEFT, buff=0.12
        )

        self.play(
            m.Create(axes),
            m.Write(x_lbl),
            m.Write(y_lbl),
            m.Create(curve),
            m.Write(func_label),
            run_time=2.5,
        )
        self.wait(4.50)

        # 5. Fixed Point P (2, 4) (VO local 8.59s -> 14.37s)
        dialogue.set_line(
            self,
            "We fix a point P at x = 2, where f(2) = 4. This is our target instant!",
        )

        dot_p = m.Dot(axes.c2p(2, 4), radius=0.09, color=COLOR_GOLD)
        label_p = m.MathTex(r"P\,(2, 4)", font_size=18, color=COLOR_GOLD).next_to(
            dot_p, m.UP + m.LEFT, buff=0.15
        )

        self.play(
            m.FadeIn(dot_p, scale=1.5),
            m.Write(label_p),
            run_time=1.5,
        )
        self.wait(4.75)

        # 6. Moving Point Q and Secant Line (VO local 15.45s -> 21.34s)
        dialogue.set_line(
            self,
            "Pick a second point Q at distance h. A line through two distinct points is a SECANT line!",
        )

        card_x = 4.65
        calc_card = m.VGroup(
            m.RoundedRectangle(
                corner_radius=0.18,
                width=4.35,
                height=3.65,
                color=COLOR_GOLD,
                fill_color=COLOR_SURFACE,
                fill_opacity=0.95,
                stroke_width=2,
            ).move_to([card_x, 0.75, 0]),
            m.Text(
                "Secant Slope (Average Rate)",
                font_size=15,
                weight=m.BOLD,
                color=COLOR_GOLD,
            ).move_to([card_x, 2.25, 0]),
            m.MathTex(
                r"m_{\text{sec}} = \frac{f(2+h) - f(2)}{h}",
                font_size=20,
                color=COLOR_TEXT_WHITE,
            ).move_to([card_x, 1.65, 0]),
            m.MathTex(
                r"= \frac{(2+h)^2 - 4}{h} = 4 + h",
                font_size=19,
                color=COLOR_CYAN,
            ).move_to([card_x, 1.15, 0]),
        )
        clamp_to_screen(calc_card)

        self.play(m.FadeIn(calc_card), run_time=1.5)
        self.wait(4.70)

        # Step 1: h = 1 -> Q at (3, 9), slope = 5 (VO local 22.26s -> 29.85s)
        dialogue.set_line(
            self,
            "For f(x) = x\u00b2, the secant slope simplifies to 4 + h. Watch what happens as h shrinks!",
        )

        dot_q = m.Dot(axes.c2p(3, 9), radius=0.09, color=COLOR_ORANGE)
        label_q = m.MathTex(r"Q\,(3, 9)", font_size=16, color=COLOR_ORANGE).next_to(
            dot_q, m.RIGHT, buff=0.12
        )
        secant_line = axes.plot(
            lambda x: 5 * (x - 2) + 4, x_range=[1.2, 3.5], color=COLOR_BLUE, stroke_width=2.5
        )
        rise_run = self._make_rise_run(axes, 2, 4, 3, 9)

        step1_text = m.MathTex(
            r"h = 1 \implies m = 4 + 1 = 5",
            font_size=17,
            color=COLOR_ORANGE,
        ).move_to([card_x, 0.55, 0])

        h_lbl = m.MathTex("h", font_size=16, color=COLOR_GOLD).next_to(
            rise_run[0], m.DOWN, buff=0.08
        )
        dy_lbl = m.MathTex(r"\Delta y", font_size=16, color=COLOR_ORANGE).next_to(
            rise_run[1], m.RIGHT, buff=0.08
        )

        self.play(
            m.FadeIn(dot_q),
            m.Write(label_q),
            m.Create(rise_run),
            m.Write(h_lbl),
            m.Write(dy_lbl),
            m.Create(secant_line),
            m.Write(step1_text),
            run_time=2.5,
        )
        self.wait(5.90)

        # Step 2: h = 0.5 -> Q at (2.5, 6.25), slope = 4.5 (VO local 31.27s -> 36.22s)
        dialogue.set_line(
            self,
            "Shrink h to 0.5. Q moves closer to P and the secant slope decreases!",
        )

        new_dot_q_05 = m.Dot(axes.c2p(2.5, 6.25), radius=0.09, color=COLOR_ORANGE)
        new_label_q_05 = m.MathTex(r"Q\,(2.5, 6.25)", font_size=16, color=COLOR_ORANGE).next_to(
            new_dot_q_05, m.RIGHT, buff=0.12
        )
        new_secant_05 = axes.plot(
            lambda x: 4.5 * (x - 2) + 4, x_range=[1.2, 3.4], color=COLOR_BLUE, stroke_width=2.5
        )
        new_rise_run_05 = self._make_rise_run(axes, 2, 4, 2.5, 6.25)

        step2_text = m.MathTex(
            r"h = 0.5 \implies m = 4 + 0.5 = 4.5",
            font_size=17,
            color=COLOR_GOLD,
        ).move_to([card_x, 0.05, 0])

        self.play(
            m.FadeOut(h_lbl),
            m.FadeOut(dy_lbl),
            m.Transform(dot_q, new_dot_q_05),
            m.Transform(label_q, new_label_q_05),
            m.Transform(rise_run, new_rise_run_05),
            m.Transform(secant_line, new_secant_05),
            m.Write(step2_text),
            run_time=2.5,
        )
        self.wait(3.00)

        # Step 3: h = 0.1 -> Q at (2.1, 4.41), slope = 4.1 (VO local 37.37s -> 43.74s)
        dialogue.set_line(
            self,
            "Even closer! When h = 0.1, Q almost touches P. Watch the slope approach 4!",
        )

        new_dot_q_01 = m.Dot(axes.c2p(2.1, 4.41), radius=0.09, color=COLOR_ORANGE)
        new_label_q_01 = m.MathTex(r"Q\,(2.1, 4.41)", font_size=16, color=COLOR_ORANGE).next_to(
            new_dot_q_01, m.RIGHT, buff=0.12
        )
        new_secant_01 = axes.plot(
            lambda x: 4.1 * (x - 2) + 4, x_range=[1.2, 3.4], color=COLOR_BLUE, stroke_width=2.5
        )
        new_rise_run_01 = self._make_rise_run(axes, 2, 4, 2.1, 4.41)

        step3_text = m.MathTex(
            r"h = 0.1 \implies m = 4 + 0.1 = 4.1",
            font_size=17,
            color=COLOR_CYAN,
        ).move_to([card_x, -0.45, 0])

        self.play(
            m.Transform(dot_q, new_dot_q_01),
            m.Transform(label_q, new_label_q_01),
            m.Transform(rise_run, new_rise_run_01),
            m.Transform(secant_line, new_secant_01),
            m.Write(step3_text),
            run_time=2.5,
        )
        self.wait(4.55)

        # Step 4: h = 0.01 -> Q at (2.01, 4.0401), slope = 4.01 (VO local 45.03s -> 55.59s)
        dialogue.set_line(
            self,
            "h = 0.01! Q is barely visible from P. The slope is now 4.01 \u2014 almost exactly 4!",
        )

        new_dot_q_001 = m.Dot(axes.c2p(2.01, 4.0401), radius=0.09, color=COLOR_ORANGE)
        new_label_q_001 = m.MathTex(r"Q\,(2.01,\, 4.04)", font_size=15, color=COLOR_ORANGE).next_to(
            new_dot_q_001, m.UR, buff=0.12
        )
        new_secant_001 = axes.plot(
            lambda x: 4.01 * (x - 2) + 4, x_range=[1.2, 3.4], color=COLOR_BLUE, stroke_width=2.5
        )
        new_rise_run_001 = self._make_rise_run(axes, 2, 4, 2.01, 4.0401)

        step4_text = m.MathTex(
            r"h = 0.01 \implies m = 4 + 0.01 = 4.01",
            font_size=17,
            color=COLOR_GREEN,
        ).move_to([card_x, -0.95, 0])

        self.play(
            m.Transform(dot_q, new_dot_q_001),
            m.Transform(label_q, new_label_q_001),
            m.Transform(rise_run, new_rise_run_001),
            m.Transform(secant_line, new_secant_001),
            m.Write(step4_text),
            run_time=3.0,
        )
        self.wait(8.45)

        # 9. The Tangent Line (h -> 0, slope -> 4) (VO local 57.06s -> 62.64s)
        dialogue.set_line(
            self,
            "The tangent slope is the LIMITING VALUE of these secant slopes \u2014 and that limit is 4!",
        )

        tangent_line = axes.plot(
            lambda x: 4 * (x - 2) + 4, x_range=[1.1, 3.4], color=COLOR_RED, stroke_width=3.5
        )
        tangent_label = m.Text(
            "TANGENT (Slope = 4)", font_size=15, weight=m.BOLD, color=COLOR_RED
        ).move_to(axes.c2p(1.2, 11))

        self.play(
            m.FadeOut(dot_q),
            m.FadeOut(label_q),
            m.FadeOut(rise_run),
            m.Transform(secant_line, tangent_line),
            m.Write(tangent_label),
            run_time=3.2,
        )
        self.wait(3.00)

        # 10. Key Insights Recap Panel (VO local 63.87s -> 70.17s)
        dialogue.set_line(
            self,
            "Two points define a secant. As Q approaches P, the secant slope approaches the tangent slope!",
        )

        recap_card = m.VGroup(
            m.RoundedRectangle(
                corner_radius=0.18,
                width=4.35,
                height=3.65,
                color=COLOR_RED,
                fill_color=COLOR_PANEL_BG,
                fill_opacity=0.98,
                stroke_width=2.5,
            ).move_to([card_x, 0.75, 0]),
            m.Text(
                "The Grand Insight", font_size=18, weight=m.BOLD, color=COLOR_GOLD
            ).move_to([card_x, 2.1, 0]),
            m.MathTex(
                r"\text{Secant Slope} \longrightarrow \text{Tangent Slope}",
                font_size=19,
                color=COLOR_CYAN,
            ).move_to([card_x, 1.5, 0]),
            m.MathTex(
                r"\text{Average Rate} \longrightarrow \text{Instantaneous Rate}",
                font_size=18,
                color=COLOR_GREEN,
            ).move_to([card_x, 0.9, 0]),
            m.MathTex(
                r"\text{Exact Slope at } x=2 \text{ is } 4!",
                font_size=20,
                color=COLOR_RED,
            ).move_to([card_x, 0.2, 0]),
            m.MathTex(
                r"h \to 0 \implies m_{\text{sec}} \to 4",
                font_size=21,
                color=COLOR_GOLD,
            ).move_to([card_x, -0.45, 0]),
        )
        clamp_to_screen(recap_card)

        self.play(
            m.FadeOut(calc_card),
            m.FadeOut(step1_text),
            m.FadeOut(step2_text),
            m.FadeOut(step3_text),
            m.FadeOut(step4_text),
            m.FadeIn(recap_card, shift=m.UP * 0.2),
            run_time=2.5,
        )
        self.wait(4.10)

        # 11. Closing Transition Question (VO local 71.05s -> 77.23s)
        dialogue.set_line(
            self,
            "A geometric miracle! But how do we calculate that exact slope 4 algebraically?",
        )
        self.wait(6.75)
