import manimx as m
import numpy as np

# ==============================================================================
# DESIGN & CONTENT TOKENS (Scenes 5 & 6 Climax: Application & Final Revelation)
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
    """Waist-up cartoon scientist Professor Quirk."""

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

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

        head = m.RoundedRectangle(
            corner_radius=0.45,
            height=1.0,
            width=0.9,
            color="#FED7AA",
            fill_color="#FFEDD5",
            fill_opacity=1.0,
            stroke_width=2,
        ).shift(m.UP * 0.45)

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

        self.mouth = m.Arc(
            radius=0.12,
            start_angle=-0.2 * np.pi,
            angle=-0.6 * np.pi,
            color="#7F1D1D",
            stroke_width=2.5,
        ).shift(m.UP * 0.22)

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


class InstantOMeter(m.VGroup):
    """The eccentric Instant-O-Meter machine."""

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        housing = m.RoundedRectangle(
            corner_radius=0.25,
            width=3.4,
            height=3.1,
            color=COLOR_GOLD,
            stroke_width=2.5,
            fill_color=COLOR_SURFACE,
            fill_opacity=0.95,
        )
        nameplate = m.Text(
            "INSTANT-O-METER Mk.I",
            font_size=11,
            weight=m.BOLD,
            color=COLOR_GOLD,
        ).next_to(housing.get_top(), m.DOWN, buff=0.28)

        dial_arc = m.Arc(
            radius=0.85,
            start_angle=0.15 * np.pi,
            angle=0.7 * np.pi,
            color="#475569",
            stroke_width=4,
        ).shift(housing.get_center() + m.UP * 0.1)
        self.needle = m.Line(
            dial_arc.get_arc_center(),
            dial_arc.get_arc_center() + m.rotate_vector([0, 0.72, 0], -0.6),
            color=COLOR_RED,
            stroke_width=3,
        )
        dial_center = m.Dot(
            dial_arc.get_arc_center(), radius=0.09, color=COLOR_GOLD
        )

        self.light_l = m.Dot(
            housing.get_top() + m.LEFT * 1.35 + m.DOWN * 0.3,
            radius=0.09,
            color=COLOR_GREEN,
        )
        self.light_r = m.Dot(
            housing.get_top() + m.RIGHT * 1.35 + m.DOWN * 0.3,
            radius=0.09,
            color=COLOR_GREEN,
        )

        screen = m.RoundedRectangle(
            corner_radius=0.1,
            width=2.8,
            height=0.68,
            color="#334155",
            fill_color="#0F172A",
            fill_opacity=1,
        ).next_to(housing.get_bottom(), m.UP, buff=0.22)

        self.screen_text = m.Text(
            "CALCULATING...", font_size=14, color=COLOR_GOLD, weight=m.BOLD
        ).move_to(screen.get_center())

        self.add(
            housing,
            nameplate,
            dial_arc,
            self.needle,
            dial_center,
            self.light_l,
            self.light_r,
            screen,
            self.screen_text,
        )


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
# SCENE 5 & 6: REAL APPLICATION & THE FINAL REVELATION
# ==============================================================================
class Scene5And6GrandFinale(m.Scene):
    def setup(self):
        self.camera.pixel_width = PIXEL_WIDTH
        self.camera.pixel_height = PIXEL_HEIGHT
        self.camera.frame_rate = FRAME_RATE
        self.camera.frame_height = FRAME_HEIGHT

    def construct(self):
        # 1. Background
        bg = m.FullScreenRectangle(color=COLOR_BG, fill_color=COLOR_BG, fill_opacity=1)
        self.add(bg)

        # 2. Episode Title: Scene 5 Application
        title = m.Text(
            "SCENE 5: REAL-LIFE APPLICATION — VELOCITY",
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
            "Back to our miniature car! Position changes according to s(t) = t²."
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

        # 4. Position-Time Graph and Physics Formulation
        axes = m.Axes(
            x_range=[0, 4, 1],
            y_range=[0, 16, 4],
            x_length=4.4,
            y_length=3.4,
            axis_config={
                "color": COLOR_TEXT_MUTED,
                "stroke_width": 2,
                "include_numbers": True,
                "font_size": 15,
            },
        ).move_to([-0.2, 0.7, 0])

        pos_curve = axes.plot(lambda t: t**2, x_range=[0, 3.8], color=COLOR_CYAN, stroke_width=3)
        graph_label = m.MathTex(r"s(t) = t^2", font_size=22, color=COLOR_CYAN).next_to(
            axes.c2p(3.2, 10.24), m.UP + m.LEFT, buff=0.1
        )

        # Physics Formula Panel
        physics_panel = m.VGroup(
            m.RoundedRectangle(
                corner_radius=0.18,
                width=4.5,
                height=3.4,
                color=COLOR_GOLD,
                fill_color=COLOR_SURFACE,
                fill_opacity=0.95,
                stroke_width=2,
            ),
            m.Text("Position to Velocity", font_size=16, weight=m.BOLD, color=COLOR_GOLD).move_to([4.8, 2.0, 0]),
            m.MathTex(r"v(t) = \frac{ds}{dt} = s'(t)", font_size=22, color=COLOR_TEXT_WHITE).move_to([4.8, 1.45, 0]),
            m.MathTex(r"\frac{d}{dt}[t^2] = 2t", font_size=24, color=COLOR_CYAN).move_to([4.8, 0.85, 0]),
            m.MathTex(r"\text{At } t = 2\text{ s}:", font_size=20, color=COLOR_GOLD).move_to([4.8, 0.25, 0]),
            m.MathTex(r"v(2) = 2(2) = \mathbf{4\text{ m/s}}", font_size=24, color=COLOR_GREEN).move_to([4.8, -0.35, 0]),
        )
        physics_panel[0].move_to([4.8, 0.7, 0])

        self.play(
            m.Create(axes),
            m.Create(pos_curve),
            m.Write(graph_label),
            m.FadeIn(physics_panel, shift=m.LEFT * 0.2),
            run_time=2.5,
        )
        self.wait(2.5)

        # 5. Tangent Line to Position Curve at t=2
        dialogue.set_line(
            self,
            "The tangent slope to the position curve IS the exact instantaneous velocity!",
        )

        dot_p = m.Dot(axes.c2p(2, 4), radius=0.09, color=COLOR_GOLD)
        tangent = axes.plot(lambda t: 4 * (t - 2) + 4, x_range=[1.1, 3.4], color=COLOR_RED, stroke_width=3.5)
        tan_label = m.Text("Slope = 4 m/s", font_size=15, weight=m.BOLD, color=COLOR_RED).move_to(
            axes.c2p(1.3, 11)
        )

        self.play(
            m.FadeIn(dot_p),
            m.Create(tangent),
            m.Write(tan_label),
            run_time=2.0,
        )
        self.wait(3.0)

        # ==============================================================================
        # TRANSITION TO SCENE 6: THE FINAL REVELATION
        # ==============================================================================
        dialogue.set_line(
            self,
            "Now let us inject this mathematical algorithm into the INSTANT-O-METER!",
        )

        new_title = m.Text(
            "SCENE 6: THE FINAL REVELATION",
            font_size=23,
            weight=m.BOLD,
            color=COLOR_GOLD,
        ).to_edge(m.UP, buff=0.45)

        self.play(
            m.Transform(title, new_title),
            m.FadeOut(axes),
            m.FadeOut(pos_curve),
            m.FadeOut(graph_label),
            m.FadeOut(dot_p),
            m.FadeOut(tangent),
            m.FadeOut(tan_label),
            m.FadeOut(physics_panel),
            run_time=2.0,
        )

        # 6. Bring back the Instant-O-Meter calibrated with derivative!
        machine = InstantOMeter().move_to([1.8, 0.8, 0])
        self.play(m.FadeIn(machine, shift=m.UP * 0.3), run_time=1.5)
        self.wait(1.5)

        dialogue.set_line(
            self,
            "Calibrating system... applying limit formula f'(t) = ds/dt...",
        )

        # Machine calibrates: needle settles perfectly on 4 m/s
        self.play(
            m.Rotate(machine.needle, angle=0.9, about_point=machine.needle.get_start()),
            run_time=2.0,
        )

        success_screen_text = m.Text(
            "INSTANT SPEED: 4 m/s", font_size=13, color=COLOR_GREEN, weight=m.BOLD
        ).move_to(machine.screen_text.get_center())

        self.play(
            m.Transform(machine.screen_text, success_screen_text),
            machine.light_l.animate.set_color(COLOR_GREEN),
            machine.light_r.animate.set_color(COLOR_GREEN),
            run_time=1.5,
        )
        self.wait(2.0)

        # 7. Quirk celebrates triumphantly!
        dialogue.set_line(
            self,
            "IT WORKS! Exactly 4 metres per second at the frozen instant t = 2!",
        )
        self.play(
            quirk.animate.shift(m.UP * 0.25),
            run_time=0.4,
        )
        self.play(
            quirk.animate.shift(m.DOWN * 0.25),
            run_time=0.4,
        )
        self.wait(2.5)

        # 8. Final Synthesis & Summary Card
        dialogue.set_line(
            self,
            "The mystery is solved! The derivative reveals the hidden rates of our universe!",
        )

        final_summary = m.VGroup(
            m.RoundedRectangle(
                corner_radius=0.22,
                width=10.5,
                height=3.4,
                color=COLOR_GOLD,
                fill_color=COLOR_PANEL_BG,
                fill_opacity=0.98,
                stroke_width=2.5,
            ),
            m.Text("EPISODE SUMMARY: THE MYSTERY OF INSTANTANEOUS SPEED", font_size=18, weight=m.BOLD, color=COLOR_GOLD).move_to([1.2, 2.0, 0]),
            m.Text("1. Average Rate: Measures change over a finite span of time (Δt > 0).", font_size=15, color=COLOR_TEXT_WHITE).move_to([1.2, 1.4, 0]),
            m.Text("2. Secant to Tangent: As interval h -> 0, the secant line approaches the tangent.", font_size=15, color=COLOR_CYAN).move_to([1.2, 0.9, 0]),
            m.Text("3. The Limit: Algebraically resolves undefined 0/0 to find exact slope.", font_size=15, color=COLOR_ORANGE).move_to([1.2, 0.4, 0]),
            m.Text("4. Physical Meaning: Derivative of position ds/dt is instantaneous velocity!", font_size=15, color=COLOR_GREEN).move_to([1.2, -0.1, 0]),
            m.Text("“Speed at a single instant is no longer a mystery — it is calculus!”", font_size=16, weight=m.BOLD, color=COLOR_GOLD).move_to([1.2, -0.6, 0]),
        )
        final_summary[0].move_to([1.2, 0.7, 0])

        self.play(
            m.FadeOut(machine),
            m.FadeIn(final_summary, shift=m.UP * 0.3),
            run_time=2.0,
        )
        self.wait(5.0)