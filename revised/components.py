import manim as m
import numpy as np

# ==============================================================================
# DESIGN & CONTENT TOKENS (Preserved across all scenes)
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
FRAME_WIDTH = FRAME_HEIGHT * (PIXEL_WIDTH / PIXEL_HEIGHT)


def configure_camera(scene: m.Scene) -> None:
    """Apply consistent 1280x720 30fps 16:9 camera configuration."""
    scene.camera.pixel_width = PIXEL_WIDTH
    scene.camera.pixel_height = PIXEL_HEIGHT
    scene.camera.frame_rate = FRAME_RATE
    scene.camera.frame_height = FRAME_HEIGHT


def create_scene_header(title_text: str) -> tuple[m.Text, m.Line]:
    """Create the standard gold scene title and underline."""
    title = m.Text(
        title_text,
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
    return title, title_line


def fit_mobject_in_width(mob: m.Mobject, max_width: float) -> m.Mobject:
    """Scale down a mobject only if it exceeds max_width."""
    if mob.width > max_width and max_width > 0:
        mob.scale_to_fit_width(max_width)
    return mob


def clamp_to_screen(mob: m.Mobject, margin_x: float = 0.35, margin_y: float = 0.3) -> m.Mobject:
    """Shift a mobject if it extends beyond safe screen margins."""
    half_w = FRAME_WIDTH / 2.0 - margin_x
    half_h = FRAME_HEIGHT / 2.0 - margin_y
    dx = 0.0
    dy = 0.0
    if mob.get_right()[0] > half_w:
        dx = half_w - mob.get_right()[0]
    elif mob.get_left()[0] < -half_w:
        dx = -half_w - mob.get_left()[0]
    if mob.get_top()[1] > half_h:
        dy = half_h - mob.get_top()[1]
    elif mob.get_bottom()[1] < -half_h:
        dy = -half_h - mob.get_bottom()[1]
    if dx != 0.0 or dy != 0.0:
        mob.shift(np.array([dx, dy, 0.0]))
    return mob


# ==============================================================================
# REUSABLE CHARACTER & PROP COMPONENTS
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

        self.eyebrow_l = m.Line(
            [-0.38, 0.82, 0], [-0.08, 0.85, 0], color="#94A3B8", stroke_width=3
        )
        self.eyebrow_r = m.Line(
            [0.08, 0.85, 0], [0.38, 0.82, 0], color="#94A3B8", stroke_width=3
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

    def __init__(self, initial_readout: str = "READY: 0.0 m/s", readout_color=COLOR_GREEN, **kwargs):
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

        self.screen = m.RoundedRectangle(
            corner_radius=0.1,
            width=2.8,
            height=0.68,
            color="#334155",
            fill_color="#0F172A",
            fill_opacity=1,
        ).next_to(housing.get_bottom(), m.UP, buff=0.22)

        self.screen_text = m.Text(
            initial_readout, font_size=15, color=readout_color, weight=m.BOLD
        ).move_to(self.screen.get_center())

        self.add(
            housing,
            nameplate,
            dial_arc,
            self.needle,
            dial_center,
            self.light_l,
            self.light_r,
            self.screen,
            self.screen_text,
        )


class DialoguePanel(m.VGroup):
    """
    Gold-bordered dialogue panel along the bottom.
    Measures actual rendered Manim text width and height to wrap and fit
    every line inside the panel's safe inner bounds without clipping or
    overlapping the speaker label.
    """

    BASE_FONT_SIZE = 18
    MIN_FONT_SIZE = 14
    RIGHT_PADDING = 0.35
    BOTTOM_PADDING = 0.12
    SPEAKER_BUFF = 0.10

    def __init__(self, text: str = "...", **kwargs):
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

        self.dialogue_text = self._build_fitted_text(text)
        self.add(self.box, self.speaker_tag, self.dialogue_text)

    def _safe_inner_bounds(self) -> tuple[float, float]:
        """Return (max_width, max_height) inside the panel for dialogue text."""
        left_x = self.speaker_tag.get_left()[0]
        right_x = self.box.get_right()[0] - self.RIGHT_PADDING
        max_width = max(1.0, right_x - left_x)

        top_y = self.speaker_tag.get_bottom()[1] - self.SPEAKER_BUFF
        bottom_y = self.box.get_bottom()[1] + self.BOTTOM_PADDING
        max_height = max(0.35, top_y - bottom_y)
        return max_width, max_height

    def _wrap_for_font_size(self, text: str, font_size: int, max_width: float) -> str:
        """Wrap text by measuring actual rendered Manim Text width per line."""
        paragraphs = text.split("\n")
        wrapped_lines: list[str] = []

        for para in paragraphs:
            words = para.split()
            if not words:
                wrapped_lines.append("")
                continue

            current_line = words[0]
            for word in words[1:]:
                candidate = f"{current_line} {word}"
                probe = m.Text(candidate, font_size=font_size)
                if probe.width <= max_width:
                    current_line = candidate
                else:
                    wrapped_lines.append(current_line)
                    current_line = word
            wrapped_lines.append(current_line)

        return "\n".join(wrapped_lines)

    def _build_fitted_text(self, text: str) -> m.Text:
        """Build a Manim Text mobject wrapped and fitted within panel bounds."""
        max_width, max_height = self._safe_inner_bounds()

        # First try single-line at base font size if no explicit newlines
        if "\n" not in text:
            single = m.Text(
                text,
                font_size=self.BASE_FONT_SIZE,
                color=COLOR_TEXT_WHITE,
                line_spacing=0.82,
            )
            if single.width <= max_width and single.height <= max_height:
                single.next_to(
                    self.speaker_tag, m.DOWN, buff=self.SPEAKER_BUFF, aligned_edge=m.LEFT
                )
                return single

        # Try wrapping at BASE_FONT_SIZE down to MIN_FONT_SIZE
        chosen: m.Text | None = None
        for fs in range(self.BASE_FONT_SIZE, self.MIN_FONT_SIZE - 1, -1):
            wrapped = self._wrap_for_font_size(text, fs, max_width)
            candidate = m.Text(
                wrapped,
                font_size=fs,
                color=COLOR_TEXT_WHITE,
                line_spacing=0.82,
            )
            chosen = candidate
            if candidate.width <= max_width and candidate.height <= max_height:
                break

        assert chosen is not None
        # Safety scale only if even MIN_FONT_SIZE exceeds bounds
        if chosen.width > max_width:
            chosen.scale_to_fit_width(max_width)
        if chosen.height > max_height:
            chosen.scale_to_fit_height(max_height)

        chosen.next_to(
            self.speaker_tag, m.DOWN, buff=self.SPEAKER_BUFF, aligned_edge=m.LEFT
        )
        return chosen

    def set_line(self, scene: m.Scene, new_text: str, run_time: float = 0.6) -> None:
        """Animate updating the dialogue text while respecting panel bounds."""
        new_dialogue = self._build_fitted_text(new_text)
        scene.play(
            m.Transform(self.dialogue_text, new_dialogue),
            run_time=run_time,
        )
