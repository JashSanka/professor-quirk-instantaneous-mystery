import manimx as m
import numpy as np

# ==============================================================================
# DESIGN & CONTENT TOKENS (Scene 3: Secants Become Tangents - 90s)
# ==============================================================================
COLOR_BG = "#13141C"
COLOR_SURFACE = "#1C2030"
COLOR_PANEL_BG = "#20263A"
COLOR_GOLD = "#E9C85B"
COLOR_CYAN = "#38BDF8"
COLOR_ORANGE = "#FB923C"
COLOR_GREEN = "#4ADE80"
COLOR_RED = "#F43F5E"
COLOR_BLUE = "#60A5FA"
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
# SCENE 3: SECANTS BECOME TANGENTS (Target: 90s)
# ==============================================================================
class Scene3SecantsBecomeTangents(m.Scene):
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
            "SCENE 3: SECANTS BECOME TANGENTS",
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
            "Welcome to the geometry laboratory! Let us investigate the parabola f(x) = x²."
        ).to_edge(m.DOWN, buff=0.35)

        quirk = ProfessorQuirk().scale(0.85).move_to([-4.8, -1.4, 0])

        self.play(
            m.FadeIn(title),
            m.Create(title_line),
            m.FadeIn(dialogue),
            m.FadeIn(quirk, shift=m.UP * 0.3),
            run_time=1.5,
        )
        self.wait(2.0)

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
        ).move_to([-0.2, 0.7, 0])

        curve = axes.plot(lambda x: x**2, x_range=[0, 3.8], color=COLOR_CYAN, stroke_width=3)
        func_label = m.MathTex(r"f(x) = x^2", font_size=24, color=COLOR_CYAN).next_to(
            axes.c2p(3.5, 12.25), m.UP + m.LEFT, buff=0.1
        )

        self.play(
            m.Create(axes),
            m.Create(curve),
            m.Write(func_label),
            run_time=2.5,
        )
        self.wait(2.0)

        # 5. Fixed Point P (2, 4)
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
        self.wait(2.5)

        # 6. Moving Point Q (2+h, (2+h)²) and Secant Line
        dialogue.set_line(
            self,
            "Now pick a second point Q at distance h. A line through two points is a SECANT line!",
        )

        # Side calculation card on the right
        calc_card = m.VGroup(
            m.RoundedRectangle(
                corner_radius=0.18,
                width=4.3,
                height=3.4,
                color=COLOR_GOLD,
                fill_color=COLOR_SURFACE,
                fill_opacity=0.95,
                stroke_width=2,
            ),
            m.Text("Secant Slope (Average Rate)", font_size=15, weight=m.BOLD, color=COLOR_GOLD).move_to([4.8, 2.0, 0]),
            m.MathTex(r"m_{\text{sec}} = \frac{f(2+h) - f(2)}{h}", font_size=20, color=COLOR_TEXT_WHITE).move_to([4.8, 1.45, 0]),
        )
        calc_card[0].move_to([4.8, 0.7, 0])

        self.play(m.FadeIn(calc_card), run_time=1.5)

        # State 1: h = 1.0 (Q at x=3, y=9)
        dot_q = m.Dot(axes.c2p(3, 9), radius=0.09, color=COLOR_ORANGE)
        label_q = m.MathTex(r"Q\,(3, 9)", font_size=18, color=COLOR_ORANGE).next_to(
            dot_q, m.RIGHT, buff=0.15
        )
        # secant through (2,4) and (3,9): slope = (9-4)/1 = 5
        secant_line = axes.plot(lambda x: 5 * (x - 2) + 4, x_range=[1.2, 3.4], color=COLOR_BLUE, stroke_width=2.5)

        step1_text = m.MathTex(
            r"h = 1.0 \implies m = \frac{9 - 4}{1} = 5.0",
            font_size=18,
            color=COLOR_ORANGE,
        ).move_to([4.8, 0.8, 0])

        self.play(
            m.FadeIn(dot_q),
            m.Write(label_q),
            m.Create(secant_line),
            m.Write(step1_text),
            run_time=2.0,
        )
        self.wait(3.5)

        # 7. Step 2: h = 0.5 (Q at x=2.5, y=6.25)
        dialogue.set_line(
            self,
            "Let's move Q closer to P! Reduce the interval h to 0.5.",
        )

        new_dot_q_05 = m.Dot(axes.c2p(2.5, 6.25), radius=0.09, color=COLOR_ORANGE)
        new_label_q_05 = m.MathTex(r"Q\,(2.5, 6.25)", font_size=17, color=COLOR_ORANGE).next_to(
            new_dot_q_05, m.RIGHT, buff=0.15
        )
        # slope = (6.25 - 4) / 0.5 = 4.5
        new_secant_05 = axes.plot(lambda x: 4.5 * (x - 2) + 4, x_range=[1.2, 3.4], color=COLOR_BLUE, stroke_width=2.5)

        step2_text = m.MathTex(
            r"h = 0.5 \implies m = \frac{6.25 - 4}{0.5} = 4.5",
            font_size=18,
            color=COLOR_CYAN,
        ).move_to([4.8, 0.2, 0])

        self.play(
            m.Transform(dot_q, new_dot_q_05),
            m.Transform(label_q, new_label_q_05),
            m.Transform(secant_line, new_secant_05),
            m.Write(step2_text),
            run_time=2.5,
        )
        self.wait(3.5)

        # 8. Step 3: h = 0.1 (Q at x=2.1, y=4.41)
        dialogue.set_line(
            self,
            "Even closer! When h = 0.1, Q almost touches P. What happens to the slope?",
        )

        new_dot_q_01 = m.Dot(axes.c2p(2.1, 4.41), radius=0.09, color=COLOR_ORANGE)
        new_label_q_01 = m.MathTex(r"Q\,(2.1, 4.41)", font_size=16, color=COLOR_ORANGE).next_to(
            new_dot_q_01, m.RIGHT, buff=0.15
        )
        # slope = (4.41 - 4) / 0.1 = 4.1
        new_secant_01 = axes.plot(lambda x: 4.1 * (x - 2) + 4, x_range=[1.2, 3.4], color=COLOR_BLUE, stroke_width=2.5)

        step3_text = m.MathTex(
            r"h = 0.1 \implies m = \frac{4.41 - 4}{0.1} = 4.1",
            font_size=18,
            color=COLOR_GREEN,
        ).move_to([4.8, -0.4, 0])

        self.play(
            m.Transform(dot_q, new_dot_q_01),
            m.Transform(label_q, new_label_q_01),
            m.Transform(secant_line, new_secant_01),
            m.Write(step3_text),
            run_time=2.5,
        )
        self.wait(4.0)

        # 9. Step 4: The Tangent Line (h -> 0, slope = 4)
        dialogue.set_line(
            self,
            "Incredible! As h approaches zero, the secant line BECOMES THE TANGENT LINE!",
        )

        # Tangent line: slope 4, y - 4 = 4(x - 2) => y = 4x - 4
        tangent_line = axes.plot(lambda x: 4 * (x - 2) + 4, x_range=[1.1, 3.4], color=COLOR_RED, stroke_width=3.5)
        tangent_label = m.Text("TANGENT (Slope = 4)", font_size=15, weight=m.BOLD, color=COLOR_RED).move_to(
            axes.c2p(1.2, 11)
        )

        self.play(
            m.FadeOut(dot_q),
            m.FadeOut(label_q),
            m.Transform(secant_line, tangent_line),
            m.Write(tangent_label),
            run_time=2.5,
        )
        self.wait(3.5)

        # 10. Key Insights Recap Panel
        dialogue.set_line(
            self,
            "The secant measures AVERAGE change. The tangent measures INSTANTANEOUS change!",
        )

        recap_card = m.VGroup(
            m.RoundedRectangle(
                corner_radius=0.18,
                width=4.3,
                height=3.4,
                color=COLOR_RED,
                fill_color=COLOR_PANEL_BG,
                fill_opacity=0.98,
                stroke_width=2.5,
            ),
            m.Text("The Grand Insight", font_size=18, weight=m.BOLD, color=COLOR_GOLD).move_to([4.8, 2.0, 0]),
            m.MathTex(r"\text{Secant Slope} \longrightarrow \text{Tangent Slope}", font_size=19, color=COLOR_CYAN).move_to([4.8, 1.45, 0]),
            m.MathTex(r"\text{Average Rate} \longrightarrow \text{Instantaneous Rate}", font_size=18, color=COLOR_GREEN).move_to([4.8, 0.9, 0]),
            m.MathTex(r"\text{Exact Slope at } x=2 \text{ is } 4!", font_size=20, color=COLOR_RED).move_to([4.8, 0.25, 0]),
            m.MathTex(r"h \to 0 \implies m \to 4", font_size=22, color=COLOR_GOLD).move_to([4.8, -0.4, 0]),
        )
        recap_card[0].move_to([4.8, 0.7, 0])

        self.play(
            m.FadeOut(calc_card),
            m.FadeOut(step1_text),
            m.FadeOut(step2_text),
            m.FadeOut(step3_text),
            m.FadeIn(recap_card, shift=m.UP * 0.2),
            run_time=2.0,
        )
        self.wait(4.0)

        # 11. Closing Transition Question
        dialogue.set_line(
            self,
            "A geometric miracle! But how do we calculate that exact slope 4 algebraically?",
        )
        self.wait(4.0)