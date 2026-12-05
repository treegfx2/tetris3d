import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *
from commons import logger

class vec2:
    # use like vec2(x,y) or vec2((x,y))
    def __init__(self, x, y = None):
        if y is None:
            self.x, self.y = x[0], x[1]
        else:
            self.x, self.y = x, y

    def aspect(self):
        return self.x / self.y

    def __iter__(self):
        for val in [self.x, self.y]:
            yield val

class vec3:
    # use like vec3(x,y,z) or vec2((x,y,z))
    def __init__(self, x, y = None, z = None):
        if y is None and z is None:
            self.x, self.y, self.z = x
        else:
            self.x, self.y, self.z = x, y, z

    def __iter__(self):
        for val in [self.x, self.y, self.z]:
            yield val

# helper function to infer vector types
def v(x, y = None, z = None):
    if type(x) == vec2 or type(x) == vec3:
        return x
    if y is None and z is None:
        if len(x) == 2:
            return vec2(x)
        elif len(x) == 3:
            return vec3(x)
        raise TypeError("vector type not supported")
    elif z is None:
        return vec2(x, y)
    else:
        return vec3(x, y, z)
    
class aabb:
    def __init__(self, topright, topleft, bottomright, bottomleft):
        self.topright = topright
        self.topleft = topleft
        self.bottomright = bottomright
        self.bottomleft = bottomleft
        
    def __str__(self):
        return ''.join([str(self.topright), str(self.topleft), str(self.bottomright), str(self.bottomleft)])


class window:
    def __init__(self):
        pass

    @staticmethod
    def init(title:str, res:vec2, fov:float, icon:str = ""):
        pygame.init()
        pygame.display.set_mode((res.x, res.y), DOUBLEBUF | OPENGL | GL_DEPTH_BUFFER | RESIZABLE, vsync=1)
        pygame.display.set_caption(title)
        if len(icon) > 0:
            surface = pygame.image.load(icon)
            pygame.display.set_icon(surface)
        glMatrixMode(GL_PROJECTION)
        gluPerspective(fov, res.aspect(), 0.01, 500)
        glMatrixMode(GL_MODELVIEW)
        logger.info("initialized gl context")


class fixed_timestep:
    def __init__(self, ticks_per_second:int, max_catch_up_steps=5):
        self.step = 1.0 / ticks_per_second
        self.max_elapsed = self.step * max_catch_up_steps
        self.accumulator = 0.0

    def advance(self, elapsed, callback):
        self.accumulator = min(
            self.accumulator + max(elapsed, 0.0),
            self.max_elapsed
        )

        while self.accumulator >= self.step:
            callback(self.step)
            self.accumulator -= self.step