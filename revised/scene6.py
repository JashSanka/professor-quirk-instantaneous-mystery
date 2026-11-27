import manim as m
from components import (
    COLOR_BG,
    COLOR_CYAN,
    COLOR_GOLD,
    COLOR_GREEN,
    COLOR_ORANGE,
    COLOR_PANEL_BG,
    COLOR_TEXT_WHITE,
    DialoguePanel,
    InstantOMeter,
    ProfessorQuirk,
    clamp_to_screen,
    configure_camera,
    create_scene_header,
)


# ==============================================================================
# SCENE 6: THE FINAL REVELATION (Synced to Global 302.90s -> 331.50s; Target: 28.6s)
# ==============================================================================
class Scene6TheFinalRevelation(m.Scene):
    def setup(self):
        configure_camera(self)

    def construct(self):
        # 1. Background
        bg = m.FullScreenRectangle(color=COLOR_BG, fill_color=COLOR_BG, fill_opacity=1)
        self.add(bg)

        # 2. Episode Title
        title, title_line = create_scene_header("SCENE 6: THE FINAL REVELATION")

        # 3. Dialogue Panel & Professor Quirk (VO local 0.62s -> 4.67s)
        dialogue = DialoguePanel(
            "Behold! The INSTANT-O-METER, now powered by the derivative!"
        ).to_edge(m.DOWN, buff=0.35)

        quirk = ProfessorQuirk().scale(0.85).move_to([-4.8, -1.4, 0])

        self.play(
            m.FadeIn(title),
            m.Create(title_line),
            m.FadeIn(dialogue),
            m.FadeIn(quirk, shift=m.UP * 0.3),
            run_time=1.5,
        )

        # 4. Bring back the Instant-O-Meter calibrated with derivative
        machine = InstantOMeter(
            initial_readout="CALCULATING...", readout_color=COLOR_GOLD
        ).move_to([1.6, 0.9, 0])
        self.play(m.FadeIn(machine, shift=m.UP * 0.3), run_time=1.8)
        self.wait(1.95)

        # VO local 5.44s -> 10.29s
        dialogue.set_line(
            self,
            "Calibrating system... applying limit formula v(t) = ds/dt = 2t...",
        )

        self.play(
            m.Rotate(machine.needle, angle=0.9, about_point=machine.needle.get_start()),
            run_time=2.2,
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
        self.wait(1.35)

        # 5. Quirk celebrates triumphantly (VO local 11.09s -> 15.38s)
        dialogue.set_line(
            self,
            "IT WORKS! Exactly 4 metres per second at the frozen instant t = 2!",
        )
        self.play(quirk.animate.shift(m.UP * 0.25), run_time=0.4)
        self.play(quirk.animate.shift(m.DOWN * 0.25), run_time=0.4)
        self.wait(3.45)

        # 6. Final Synthesis & Summary Card (VO local 16.00s -> 27.06s)
        dialogue.set_line(
            self,
            "\u201cThe derivative tells us how fast a quantity changes at a particular instant. That is the power of calculus!\u201d",
        )

        card_cx = 1.65
        summary_box = m.RoundedRectangle(
            corner_radius=0.22,
            width=9.6,
            height=3.9,
            color=COLOR_GOLD,
            fill_color=COLOR_PANEL_BG,
            fill_opacity=0.98,
            stroke_width=2.5,
        ).move_to([card_cx, 0.85, 0])

        summary_header = m.Text(
            "EPISODE SUMMARY",
            font_size=17,
            weight=m.BOLD,
            color=COLOR_GOLD,
        ).move_to([card_cx, 2.42, 0])

        bullet_1 = m.Text(
            "1. Average rate of change \u2014 measures change over an interval.",
            font_size=13,
            color=COLOR_TEXT_WHITE,
        )
        bullet_2 = m.Text(
            "2. Secant line \u2014 represents average rate of change geometrically.",
            font_size=13,
            color=COLOR_CYAN,
        )
        bullet_3 = m.Text(
            "3. Tangent line \u2014 represents instantaneous rate of change.",
            font_size=13,
            color=COLOR_ORANGE,
        )
        bullet_4 = m.Text(
            "4. Limit \u2014 connects secant slope to tangent slope as h \u2192 0.",
            font_size=13,
            color=COLOR_GREEN,
        )
        bullet_5 = m.Text(
            "5. Derivative \u2014 measures instantaneous rate of change algebraically.",
            font_size=13,
            color=COLOR_CYAN,
        )
        bullet_6 = m.Text(
            "6. Application \u2014 derivative of position gives instantaneous velocity.",
            font_size=13,
            color=COLOR_GOLD,
        )
        bullets = (
            m.VGroup(bullet_1, bullet_2, bullet_3, bullet_4, bullet_5, bullet_6)
            .arrange(m.DOWN, aligned_edge=m.LEFT, buff=0.16)
            .move_to([card_cx, 0.75, 0])
        )

        closing_quote = m.Text(
            "\u201cThe derivative tells us how fast a quantity changes\nat a particular instant. That is the power of calculus!\u201d",
            font_size=14,
            weight=m.BOLD,
            color=COLOR_GOLD,
            line_spacing=0.85,
        ).move_to([card_cx, -0.65, 0])

        final_summary = m.VGroup(summary_box, summary_header, bullets, closing_quote)
        clamp_to_screen(final_summary)

        self.play(
            m.FadeOut(machine),
            m.FadeIn(final_summary, shift=m.UP * 0.3),
            run_time=2.2,
        )
        self.wait(10.05)
