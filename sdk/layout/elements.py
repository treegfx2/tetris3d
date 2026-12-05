import re
from sdk.util import v
import pygame
from sdk.render.renderer import o2d

from sdk.layout.element import element

class image(element):
    def __init__(self, texture:str, pos: tuple = (0,0), scale: tuple = (1,1), repeat = 1):
        super().__init__(o2d.texture, texture, pos, scale, repeat)

class label(element):
    def get_text(self):
        return self.fmt.format(*[get() for get in self._args])

    def __init__(self, fmt: str, _args:list, pos = (0, 0), color: tuple = (255, 255, 255), font_size: int = 20, bg = (0,0,0)):
        self.fmt, self._args = fmt, _args
        self.rule = re.compile(r"<(.*)>")
        self.pos, self.color, self.font_size, self.bg = v(pos), color, font_size, bg
        super().__init__(
            o2d.text,
            self.get_text(),
            (self.pos.x, self.pos.y + font_size),
            color, bg, font_size
        )

    def draw(self):
        s = self.get_text()
        emojis = re.findall(self.rule, s)
        if len(emojis) > 0:
            s = re.sub(self.rule, "    ", s)

        self.func(s, (self.pos.x, self.pos.y + self.font_size), self.color, self.bg, self.font_size)

        font = pygame.font.SysFont(None, self.font_size)
        x_base, y_base = self.pos
        current_index = 0

        for emoji in emojis:
            placeholder_index = s.index("    ", current_index)
            text_up_to_emoji = s[:placeholder_index]
            text_surface = font.render(text_up_to_emoji, True, self.color, self.bg)
            x = x_base + text_surface.get_width()
            y = y_base

            o2d.texture(
                emoji,
                (x, y + self.font_size * 0.2),
                (self.font_size * 0.8, self.font_size * 0.8)
            )

            current_index = placeholder_index + 3

class button(label):
    def __init__(self, action, fmt: str, _args:list, pos = (0, 0), color: tuple = (255, 255, 255), font_size: int = 20, bg = (0,0,0)):
        self.hovered = False
        self.action = action
        self.default_bg = bg
        super().__init__(fmt, _args, pos, color, font_size, bg)

    def _contains(self, pos):
        pos = v(pos)
        text = self.get_text()
        text_without_emojis = re.sub(self.rule, "    ", text)
        font = pygame.font.SysFont(None, self.font_size)
        width = v(font.size(text_without_emojis)).x

        for emoji in re.finditer(self.rule, text):
            placeholder_index = len(re.sub(self.rule, "    ", text[:emoji.start()]))
            emoji_right = font.size(text_without_emojis[:placeholder_index])[0] + self.font_size * 0.8
            width = max(width, emoji_right)

        top = self.pos.y + self.font_size - font.get_height()
        return self.pos.x <= pos.x < self.pos.x + width and top <= pos.y < top + font.get_height()

    def tick(self, delta_time):
        self.hovered = self._contains(pygame.mouse.get_pos())

    def handle_event(self, event: pygame.event.Event):
        if event.type == pygame.MOUSEMOTION:
            self.hovered = self._contains(event.pos)
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self._contains(event.pos):
                self.action()

    def draw(self):
        self.bg = (255, 255, 255) if self.hovered else self.default_bg
        super().draw()

