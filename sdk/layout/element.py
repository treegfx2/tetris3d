import pygame.event

class element:
    def __init__(self, func, *args): self.func, self.args = func, args
    def draw(self): return self.func(*self.args)
    def handle_event(self, event:pygame.event.Event): pass
    def tick(self, delta_time): pass