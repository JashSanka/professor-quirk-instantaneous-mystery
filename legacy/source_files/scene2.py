import manimx as m
import numpy as np

# ==============================================================================
# DESIGN & CONTENT TOKENS (Scene 2: The Average Speed Trap - 55s)
# ==============================================================================
COLOR_BG = "#13141C"
COLOR_SURFACE = "#1C2030"
COLOR_PANEL_BG = "#20263A"
COLOR_GOLD = "#E9C85B"
COLOR_CYAN = "#38BDF8"
COLOR_ORANGE = "#FB923C"
COLOR_GREEN = "#4ADE80"
COLOR_RED = "#F43F5E"
COLOR_TEXT_WHITE = "#F8FAFC"
COLOR_TEXT_MUTED = "#94A3B8"

PIXEL_WIDTH = 1280
PIXEL_HEIGHT = 720
FRAME_RATE = 30
FRAME_SHORT_SIDE = 8.0
FRAME_HEIGHT = FRAME_SHORT_SIDE * max(1.0, PIXEL_HEIGHT / PIXEL_WIDTH)


# ==============================================================================
# REUSABLE COMPONENTS
# ==============================================================================
class ProfessorQuirk(m.VGroup):
    """
    Professor Quirk character:
    - Waist-up cartoon scientist
    - Wild fluffy hair, spectacles, bushy moustache
    - White lab coat, orange waistcoat, bow tie
    - Expressive elements (mouth, eyebrows, pointing arm)
    """

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        # Body / Lab Coat & Waistcoat
        body_outline = m.Polygon(
            [-0.9, -1.3, 0],
            [0.9, -1.3, 0],
            [0.65, 0.1, 0],
            [-0.65, 0.1, 0],
            color="#FFFFFF",
            fill_color="#F1F5F9",
            fill_opacity=1.0,
            stroke_width=2,
        )
        waistcoat = m.Polygon(
            [-0.45, -1.3, 0],
            [0.45, -1.3, 0],
            [0.35, 0.0, 0],
            [0.0, -0.4, 0],
            [-0.35, 0.0, 0],
            color="#EA580C",
            fill_color=COLOR_ORANGE,
            fill_opacity=1.0,
            stroke_width=2,
        )
        buttons = m.VGroup(
            *[
                m.Dot(
                    point=[0, y, 0],
                    radius=0.04,
                    color="#7C2D12",
                    fill_opacity=1,
                )
                for y in [-0.65, -0.9, -1.15]
            ]
        )
        lapel_left = m.Polygon(
            [-0.65, 0.1, 0],
            [-0.35, 0.0, 0],
            [-0.45, -1.3, 0],
            [-0.8, -1.3, 0],
            color="#E2E8F0",
            fill_color="#FFFFFF",
            fill_opacity=1,
            stroke_width=1.5,
        )
        lapel_right = m.Polygon(
            [0.65, 0.1, 0],
            [0.35, 0.0, 0],
            [0.45, -1.3, 0],
            [0.8, -1.3, 0],
            color="#E2E8F0",
            fill_color="#FFFFFF",
            fill_opacity=1,
            stroke_width=1.5,
        )

        # Bowtie
        bowtie_left = m.Polygon(
            [0, -0.05, 0],
            [-0.32, 0.12, 0],
            [-0.32, -0.22, 0],
            color="#BE185D",
            fill_color="#E11D48",
            fill_opacity=1,
            stroke_width=1.5,
        )
        bowtie_right = m.Polygon(
            [0, -0.05, 0],
            [0.32, 0.12, 0],
            [0.32, -0.22, 0],
            color="#BE185D",
            fill_color="#E11D48",
            fill_opacity=1,
            stroke_width=1.5,
        )
        bowtie_center = m.Dot(
            [0, -0.05, 0], radius=0.08, color="#9F1239", fill_opacity=1
        )
        bowtie = m.VGroup(bowtie_left, bowtie_right, bowtie_center)

        # Head / Skin
        head = m.RoundedRectangle(
            corner_radius=0.45,
            height=1.0,
            width=0.9,
            color="#FED7AA",
            fill_color="#FFEDD5",
            fill_opacity=1.0,
            stroke_width=2,
        ).shift(m.UP * 0.45)

        # Hair
        hair_tufts = m.VGroup(
            m.Circle(
                radius=0.32, color="#E2E8F0", fill_color="#FFFFFF", fill_opacity=1
            ).shift(m.UP * 0.95 + m.LEFT * 0.45),
            m.Circle(
                radius=0.36, color="#E2E8F0", fill_color="#FFFFFF", fill_opacity=1
            ).shift(m.UP * 1.1 + m.ORIGIN),
            m.Circle(
                radius=0.32, color="#E2E8F0", fill_color="#FFFFFF", fill_opacity=1
            ).shift(m.UP * 0.95 + m.RIGHT * 0.45),
            m.Circle(
                radius=0.28, color="#E2E8F0", fill_color="#FFFFFF", fill_opacity=1
            ).shift(m.UP * 0.65 + m.LEFT * 0.55),
            m.Circle(
                radius=0.28, color="#E2E8F0", fill_color="#FFFFFF", fill_opacity=1
            ).shift(m.UP * 0.65 + m.RIGHT * 0.55),
        )

        # Glasses
        rim_left = m.Circle(
            radius=0.24, color=COLOR_GOLD, stroke_width=3, fill_opacity=0.1
        ).shift(m.UP * 0.52 + m.LEFT * 0.22)
        rim_right = m.Circle(
            radius=0.24, color=COLOR_GOLD, stroke_width=3, fill_opacity=0.1
        ).shift(m.UP * 0.52 + m.RIGHT * 0.22)
        bridge = m.Line(
            rim_left.get_right(), rim_right.get_left(), color=COLOR_GOLD, stroke_width=3
        )
        self.pupil_l = m.Dot(rim_left.get_center(), radius=0.07, color="#1E293B")
        self.pupil_r = m.Dot(rim_right.get_center(), radius=0.07, color="#1E293B")
        glint_l = m.Dot(
            rim_left.get_center() + m.UL * 0.02, radius=0.02, color="#FFFFFF"
        )
        glint_r = m.Dot(
            rim_right.get_center() + m.UL * 0.02, radius=0.02, color="#FFFFFF"
        )
        glasses = m.VGroup(
            rim_left, rim_right, bridge, self.pupil_l, self.pupil_r, glint_l, glint_r
        )

        # Eyebrows
        self.eyebrow_l = m.Line(
            [-0.38, 0.82, 0], [-0.08, 0.85, 0], color="#94A3B8", stroke_width=3
        )
        self.eyebrow_r = m.Line(
            [0.08, 0.85, 0], [0.38, 0.82, 0], color="#94A3B8", stroke_width=3
        )

        # Moustache & Nose
        nose = m.Ellipse(
            width=0.2,
            height=0.15,
            color="#FB923C",
            fill_color="#FDBA74",
            fill_opacity=1,
            stroke_width=1.5,
        ).shift(m.UP * 0.42)
        mustache_left = m.Polygon(
            [-0.02, 0.38, 0],
            [-0.42, 0.32, 0],
            [-0.32, 0.16, 0],
            [-0.02, 0.28, 0],
            color="#CBD5E1",
            fill_color="#FFFFFF",
            fill_opacity=1,
            stroke_width=1.5,
        )
        mustache_right = m.Polygon(
            [0.02, 0.38, 0],
            [0.42, 0.32, 0],
            [0.32, 0.16, 0],
            [0.02, 0.28, 0],
            color="#CBD5E1",
            fill_color="#FFFFFF",
            fill_opacity=1,
            stroke_width=1.5,
        )
        mustache = m.VGroup(mustache_left, mustache_right)

        # Mouth
        self.mouth = m.Arc(
            radius=0.12,
            start_angle=-0.2 * np.pi,
            angle=-0.6 * np.pi,
            color="#7F1D1D",
            stroke_width=2.5,
        ).shift(m.UP * 0.22)

        # Arm
        self.arm = m.VGroup(
            m.Line(
                [0.55, -0.3, 0],
                [1.15, 0.4, 0],
                color="#FFFFFF",
                stroke_width=12,
                stroke_opacity=1,
            ),
            m.Dot([1.15, 0.4, 0], radius=0.13, color="#FED7AA", fill_opacity=1),
        )

        self.add(
            body_outline,
            waistcoat,
            buttons,
            lapel_left,
            lapel_right,
            hair_tufts,
            head,
            glasses,
            self.eyebrow_l,
            self.eyebrow_r,
            nose,
            mustache,
            self.mouth,
            bowtie,
            self.arm,
        )


