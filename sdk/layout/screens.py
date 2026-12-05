from sdk.layout.elements import *
from sdk.layout.screen import current, screen

class title_screen(screen):
    anim_font_size = 30
    anim_time = 45

    @staticmethod
    def new_game():
        from sdk.game.game import game_screen
        g = game_screen()
        current.screens = [g]
        current.active_screen = g

    @staticmethod
    def exit_game():
        import commons
        commons.running = False

    def __init__(self, score = None):
        super().__init__("title_screen", None)

        self.add_element(
            label(
                "you lost! score: {} " if score else "t3tris",
                [lambda: score] if score else [],
                (30, 30),
                (255, 255, 255),
                50
            )
        )

        from commons import config
        self.add_element(
            label(
                " <tile/red.png>: highscore: {} ",
                [lambda: config.get("highscore")],
                (30, 80),
                (255, 255, 255),
                20
            )
        )

        self.start_button = button(
            self.new_game,
            "click or press enter to start",
            [],
            (30, 100),
            (255, 255, 255),
            int(self.anim_font_size)
        )

        self.exit_button = button(
            self.exit_game,
            "exit instead",
            [],
            (30, 100 + int(self.anim_font_size)),
            (255, 255, 255),
            20
        )

    def handle_event(self, event: pygame.event.Event):
        super().handle_event(event)
        self.start_button.handle_event(event)
        if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
            self.new_game()

    def draw(self):
        super().draw()

        self.start_button.draw()
        # does not exit?
        # self.exit_button.draw()

    def tick(self, delta_time):
        super().tick(delta_time)

        # lerp font size
        self.anim_font_size += (self.anim_time - self.anim_font_size) * (0.01 ** (delta_time * 60))
        if abs(self.anim_font_size - self.anim_time) < 0.01:
            self.anim_time = 35 if self.anim_time == 45 else 45

        self.start_button.font_size = int(self.anim_font_size)
        self.exit_button.pos.y = 100 + int(self.anim_font_size)
        self.start_button.tick(delta_time)
        self.exit_button.tick(delta_time)

class pause_screen(screen):
    def __init__(self, score = None):
        super().__init__("pause_screen", None)
        self.add_element(
            label(
                "paused",
                [],
                (30, 30),
                (255, 255, 255),
                50
            )
        )

        self.add_element(
            label(
                "current score: {}",
                [lambda: score],
                (30, 80),
                (255, 255, 255),
                30
            )
        )

        def back_to_game():
            current.screens.pop()
            current.active_screen = current.screens[0]

        self.add_element(
            button(
                back_to_game,
                "continue <tile/green.png>",
                [],
                (30, 110),
                (255, 255, 255),
                30
            )
        )


        def back_to_title():
            t = title_screen()
            current.screens = [t]
            current.active_screen = t

        self.add_element(
            button(
                back_to_title,
                "exit to title <tile/red.png>",
                [],
                (30, 140),
                (255, 255, 255),
                30
            )
        )
        self.add_background("black.png")

    def handle_event(self, event:pygame.event.Event):
        super().handle_event(event)
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            current.screens.pop()
            current.active_screen = current.screens[0]

class empty_screen(screen):
    def __init__(self):
        super().__init__("empty_screen", None)