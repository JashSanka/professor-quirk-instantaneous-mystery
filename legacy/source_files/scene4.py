import manimx as m
import numpy as np

# ==============================================================================
# DESIGN & CONTENT TOKENS (Scene 4: Understanding the Limit - 85s)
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
# SCENE 4: UNDERSTANDING THE LIMIT (Target: 85s)
# ==============================================================================
class Scene4UnderstandingTheLimit(m.Scene):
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
            "SCENE 4: UNDERSTANDING THE LIMIT",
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
            "Here lies the heart of calculus! The formal definition of the derivative."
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

        # 4. Derivative Definition Banner
        def_card = m.VGroup(
            m.RoundedRectangle(
                corner_radius=0.2,
                width=10.0,
                height=1.4,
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
        ).move_to([1.2, 2.1, 0])
        def_card[1].move_to(def_card[0].get_center())

        self.play(m.FadeIn(def_card, shift=m.DOWN * 0.2), run_time=1.5)
        self.wait(2.5)

        # 5. Why direct substitution fails: 0 / 0
        dialogue.set_line(
            self,
            "Why can't we simply plug in h = 0 directly? Let us see what happens!",
        )

        sub_fail = m.MathTex(
            r"\text{If } h = 0 \implies \frac{f(a+0) - f(a)}{0} = \frac{0}{0} \quad \text{(UNDEFINED!)}",
            font_size=23,
            color=COLOR_RED,
        ).move_to([1.2, 1.0, 0])

        fail_box = m.SurroundingRectangle(sub_fail, color=COLOR_RED, buff=0.15, stroke_width=2)

        self.play(
            m.Write(sub_fail),
            m.Create(fail_box),
            run_time=2.0,
        )
        self.wait(3.0)

        # 6. Explanation: Limit means approaching, not equaling zero
        dialogue.set_line(
            self,
            "Division by zero is forbidden! But a LIMIT means h approaches zero WITHOUT reaching it!",
        )
        self.wait(3.0)

        self.play(
            m.FadeOut(sub_fail),
            m.FadeOut(fail_box),
            run_time=1.0,
        )

        # 7. Step-by-Step Algebraic Derivation for f(x) = x^2 at a = 2
        dialogue.set_line(
            self,
            "Let's evaluate f'(2) for f(x) = x² step by step through rigorous algebra!",
        )

        # Step 1: Substitute
        step1 = m.MathTex(
            r"\mathbf{Step\ 1:\ Substitute} \quad f'(2) = \lim_{h \to 0} \frac{(2+h)^2 - (2)^2}{h}",
            font_size=23,
            color=COLOR_CYAN,
        ).move_to([1.2, 1.1, 0])

        self.play(m.Write(step1), run_time=2.0)
        self.wait(2.5)

        # Step 2: Expand binomial (2+h)^2 = 4 + 4h + h^2
        dialogue.set_line(
            self,
            "Step 2: Expand the binomial (2+h)² = 4 + 4h + h².",
        )

        step2 = m.MathTex(
            r"\mathbf{Step\ 2:\ Expand} \quad\quad = \lim_{h \to 0} \frac{4 + 4h + h^2 - 4}{h}",
            font_size=23,
            color=COLOR_TEXT_WHITE,
        ).next_to(step1, m.DOWN, buff=0.3, aligned_edge=m.LEFT)

        self.play(m.Write(step2), run_time=2.0)
        self.wait(2.5)

        # Step 3: Simplify - cancel 4 and factor out h
        dialogue.set_line(
            self,
            "Step 3: The constant 4 cancels! Then factor out h: (4h + h²)/h = 4 + h.",
        )

        step3a = m.MathTex(
            r"\mathbf{Step\ 3:\ Simplify} \quad\quad = \lim_{h \to 0} \frac{4h + h^2}{h} = \lim_{h \to 0} \frac{h(4+h)}{h}",
            font_size=23,
            color=COLOR_ORANGE,
        ).next_to(step2, m.DOWN, buff=0.3, aligned_edge=m.LEFT)

        step3b = m.MathTex(
            r"= \lim_{h \to 0} (4 + h)",
            font_size=24,
            color=COLOR_GOLD,
        ).next_to(step3a, m.DOWN, buff=0.25, aligned_edge=m.LEFT).shift(m.RIGHT * 2.3)

        self.play(m.Write(step3a), run_time=2.2)
        self.wait(1.5)
        self.play(m.Write(step3b), run_time=1.5)
        self.wait(2.5)

        # Step 4: Evaluate the limit as h -> 0
        dialogue.set_line(
            self,
            "Step 4: Now that the denominator is cleared, let h approach 0: 4 + 0 = 4!",
        )

        step4 = m.MathTex(
            r"\mathbf{Step\ 4:\ Evaluate} \quad\quad f'(2) = 4 + 0 = \mathbf{4}",
            font_size=26,
            color=COLOR_GREEN,
        ).next_to(step3b, m.DOWN, buff=0.3, aligned_edge=m.LEFT).shift(m.LEFT * 2.3)

        result_box = m.SurroundingRectangle(step4, color=COLOR_GREEN, buff=0.15, stroke_width=2.5)

        self.play(
            m.Write(step4),
            m.Create(result_box),
            run_time=2.0,
        )
        self.wait(3.0)

        # 8. Quirk's grand triumph
        dialogue.set_line(
            self,
            "Astounding! The algebraic limit yields EXACTLY the tangent slope 4 we saw on the graph!",
        )
        self.play(
            quirk.animate.shift(m.UP * 0.18),
            run_time=0.4,
        )
        self.play(
            quirk.animate.shift(m.DOWN * 0.18),
            run_time=0.4,
        )
        self.wait(3.0)

        # 9. Transition to Real-World Application
        dialogue.set_line(
            self,
            "Now let us harness this mathematical power to conquer real-world speed and motion!",
        )

        summary_card = m.VGroup(
            m.RoundedRectangle(
                corner_radius=0.18,
                width=8.0,
                height=1.5,
                color=COLOR_GOLD,
                fill_color=COLOR_PANEL_BG,
                fill_opacity=0.98,
                stroke_width=2,
            ),
            m.Text(
                "Limit Solves the Mystery:\n"
                "Algebraically resolves 0/0 to reveal exact instantaneous rate!",
                font_size=18,
                weight=m.BOLD,
                color=COLOR_GOLD,
                line_spacing=0.9,
            ),
        ).move_to([1.2, 0.2, 0])

        self.play(
            m.FadeOut(def_card),
            m.FadeOut(step1),
            m.FadeOut(step2),
            m.FadeOut(step3a),
            m.FadeOut(step3b),
            m.FadeOut(step4),
            m.FadeOut(result_box),
            m.FadeIn(summary_card, shift=m.UP * 0.2),
            run_time=2.0,
        )
        self.wait(4.0)