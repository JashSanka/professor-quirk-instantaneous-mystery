import manimx as m
import numpy as np

# ==============================================================================
# DESIGN & CONTENT TOKENS (Scene 1: The Mystery Begins - 45s)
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


class InstantOMeter(m.VGroup):
    """The eccentric Instant-O-Meter machine with dial, lights, and readout."""

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        # Chassis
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

        # Dial display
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

        # Warning lights - placed cleanly within top corners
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

        # Digital display screen
        screen = m.RoundedRectangle(
            corner_radius=0.1,
            width=2.8,
            height=0.68,
            color="#334155",
            fill_color="#0F172A",
            fill_opacity=1,
        ).next_to(housing.get_bottom(), m.UP, buff=0.22)

        self.screen_text = m.Text(
            "READY: 0.0 m/s", font_size=15, color=COLOR_GREEN, weight=m.BOLD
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
# SCENE 1: THE MYSTERY BEGINS (Target: 45s)
# ==============================================================================
class Scene1TheMysteryBegins(m.Scene):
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
            "SCENE 1: THE MYSTERY BEGINS",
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
            "Eureka! Behold my proudest creation: the INSTANT-O-METER!"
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

        # 4. Introduce Machine and Track in Presentation Canvas
        machine = InstantOMeter().move_to([4.2, 1.2, 0])

        # Track and miniature car
        track_line = m.Line([-1.8, -0.2, 0], [2.2, -0.2, 0], color="#64748B", stroke_width=4)
        start_flag = m.Line([-1.8, -0.2, 0], [-1.8, 0.4, 0], color=COLOR_GOLD, stroke_width=2.5)
        end_flag = m.Line([2.2, -0.2, 0], [2.2, 0.4, 0], color=COLOR_GOLD, stroke_width=2.5)
        dist_brace = m.Brace(track_line, m.DOWN, buff=0.1)
        dist_label = dist_brace.get_text("100 metres").scale(0.7)

        car = CartoonCar().scale(0.65).move_to([-1.5, 0.1, 0])

        self.play(
            m.Create(machine),
            m.Create(track_line),
            m.Create(start_flag),
            m.Create(end_flag),
            m.Create(dist_brace),
            m.Write(dist_label),
            m.FadeIn(car),
            run_time=2.0,
        )
        self.wait(1.5)

        # 5. Dialogue: Testing average speed
        dialogue.set_line(
            self,
            "Watch closely! It computes average speed over an interval of 5 seconds...",
        )
        self.wait(1.5)

        # 6. Car moves across track, machine calculates
        self.play(
            car.animate.move_to([1.9, 0.1, 0]),
            m.Rotate(machine.needle, angle=0.85, about_point=machine.needle.get_start()),
            run_time=4.0,
            rate_func=m.linear,
        )

        # Show Average Speed Calculation
        avg_calc = m.MathTex(
            r"\text{Average Speed} = \frac{\Delta s}{\Delta t} = \frac{100\text{ m}}{5\text{ s}} = 20\text{ m/s}",
            font_size=26,
            color=COLOR_TEXT_WHITE,
        ).move_to([0.2, 2.2, 0])

        # Machine readout updates
        new_screen_text = m.Text(
            "AVG: 20 m/s", font_size=15, color=COLOR_GREEN, weight=m.BOLD
        ).move_to(machine.screen_text.get_center())

        self.play(
            m.Write(avg_calc),
            m.Transform(machine.screen_text, new_screen_text),
            run_time=1.5,
        )
        self.wait(2.5)

        # 7. Quirk celebrates
        dialogue.set_line(
            self,
            "Flawless! Twenty metres per second over the entire run!",
        )
        self.play(
            quirk.animate.shift(m.UP * 0.15),
            run_time=0.5,
        )
        self.play(
            quirk.animate.shift(m.DOWN * 0.15),
            run_time=0.5,
        )
        self.wait(2.0)

        # 8. The Mystery: Asking for speed at one exact instant
        dialogue.set_line(
            self,
            "Now for the real test: what is its speed at EXACTLY this single frozen instant?",
        )
        self.wait(2.0)

        freeze_marker = m.Arrow(
            start=[0.2, 1.1, 0],
            end=[0.2, 0.35, 0],
            color=COLOR_GOLD,
            buff=0.05,
            stroke_width=4,
        )
        freeze_text = m.Text("t = 2.0 s ?", font_size=16, color=COLOR_GOLD).next_to(
            freeze_marker, m.UP, buff=0.1
        )

        self.play(
            m.GrowArrow(freeze_marker),
            m.Write(freeze_text),
            run_time=1.2,
        )
        self.wait(1.5)

        # 9. Machine Malfunctions!
        dialogue.set_line(
            self,
            "Great heavens! The machine is shuddering violently!",
        )

        fail_screen_text = m.Text(
            "CANNOT DETERMINE!", font_size=12, color=COLOR_RED, weight=m.BOLD
        ).move_to(machine.screen_text.get_center())

        # Animate warning lights flashing and needle shaking without distorting machine strokes
        self.play(
            machine.light_l.animate.set_color(COLOR_RED),
            machine.light_r.animate.set_color(COLOR_RED),
            m.Transform(machine.screen_text, fail_screen_text),
            m.Rotate(machine.needle, angle=-1.0, about_point=machine.needle.get_start()),
            run_time=1.5,
        )
        self.play(
            machine.animate.shift(m.RIGHT * 0.08),
            run_time=0.1,
        )
        self.play(
            machine.animate.shift(m.LEFT * 0.16),
            run_time=0.1,
        )
        self.play(
            machine.animate.shift(m.RIGHT * 0.08),
            run_time=0.1,
        )
        self.wait(1.5)

        # 10. Quirk's dramatic reaction
        dialogue.set_line(
            self,
            "At a single instant, elapsed time is zero! Distance over zero? Undefined?!",
        )

        # Show the 0/0 breakdown visually
        zero_div = m.MathTex(
            r"\text{Speed} = \frac{0\text{ m}}{0\text{ s}} = \text{???}",
            font_size=32,
            color=COLOR_RED,
        ).move_to([0.2, 2.2, 0])

        self.play(
            m.Transform(avg_calc, zero_div),
            run_time=1.5,
        )
        self.wait(2.5)

        # 11. Closing Hook
        dialogue.set_line(
            self,
            "Can we know speed at one exact moment without waiting for time to pass?",
        )
        self.wait(3.0)

        # Final dramatic question card on screen
        hook_banner = m.VGroup(
            m.RoundedRectangle(
                corner_radius=0.2,
                width=8.2,
                height=1.2,
                color=COLOR_GOLD,
                fill_color=COLOR_PANEL_BG,
                fill_opacity=0.95,
                stroke_width=2,
            ),
            m.Text(
                "THE MYSTERY OF INSTANTANEOUS SPEED",
                font_size=20,
                weight=m.BOLD,
                color=COLOR_GOLD,
            ),
        ).move_to([1.0, 0.9, 0])

        self.play(
            m.FadeOut(freeze_marker),
            m.FadeOut(freeze_text),
            m.FadeOut(avg_calc),
            m.FadeOut(track_line),
            m.FadeOut(start_flag),
            m.FadeOut(end_flag),
            m.FadeOut(dist_brace),
            m.FadeOut(dist_label),
            m.FadeOut(car),
            m.FadeOut(machine),
            m.FadeIn(hook_banner, shift=m.UP * 0.3),
            run_time=1.5,
        )
        self.wait(4.0)