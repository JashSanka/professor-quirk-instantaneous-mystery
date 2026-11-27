import manim as m
from components import (
    COLOR_BG,
    COLOR_CYAN,
    COLOR_GOLD,
    COLOR_ORANGE,
    COLOR_PANEL_BG,
    COLOR_RED,
    COLOR_SURFACE,
    COLOR_TEXT_MUTED,
    COLOR_TEXT_WHITE,
    CartoonCar,
    DialoguePanel,
    ProfessorQuirk,
    clamp_to_screen,
    configure_camera,
    create_scene_header,
)


# ==============================================================================
# SCENE 2: THE AVERAGE SPEED TRAP (Synced to Global 39.80s -> 101.10s; Target: 61.3s)
# ==============================================================================
class Scene2TheAverageSpeedTrap(m.Scene):
    def setup(self):
        configure_camera(self)

    def construct(self):
        # 1. Background
        bg = m.FullScreenRectangle(color=COLOR_BG, fill_color=COLOR_BG, fill_opacity=1)
        self.add(bg)

        # 2. Episode Title
        title, title_line = create_scene_header("SCENE 2: THE AVERAGE SPEED TRAP")

        # 3. Dialogue Panel & Professor Quirk (VO local 0.32s -> 4.56s)
        dialogue = DialoguePanel(
            "To solve the mystery, we must understand what average speed really measures!"
        ).to_edge(m.DOWN, buff=0.35)

        quirk = ProfessorQuirk().scale(0.85).move_to([-4.8, -1.4, 0])

        self.play(
            m.FadeIn(title),
            m.Create(title_line),
            m.FadeIn(dialogue),
            m.FadeIn(quirk, shift=m.UP * 0.3),
            run_time=1.4,
        )
        self.wait(3.55)

        # 4. Define Average Rate of Change (VO local 5.17s -> 11.27s)
        dialogue.set_line(
            self,
            "Any average rate of change compares how much the output changed to the change in input.",
        )

        general_formula = m.MathTex(
            r"\text{Average Rate of Change} = \frac{f(x_2) - f(x_1)}{x_2 - x_1}",
            font_size=22,
            color=COLOR_GOLD,
        ).move_to([1.3, 2.65, 0])

        self.play(m.Write(general_formula), run_time=1.8)
        self.wait(4.80)

        # 4b. Speed vs Velocity distinction (VO local 12.40s -> 19.66s)
        dialogue.set_line(
            self,
            "Average speed tells us distance covered per second. Average velocity tells us how position changed per second.",
        )

        speed_formula = m.MathTex(
            r"\text{Avg Speed} = \frac{\text{Total Distance}}{\text{Time}} = \frac{100\text{ m}}{5\text{ s}} = 20\text{ m/s}",
            font_size=20,
            color=COLOR_CYAN,
        ).next_to(general_formula, m.DOWN, buff=0.15)

        velocity_formula = m.MathTex(
            r"\text{Avg Velocity} = \frac{\Delta s}{\Delta t} \quad (\text{displacement, not distance})",
            font_size=20,
            color=COLOR_ORANGE,
        ).next_to(speed_formula, m.DOWN, buff=0.14)

        self.play(m.Write(speed_formula), run_time=1.8)
        self.wait(1.2)
        self.play(m.Write(velocity_formula), run_time=1.8)
        self.wait(3.90)

        # 4c. Direction clarification (VO local 21.71s -> 29.99s)
        dialogue.set_line(
            self,
            "In this journey, the car travels in one direction, so its total distance equals the magnitude of its displacement. That's why average speed and the magnitude of average velocity are equal here.",
        )
        self.wait(8.15)

        # 5. Visual Timeline showing the 5-second interval (VO local 30.62s -> 34.88s)
        dialogue.set_line(
            self,
            "Notice: this average is bound to a finite interval of 5 seconds!",
        )

        timeline_axis = m.NumberLine(
            x_range=[0, 5, 1],
            length=6.5,
            color=COLOR_TEXT_MUTED,
            include_numbers=True,
            font_size=18,
        ).move_to([1.2, -0.20, 0])
        time_label = m.Text(
            "Time t (seconds)", font_size=14, color=COLOR_TEXT_MUTED
        ).next_to(timeline_axis, m.DOWN, buff=0.22)

        interval_bracket = m.Brace(timeline_axis, m.UP, buff=0.1)
        interval_text = interval_bracket.get_text(
            r"Entire Interval: $\Delta t = 5\text{ s}$"
        ).scale(0.65)
        interval_text.set_color(COLOR_GOLD)

        self.play(
            m.Create(timeline_axis),
            m.Write(time_label),
            m.Create(interval_bracket),
            m.Write(interval_text),
            run_time=2.0,
        )
        self.wait(1.65)

        # 6. Car demonstration: steady vs non-uniform motion (VO local 34.68s -> 40.06s)
        dialogue.set_line(
            self,
            "Did the car travel at a steady 20 m/s the whole time? Not necessarily!",
        )

        car = CartoonCar().scale(0.48).move_to(timeline_axis.n2p(0) + m.UP * 0.28)
        steady_tag = m.Text(
            "Run A: Steady 20 m/s", font_size=13, color=COLOR_CYAN
        ).next_to(timeline_axis, m.LEFT, buff=0.25).shift(m.UP * 0.28)
        clamp_to_screen(steady_tag)

        self.play(
            m.FadeOut(interval_bracket),
            m.FadeOut(interval_text),
            m.FadeIn(car),
            m.FadeIn(steady_tag),
            run_time=0.6,
        )
        self.play(
            car.animate.move_to(timeline_axis.n2p(5) + m.UP * 0.28),
            run_time=2.2,
            rate_func=m.linear,
        )

        accel_tag = m.Text(
            "Run B: Accelerating (same avg!)", font_size=13, color=COLOR_ORANGE
        ).move_to(steady_tag.get_center())
        clamp_to_screen(accel_tag)
        self.play(
            car.animate.move_to(timeline_axis.n2p(0) + m.UP * 0.28),
            m.Transform(steady_tag, accel_tag),
            run_time=0.6,
        )
        self.play(
            car.animate.move_to(timeline_axis.n2p(5) + m.UP * 0.28),
            run_time=2.25,
            rate_func=m.rush_into,
        )

        # 7. Highlight the specific instant t = 2 (VO local 40.92s -> 46.61s)
        dialogue.set_line(
            self,
            "An average over five seconds cannot tell us the exact velocity at the instant t = 2!",
        )

        dot_instant = m.Dot(timeline_axis.n2p(2), radius=0.11, color=COLOR_RED)
        instant_arrow = m.Arrow(
            start=timeline_axis.n2p(2) + m.DOWN * 1.25,
            end=timeline_axis.n2p(2) + m.DOWN * 0.72,
            color=COLOR_RED,
            stroke_width=3.5,
            buff=0.05,
        )
        instant_label = m.Text(
            "Exact Instant t = 2 s  (\u0394t = 0)",
            font_size=13,
            color=COLOR_RED,
        ).next_to(instant_arrow, m.DOWN, buff=0.1)

        self.play(
            m.FadeIn(dot_instant),
            m.GrowArrow(instant_arrow),
            m.Write(instant_label),
            run_time=1.5,
        )
        self.wait(4.80)

        # 8. Contrast: Interval vs Single Point (VO local 47.81s -> 54.11s)
        dialogue.set_line(
            self,
            "An interval needs two moments in time. An instant is just ONE point \u2014 no elapsed time!",
        )

        comparison_box = m.VGroup(
            m.RoundedRectangle(
                corner_radius=0.15,
                width=7.4,
                height=1.25,
                color=COLOR_GOLD,
                fill_color=COLOR_SURFACE,
                fill_opacity=0.95,
                stroke_width=2,
            ),
            m.Text(
                "Average Velocity  -->  Requires Interval (\u0394t > 0)\n"
                "Instant Velocity   -->  Single Moment (\u0394t = 0)",
                font_size=15,
                line_spacing=0.9,
                color=COLOR_TEXT_WHITE,
            ),
        ).move_to([1.4, 0.4, 0])

        self.play(
            m.FadeOut(car),
            m.FadeOut(steady_tag),
            m.FadeOut(timeline_axis),
            m.FadeOut(time_label),
            m.FadeOut(dot_instant),
            m.FadeOut(instant_arrow),
            m.FadeOut(instant_label),
            m.FadeIn(comparison_box, shift=m.UP * 0.2),
            run_time=1.3,
        )
        self.wait(5.65)

        # 9. Transition to geometry and graphs with secant preview (VO local 55.36s -> 60.33s)
        dialogue.set_line(
            self,
            "To capture velocity at an instant, we must leave arithmetic and enter the world of graphs!",
        )

        preview_axes = m.Axes(
            x_range=[0, 4, 1],
            y_range=[0, 16, 4],
            x_length=4.4,
            y_length=3.0,
            axis_config={
                "color": COLOR_TEXT_MUTED,
                "stroke_width": 2,
                "include_numbers": True,
                "font_size": 14,
            },
        ).move_to([4.1, 0.85, 0])
        preview_curve = preview_axes.plot(
            lambda x: x**2, x_range=[0, 3.8], color=COLOR_CYAN, stroke_width=2.8
        )
        preview_secant = preview_axes.plot(
            lambda x: 5 * x - 6, x_range=[1.2, 3.6], color=COLOR_ORANGE, stroke_width=2.5
        )
        dot_p = m.Dot(preview_axes.c2p(2, 4), radius=0.07, color=COLOR_GOLD)
        dot_q = m.Dot(preview_axes.c2p(3, 9), radius=0.07, color=COLOR_ORANGE)
        lbl_p = m.MathTex(r"P(2,4)", font_size=14, color=COLOR_GOLD).next_to(
            dot_p, m.UL, buff=0.08
        )
        lbl_q = m.MathTex(r"Q(3,9)", font_size=14, color=COLOR_ORANGE).next_to(
            dot_q, m.RIGHT, buff=0.08
        )
        secant_lbl = m.Text(
            "Secant: slope = 5", font_size=12, color=COLOR_ORANGE
        ).next_to(preview_axes.c2p(1.5, 1.5), m.RIGHT, buff=0.35)
        clamp_to_screen(secant_lbl)

        transition_card = m.VGroup(
            m.RoundedRectangle(
                corner_radius=0.18,
                width=5.0,
                height=1.6,
                color=COLOR_GOLD,
                fill_color=COLOR_PANEL_BG,
                fill_opacity=0.95,
                stroke_width=2,
            ),
            m.Text(
                "Next Adventure:\nThe Geometry of\nSecants and Tangents",
                font_size=18,
                weight=m.BOLD,
                color=COLOR_GOLD,
                line_spacing=0.9,
            ),
        ).move_to([-1.1, 0.85, 0])

        self.play(
            m.FadeOut(general_formula),
            m.FadeOut(speed_formula),
            m.FadeOut(velocity_formula),
            m.FadeOut(comparison_box),
            m.FadeIn(transition_card, shift=m.UP * 0.2),
            m.Create(preview_axes),
            m.Create(preview_curve),
            run_time=2.0,
        )
        self.play(
            m.FadeIn(dot_p),
            m.FadeIn(dot_q),
            m.Write(lbl_p),
            m.Write(lbl_q),
            m.Create(preview_secant),
            m.Write(secant_lbl),
            run_time=2.2,
        )
        self.wait(1.12)