class CartoonCar(m.VGroup):
    """Miniature laboratory test car."""

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        body = m.RoundedRectangle(
            corner_radius=0.18,
            width=1.6,
            height=0.55,
            color="#0284C7",
            fill_color="#0EA5E9",
            fill_opacity=1.0,
            stroke_width=2,
        )
        cabin = m.RoundedRectangle(
            corner_radius=0.15,
            width=0.95,
            height=0.42,
            color="#0369A1",
            fill_color="#38BDF8",
            fill_opacity=0.9,
            stroke_width=2,
        ).shift(m.UP * 0.38 + m.LEFT * 0.1)
        wheel_back = m.Circle(
            radius=0.22, color="#0F172A", fill_color="#334155", fill_opacity=1
        ).shift(m.DOWN * 0.28 + m.LEFT * 0.48)
        wheel_front = m.Circle(
            radius=0.22, color="#0F172A", fill_color="#334155", fill_opacity=1
        ).shift(m.DOWN * 0.28 + m.RIGHT * 0.48)
        cap_b = m.Dot(wheel_back.get_center(), radius=0.08, color=COLOR_GOLD)
        cap_f = m.Dot(wheel_front.get_center(), radius=0.08, color=COLOR_GOLD)
        headlight = m.Dot(
            body.get_right() + m.UP * 0.05, radius=0.09, color="#FEF08A"
        )
        self.add(cabin, body, wheel_back, wheel_front, cap_b, cap_f, headlight)


