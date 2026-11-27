import manim as m
from components import (
    COLOR_BG,
    COLOR_GOLD,
    COLOR_GREEN,
    COLOR_PANEL_BG,
    COLOR_RED,
    COLOR_TEXT_WHITE,
    CartoonCar,
    DialoguePanel,
    InstantOMeter,
    ProfessorQuirk,
    configure_camera,
    create_scene_header,
)


# ==============================================================================
# SCENE 1: THE MYSTERY BEGINS (Synced to VO 0.00s -> 38.95s; Target: 39.8s)
# ==============================================================================
class Scene1TheMysteryBegins(m.Scene):
    def setup(self):
        configure_camera(self)

    def construct(self):
        # 1. Background
        bg = m.FullScreenRectangle(color=COLOR_BG, fill_color=COLOR_BG, fill_opacity=1)
        self.add(bg)

        # 2. Episode Title
        title, title_line = create_scene_header("SCENE 1: THE MYSTERY BEGINS")

        # 3. Dialogue Panel & Professor Quirk (VO 0.00s -> 4.09s)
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

        # 4. Introduce Machine and Track in Presentation Canvas
        machine = InstantOMeter().move_to([4.4, 1.2, 0])
        track_line = m.Line([-2.2, -0.2, 0], [1.8, -0.2, 0], color="#64748B", stroke_width=4)
        start_flag = m.Line([-2.2, -0.2, 0], [-2.2, 0.4, 0], color=COLOR_GOLD, stroke_width=2.5)
        end_flag = m.Line([1.8, -0.2, 0], [1.8, 0.4, 0], color=COLOR_GOLD, stroke_width=2.5)
        dist_brace = m.Brace(track_line, m.DOWN, buff=0.1)
        dist_label = dist_brace.get_text("100 metres").scale(0.7)
        car = CartoonCar().scale(0.65).move_to([-1.9, 0.1, 0])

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
        self.wait(1.05)

        # 5. Dialogue: Testing average speed (VO 4.76s -> 8.82s)
        dialogue.set_line(
            self,
            "Watch closely! It computes average speed over an interval of 5 seconds...",
        )

        # 6. Car moves across track, machine calculates
        self.play(
            car.animate.move_to([1.5, 0.1, 0]),
            m.Rotate(machine.needle, angle=0.85, about_point=machine.needle.get_start()),
            run_time=4.0,
            rate_func=m.linear,
        )
        self.wait(0.15)

        avg_calc = m.MathTex(
            r"\text{Average Speed} = \frac{\Delta s}{\Delta t} = \frac{100\text{ m}}{5\text{ s}} = 20\text{ m/s}",
            font_size=26,
            color=COLOR_TEXT_WHITE,
        ).move_to([-0.3, 2.2, 0])

        new_screen_text = m.Text(
            "AVG: 20 m/s", font_size=15, color=COLOR_GREEN, weight=m.BOLD
        ).move_to(machine.screen_text.get_center())

        # 7. Quirk celebrates (VO 9.54s -> 13.12s)
        dialogue.set_line(
            self,
            "Flawless! Twenty metres per second over the entire run!",
        )
        self.play(
            m.Write(avg_calc),
            m.Transform(machine.screen_text, new_screen_text),
            run_time=1.5,
        )
        self.play(quirk.animate.shift(m.UP * 0.15), run_time=0.5)
        self.play(quirk.animate.shift(m.DOWN * 0.15), run_time=0.5)
        self.wait(1.25)

        # 8. The Mystery: Asking for speed at one exact instant (VO 13.88s -> 19.00s)
        dialogue.set_line(
            self,
            "Now for the real test: what is its speed at EXACTLY this single frozen instant?",
        )

        freeze_marker = m.Arrow(
            start=[-0.2, 1.1, 0],
            end=[-0.2, 0.35, 0],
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
        self.wait(4.30)

        # 9. Machine Malfunctions! (VO 19.99s -> 22.88s)
        dialogue.set_line(
            self,
            "Great heavens! The machine is shuddering violently!",
        )

        fail_screen_text = m.Text(
            "CANNOT DETERMINE!", font_size=12, color=COLOR_RED, weight=m.BOLD
        ).move_to(machine.screen_text.get_center())

        self.play(
            machine.light_l.animate.set_color(COLOR_RED),
            machine.light_r.animate.set_color(COLOR_RED),
            m.Transform(machine.screen_text, fail_screen_text),
            m.Rotate(machine.needle, angle=-1.0, about_point=machine.needle.get_start()),
            run_time=1.2,
        )
        self.play(machine.animate.shift(m.RIGHT * 0.08), run_time=0.1)
        self.play(machine.animate.shift(m.LEFT * 0.16), run_time=0.1)
        self.play(machine.animate.shift(m.RIGHT * 0.08), run_time=0.1)
        self.wait(1.85)

        # 10. Quirk's reaction (VO 23.91s -> 30.44s)
        dialogue.set_line(
            self,
            "The average speed tells me how fast it went over five seconds. But its speed at this exact instant? My machine cannot answer!",
        )

        zero_div = m.MathTex(
            r"\text{At one instant: } \Delta t = 0 \implies \text{No interval to measure!}",
            font_size=24,
            color=COLOR_RED,
        ).move_to([-0.3, 2.2, 0])

        self.play(
            m.Transform(avg_calc, zero_div),
            run_time=1.5,
        )
        self.wait(5.25)

        # 11. Closing Hook (VO 31.27s -> 38.95s)
        dialogue.set_line(
            self,
            "Can we determine exact velocity at a single frozen instant? That is our mystery!",
        )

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

        self.wait(2.0)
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
        self.wait(4.85)
