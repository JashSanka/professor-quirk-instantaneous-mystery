import manim as m
from components import (
    COLOR_BG,
    COLOR_CYAN,
    COLOR_GOLD,
    COLOR_GREEN,
    COLOR_PANEL_BG,
    COLOR_SURFACE,
    COLOR_TEXT_WHITE,
    DialoguePanel,
    ProfessorQuirk,
    clamp_to_screen,
    configure_camera,
    create_scene_header,
    fit_mobject_in_width,
)


class TestUIFit(m.Scene):
    """Short verification scene testing DialoguePanel, math equations, and screen margins."""

    def setup(self):
        configure_camera(self)

    def construct(self):
        bg = m.FullScreenRectangle(color=COLOR_BG, fill_color=COLOR_BG, fill_opacity=1)
        self.add(bg)

        title, title_line = create_scene_header("UI FIT & OVERFLOW VERIFICATION")
        dialogue = DialoguePanel(
            "Astounding! The algebraic limit yields EXACTLY the tangent slope 4 we saw on the graph!"
        ).to_edge(m.DOWN, buff=0.35)
        quirk = ProfessorQuirk().scale(0.85).move_to([-4.8, -1.4, 0])

        self.add(title, title_line, dialogue, quirk)

        # Longest mathematical expression test
        long_eq = m.MathTex(
            r"f'(2) = \lim_{h \to 0} \frac{(2+h)^2 - 4}{h} = \lim_{h \to 0} \frac{4 + 4h + h^2 - 4}{h} = \lim_{h \to 0}(4+h) = 4",
            font_size=24,
            color=COLOR_CYAN,
        ).move_to([1.1, 2.0, 0])
        fit_mobject_in_width(long_eq, max_width=10.5)

        # Text positioned close to the right screen boundary
        right_card = m.VGroup(
            m.RoundedRectangle(
                corner_radius=0.16,
                width=4.0,
                height=1.2,
                color=COLOR_GOLD,
                fill_color=COLOR_SURFACE,
                fill_opacity=0.95,
                stroke_width=2,
            ),
            m.Text(
                "Right-edge margin check",
                font_size=16,
                color=COLOR_GREEN,
                weight=m.BOLD,
            ),
        ).move_to([5.6, 0.4, 0])
        right_card[1].move_to(right_card[0].get_center())
        clamp_to_screen(right_card)

        self.add(long_eq, right_card)
        self.wait(1.5)

        # Two-line dialogue test
        dialogue.set_line(
            self,
            "Division by zero is forbidden! But a LIMIT means h approaches zero WITHOUT reaching it!",
        )
        self.wait(1.5)

        # Three-line / extra-long dialogue test
        dialogue.set_line(
            self,
            "Now let us harness this mathematical power to conquer real-world speed, instantaneous velocity, and every changing rate in the universe!",
        )
        self.wait(1.5)