class DialoguePanel(m.VGroup):
    """Dialogue panel at the bottom with gold border."""

    def __init__(self, text="...", **kwargs):
        super().__init__(**kwargs)
        self.box = m.RoundedRectangle(
            corner_radius=0.22,
            width=12.2,
            height=1.35,
            color=COLOR_GOLD,
            stroke_width=2.5,
            fill_color=COLOR_PANEL_BG,
            fill_opacity=0.95,
        )
        self.speaker_tag = m.Text(
            "PROFESSOR QUIRK",
            font_size=15,
            weight=m.BOLD,
            color=COLOR_GOLD,
        ).move_to(self.box.get_top() + m.DOWN * 0.25 + m.LEFT * 1.5)

        self.dialogue_text = m.Text(
            text,
            font_size=18,
            color=COLOR_TEXT_WHITE,
        ).next_to(self.speaker_tag, m.DOWN, buff=0.14, aligned_edge=m.LEFT)

        self.add(self.box, self.speaker_tag, self.dialogue_text)

    def set_line(self, scene, new_text):
        new_dialogue = m.Text(
            new_text,
            font_size=18,
            color=COLOR_TEXT_WHITE,
        ).next_to(self.speaker_tag, m.DOWN, buff=0.14, aligned_edge=m.LEFT)
        scene.play(
            m.Transform(self.dialogue_text, new_dialogue),
            run_time=0.6,
        )


