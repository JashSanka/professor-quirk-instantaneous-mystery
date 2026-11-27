import manim as m
from components import (
    COLOR_BG,
    COLOR_CYAN,
    COLOR_GOLD,
    COLOR_GREEN,
    COLOR_ORANGE,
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
# SCENE 5: REAL-LIFE APPLICATION — VELOCITY (Synced to Global 259.40s -> 302.90s; Target: 43.5s)
# ==============================================================================
class Scene5RealLifeVelocity(m.Scene):
    def setup(self):
        configure_camera(self)

    def construct(self):
        # 1. Background
        bg = m.FullScreenRectangle(color=COLOR_BG, fill_color=COLOR_BG, fill_opacity=1)
        self.add(bg)

        # 2. Episode Title
        title, title_line = create_scene_header("SCENE 5: REAL-LIFE APPLICATION \u2014 VELOCITY")

        # 3. Dialogue Panel & Professor Quirk (VO local 0.49s -> 5.26s)
        dialogue = DialoguePanel(
            "Back to our car! Its position is modelled by s(t) = t\u00b2, measured in metres with time in seconds."
        ).to_edge(m.DOWN, buff=0.35)

        quirk = ProfessorQuirk().scale(0.85).move_to([-4.8, -1.4, 0])

        self.play(
            m.FadeIn(title),
            m.Create(title_line),
            m.FadeIn(dialogue),
            m.FadeIn(quirk, shift=m.UP * 0.3),
            run_time=1.4,
        )

        # 4. Position-Time Graph with clear axes and units
        axes = m.Axes(
            x_range=[0, 4, 1],
            y_range=[0, 16, 4],
            x_length=4.5,
            y_length=3.4,
            axis_config={
                "color": COLOR_TEXT_MUTED,
                "stroke_width": 2,
                "include_numbers": True,
                "font_size": 15,
            },
        ).move_to([-0.4, 0.75, 0])

        x_label = m.Text("Time t (s)", font_size=13, color=COLOR_TEXT_MUTED).next_to(
            axes.x_axis.get_right(), m.DOWN, buff=0.22
        )
        y_label = m.Text("Position s (m)", font_size=13, color=COLOR_TEXT_MUTED).next_to(
            axes.y_axis.get_top(), m.LEFT, buff=0.18
        )
        clamp_to_screen(y_label)

        pos_curve = axes.plot(
            lambda t: t**2, x_range=[0, 3.8], color=COLOR_CYAN, stroke_width=3
        )
        graph_label = m.MathTex(r"s(t) = t^2", font_size=22, color=COLOR_CYAN).next_to(
            axes.c2p(3.2, 10.24), m.UP + m.LEFT, buff=0.1
        )

        self.play(
            m.Create(axes),
            m.Write(x_label),
            m.Write(y_label),
            m.Create(pos_curve),
            m.Write(graph_label),
            run_time=3.0,
        )
        self.wait(1.75)

        # Trace a moving point along s(t) = t^2 (VO local 6.36s -> 12.04s)
        dialogue.set_line(
            self,
            "Watch how the position s(t) curves upward faster and faster as time passes!",
        )
        tracer = m.Dot(axes.c2p(0, 0), radius=0.09, color=COLOR_ORANGE)
        self.play(m.FadeIn(tracer), run_time=0.6)
        self.play(
            m.MoveAlongPath(
                tracer,
                axes.plot(lambda t: t**2, x_range=[0, 3.5]),
            ),
            run_time=4.0,
            rate_func=m.linear,
        )
        self.play(m.FadeOut(tracer), run_time=0.6)
        self.wait(0.90)

        # 5. Physics Formula Panel revealed step-by-step (VO local 13.07s -> 19.24s)
        dialogue.set_line(
            self,
            "The derivative of position s(t) with respect to time t is instantaneous velocity v(t)!",
        )

        card_x = 4.65
        panel_box = m.RoundedRectangle(
            corner_radius=0.18,
            width=4.45,
            height=3.6,
            color=COLOR_GOLD,
            fill_color=COLOR_SURFACE,
            fill_opacity=0.95,
            stroke_width=2,
        ).move_to([card_x, 0.75, 0])
        panel_title = m.Text(
            "Position to Velocity", font_size=16, weight=m.BOLD, color=COLOR_GOLD
        ).move_to([card_x, 2.15, 0])
        eq_def = m.MathTex(
            r"v(t) = \frac{ds}{dt} = s'(t)", font_size=22, color=COLOR_TEXT_WHITE
        ).move_to([card_x, 1.5, 0])
        eq_deriv = m.MathTex(
            r"\frac{d}{dt}[t^2] = 2t", font_size=24, color=COLOR_CYAN
        ).move_to([card_x, 0.85, 0])
        eq_at = m.MathTex(
            r"\text{At } t = 2\text{ s}:", font_size=20, color=COLOR_GOLD
        ).move_to([card_x, 0.2, 0])
        eq_val = m.MathTex(
            r"v(2) = 2(2) = \mathbf{4\text{ m/s}}", font_size=24, color=COLOR_GREEN
        ).move_to([card_x, -0.45, 0])

        physics_panel = m.VGroup(panel_box, panel_title, eq_def, eq_deriv, eq_at, eq_val)
        clamp_to_screen(physics_panel)

        self.play(m.FadeIn(panel_box), m.Write(panel_title), run_time=1.3)
        self.play(m.Write(eq_def), run_time=1.6)
        self.wait(3.50)

        # VO local 20.03s -> 27.10s
        dialogue.set_line(
            self,
            "Using our limit result, the derivative of t\u00b2 is 2t. At t = 2 s, v(2) = 4 m/s!",
        )
        self.play(m.Write(eq_deriv), run_time=1.6)
        self.wait(1.95)
        self.play(m.Write(eq_at), m.Write(eq_val), run_time=1.8)
        self.wait(1.8)

        # VO local 27.80s -> 31.86s
        dialogue.set_line(
            self,
            "The derivative of position gives velocity. Speed is the magnitude of velocity. Since our car is moving in the positive direction, both have the same numerical value: four metres per second.",
        )
        self.wait(4.45)

        # 6. Tangent Line to Position Curve at t=2 (VO local 32.87s -> 38.36s)
        dialogue.set_line(
            self,
            "The tangent slope of this position-time curve gives the car's exact instantaneous velocity!",
        )

        dot_p = m.Dot(axes.c2p(2, 4), radius=0.09, color=COLOR_GOLD)
        p_lbl = m.MathTex(r"(2\text{ s},\, 4\text{ m})", font_size=15, color=COLOR_GOLD).next_to(
            dot_p, m.DOWN + m.RIGHT, buff=0.12
        )
        tangent = axes.plot(
            lambda t: 4 * (t - 2) + 4, x_range=[1.0, 3.4], color=COLOR_RED, stroke_width=3.5
        )
        tan_label = m.Text(
            "Tangent Slope = 4 m/s", font_size=14, weight=m.BOLD, color=COLOR_RED
        ).move_to(axes.c2p(1.25, 11.5))

        self.play(
            m.FadeIn(dot_p),
            m.Write(p_lbl),
            m.Create(tangent),
            m.Write(tan_label),
            run_time=2.2,
        )
        self.play(
            m.Indicate(eq_val, color=COLOR_GREEN),
            m.Indicate(tan_label, color=COLOR_RED),
            run_time=1.2,
        )
        self.wait(2.35)

        # 7. Transition to Scene 6 (VO local 39.19s -> 42.88s)
        dialogue.set_line(
            self,
            "Now let us inject this mathematical algorithm into the INSTANT-O-METER!",
        )
        self.wait(3.90)
