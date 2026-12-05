import pygame.event

from sdk.util import *
import sdk.layout.element as element
from sdk.layout.elements import image

class screen:
    def __init__(self, name: str, parent):
        self.name, self.parent = name, parent
        self.elements = []

    def add_element(self, elem: element.element, condition=None):
        # default to always drawing
        if condition is None:
            condition = lambda: True
        self.elements.append((elem, condition))

    def add_background(self, texture):
        self.elements.insert(0, (image(texture, (0,0), pygame.display.get_window_size()), lambda: True))

    def draw(self):
        [elem[0].draw() for elem in self.elements if elem[1]()]

    def handle_event(self, event:pygame.event.Event):
        [elem[0].handle_event(event) for elem in self.elements]

    def tick(self, delta_time):
        [elem[0].tick(delta_time) for elem in self.elements]

class current:
    active_screen:screen = screen("empty", None)
    screens = [active_screen]