# ==============================================================================
# SCENE 2: THE AVERAGE SPEED TRAP (Target: 55s)
# ==============================================================================
class Scene2TheAverageSpeedTrap(m.Scene):
    def setup(self):
        self.camera.pixel_width = PIXEL_WIDTH
        self.camera.pixel_height = PIXEL_HEIGHT
        self.camera.frame_rate = FRAME_RATE
        self.camera.frame_height = FRAME_HEIGHT

    def construct(self):
        # 1. Background
        bg = m.FullScreenRectangle(color=COLOR_BG, fill_color=COLOR_BG, fill_opacity=1)
        self.add(bg)

        # 2. Episode Title
        title = m.Text(
            "SCENE 2: THE AVERAGE SPEED TRAP",
            font_size=23,
            weight=m.BOLD,
            color=COLOR_GOLD,
        ).to_edge(m.UP, buff=0.45)
        title_line = m.Line(
            start=title.get_left() + m.DOWN * 0.16,
            end=title.get_right() + m.DOWN * 0.16,
            color=COLOR_GOLD,
            stroke_width=1.5,
        )

        # 3. Dialogue Panel & Professor Quirk
        dialogue = DialoguePanel(
            "To solve the mystery, we must dissect the trap of average speed!"
        ).to_edge(m.DOWN, buff=0.35)

        quirk = ProfessorQuirk().scale(0.85).move_to([-4.8, -1.4, 0])

        self.play(
            m.FadeIn(title),
            m.Create(title_line),
            m.FadeIn(dialogue),
            m.FadeIn(quirk, shift=m.UP * 0.3),
            run_time=1.5,
        )
        self.wait(1.5)

        # 4. Define Average Rate of Change Formulas
        dialogue.set_line(
            self,
            "By definition, any average rate of change compares change in output to input.",
        )

        general_formula = m.MathTex(
            r"\text{Average Rate of Change} = \frac{\Delta \text{Output}}{\Delta \text{Input}} = \frac{\Delta y}{\Delta x}",
            font_size=23,
            color=COLOR_GOLD,
        ).move_to([1.5, 2.5, 0])

        motion_formula = m.MathTex(
            r"\text{Average Speed} = \frac{\Delta s}{\Delta t} = \frac{100\text{ m}}{5\text{ s}} = 20\text{ m/s}",
            font_size=23,
            color=COLOR_CYAN,
        ).next_to(general_formula, m.DOWN, buff=0.25)

        self.play(m.Write(general_formula), run_time=1.8)
        self.wait(1.5)
        self.play(m.Write(motion_formula), run_time=1.8)
        self.wait(2.0)

        # 5. Visual Timeline showing the 5-second interval
        dialogue.set_line(
            self,
            "Notice: average speed is bound to a finite interval [0s, 5s]!",
        )

        timeline_axis = m.NumberLine(
            x_range=[0, 5, 1],
            length=6.5,
            color=COLOR_TEXT_MUTED,
            include_numbers=True,
            font_size=18,
        ).move_to([1.2, 0.1, 0])
        time_label = m.Text("Time t (seconds)", font_size=14, color=COLOR_TEXT_MUTED).next_to(
            timeline_axis, m.DOWN, buff=0.2
        )

        interval_bracket = m.Brace(timeline_axis, m.UP, buff=0.1)
        interval_text = interval_bracket.get_text(r"Entire Interval: $\Delta t = 5\text{ s}$").scale(0.65)
        interval_text.set_color(COLOR_GOLD)

        self.play(
            m.Create(timeline_axis),
            m.Write(time_label),
            m.Create(interval_bracket),
            m.Write(interval_text),
            run_time=2.0,
        )
        self.wait(2.5)

        # 6. Car demonstration with non-uniform motion
        dialogue.set_line(
            self,
            "Did the car travel at 20 m/s the whole time? Not necessarily!",
        )

        car = CartoonCar().scale(0.5).move_to(timeline_axis.n2p(0) + m.UP * 0.95)
        self.play(m.FadeIn(car), run_time=1.0)

        # Accelerating motion: starts slow, speeds up rapidly
        self.play(
            car.animate.move_to(timeline_axis.n2p(5) + m.UP * 0.95),
            run_time=4.5,
            rate_func=m.rush_into,
        )
        self.wait(1.5)

        # 7. Highlight the specific instant t = 2
        dialogue.set_line(
            self,
            "At t = 2 seconds, its speedometer might show 8 m/s, or 35 m/s!",
        )

        dot_instant = m.Dot(timeline_axis.n2p(2), radius=0.11, color=COLOR_RED)
        instant_arrow = m.Arrow(
            start=timeline_axis.n2p(2) + m.DOWN * 0.9,
            end=timeline_axis.n2p(2) + m.DOWN * 0.1,
            color=COLOR_RED,
            stroke_width=3.5,
            buff=0.05,
        )
        instant_label = m.Text(
            "Exact Instant t = 2s\n(Duration = 0s!)",
            font_size=13,
            color=COLOR_RED,
            line_spacing=0.8,
        ).next_to(instant_arrow, m.DOWN, buff=0.15)

        self.play(
            m.FadeIn(dot_instant),
            m.GrowArrow(instant_arrow),
            m.Write(instant_label),
            run_time=1.5,
        )
        self.wait(3.0)

        # 8. Contrast: Interval vs Single Point
        dialogue.set_line(
            self,
            "An interval requires two moments in time. An instant is just ONE point!",
        )

        comparison_box = m.VGroup(
            m.RoundedRectangle(
                corner_radius=0.15,
                width=7.2,
                height=1.2,
                color=COLOR_GOLD,
                fill_color=COLOR_SURFACE,
                fill_opacity=0.95,
                stroke_width=2,
            ),
            m.Text(
                "Average Speed  -->  Span of Time (Interval: Δt > 0)\n"
                "Instant Speed   -->  Single Moment (Point: Δt = 0)",
                font_size=15,
                line_spacing=0.9,
                color=COLOR_TEXT_WHITE,
            ),
        ).move_to([1.5, 0.4, 0])

        self.play(
            m.FadeOut(car),
            m.FadeOut(timeline_axis),
            m.FadeOut(time_label),
            m.FadeOut(interval_bracket),
            m.FadeOut(interval_text),
            m.FadeOut(dot_instant),
            m.FadeOut(instant_arrow),
            m.FadeOut(instant_label),
            m.FadeIn(comparison_box, shift=m.UP * 0.2),
            run_time=1.5,
        )
        self.wait(3.5)

        # 9. Transition to geometry and graphs
        dialogue.set_line(
            self,
            "To capture an instant, we must leave arithmetic and enter the world of graphs!",
        )

        preview_axes = m.Axes(
            x_range=[0, 4, 1],
            y_range=[0, 16, 4],
            x_length=4.2,
            y_length=2.8,
            axis_config={
                "color": COLOR_TEXT_MUTED,
                "stroke_width": 2,
                "include_numbers": False,
            },
        ).move_to([4.2, 0.8, 0])
        preview_curve = preview_axes.plot(lambda x: x**2, x_range=[0, 3.8], color=COLOR_CYAN)
        preview_secant = preview_axes.plot(lambda x: 4 * x - 4, x_range=[1.0, 3.8], color=COLOR_ORANGE)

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
        ).move_to([-0.8, 0.8, 0])

        self.play(
            m.FadeOut(general_formula),
            m.FadeOut(motion_formula),
            m.FadeOut(comparison_box),
            m.FadeIn(transition_card, shift=m.UP * 0.2),
            m.Create(preview_axes),
            m.Create(preview_curve),
            m.Create(preview_secant),
            run_time=2.5,
        )
        self.wait(4.0)