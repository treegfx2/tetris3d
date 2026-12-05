import copy
from commons import config
from sdk.util import v
import pygame.event

import sdk.render.renderer as renderer
from sdk.game.field import field
from sdk.game.tile import random_tile

from sdk.layout.screen import current, screen
from sdk.layout.screens import pause_screen, title_screen
import sdk.layout.elements as el

class game_screen(screen):
    def __init__(self):
        super().__init__("game_screen", pause_screen)

        self.current_tile = random_tile()
        self.field = field((5, 5), 8)
        self.total, self.score = 0, 0
        self.speed = 2

        label = el.label(
            "<tile/{}.png>  score: {}",
            [lambda: self.current_tile.color, lambda: self.score],
            (20, 0),
            (255, 255, 255),
            50
        )
        self.add_element(label)

        tooltips = [ el.label("press enter to place", [], (20, 50+0), (255, 255, 255), 30),
                    el.label("move with arrow keys", [], (20, 50+20), (255, 255, 255), 30),
                    el.label("press escape to pause", [], (20, 50+40), (255, 255, 255), 30),
                    el.label("press h to toggle tooltips", [], (20, 50+65), (155, 155, 155), 20) ]

        def check_tooltips():
            return config.get("tooltips")

        [self.add_element(tooltip, check_tooltips) for tooltip in tooltips]


    def handle_event(self, event):
        super().handle_event(event)

        if event.type == pygame.KEYDOWN:
            pos = v(list(self.current_tile.pos))
            match event.key:
                case pygame.K_DOWN:
                    if pos.y + 1 <= len(self.field.array[0]) - len(self.current_tile.array[0]):
                        pos.y += 1
                case pygame.K_UP:
                    if pos.y - 1 >= 0:
                        pos.y -= 1
                case pygame.K_LEFT:
                    if pos.x + 1 <= len(self.field.array[0]) - len(self.current_tile.array):
                        pos.x += 1
                case pygame.K_RIGHT:
                    if pos.x - 1 >= 0:
                        pos.x -= 1
                case pygame.K_RETURN:
                    # place tile
                    self.current_tile.height = self.field.predict_tile(self.current_tile).height
                case pygame.K_h:
                    # toggle tooltips
                    config.set("tooltips", not config.get("tooltips"))
                    config.save()
                case pygame.K_ESCAPE:
                    p = pause_screen(self.score)
                    current.screens.append(p)
                    current.active_screen = p

            self.current_tile.pos = tuple(pos)


    def tick(self, delta_time):
        super().tick(delta_time)
        _height = round(self.current_tile.height)
        self.speed = max(1 * self.total / 15, 2)

        if self.field.colliding(self.current_tile, _height):
            self.field.place(self.current_tile)
            if self.field.over():
                config.set("highscore", max(config.get("highscore"), self.score))
                config.save()
                t = title_screen(self.score)
                current.screens = [t]
                current.active_screen = t
                return
            s = self.field.clear_rows()
            self.current_tile = random_tile()
            self.total += 1
            self.score += 1
            self.score += s * 5
        else:
            self.current_tile.height -= self.speed * delta_time

    def draw(self):
        super().draw()

        renderer.draw_floor(self.field)
        renderer.draw_field(self.field)
        renderer.draw_tile(self.current_tile)
        renderer.draw_transparent_tile(
            self.field.predict_tile(copy.copy(self.current_tile))
        )
