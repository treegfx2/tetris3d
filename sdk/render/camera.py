import numpy as np
import pygame
from math import sin, cos

# this was basically made fully with ai
# i do not understand how the opengl camera works enough and have no interest to

def normalize(v):
    n = np.linalg.norm(v)
    return v / n if n > 0 else v

class gl_camera:
    @staticmethod
    def look_at(eye, target, up):
        f = normalize(target - eye)
        s = normalize(np.cross(f, up))
        u = np.cross(s, f)
        m = np.identity(4, dtype=np.float32)
        m[0, :3] = s
        m[1, :3] = u
        m[2, :3] = -f
        m[0, 3] = -np.dot(s, eye)
        m[1, 3] = -np.dot(u, eye)
        m[2, 3] = np.dot(f, eye)
        return m

    def __init__(self, position):
        self.world_pos = np.array(position, dtype=np.float32)
        self.raster_pos = np.zeros(3, dtype=np.float32)

        self.yaw = -135.0
        self.pitch = -35.0

        self.front = np.array([-3, 0, -3], dtype=np.float32)
        self.up = np.array([0, 1, 0], dtype=np.float32)
        self.right = np.cross(self.front, self.up)

        self.width = pygame.display.Info().current_w
        self.height = pygame.display.Info().current_h

        self.update()

    def update(self):
        yaw, pitch = np.radians(self.yaw), np.radians(self.pitch)

        front = np.array([
            cos(pitch) * cos(yaw),
            sin(pitch),
            cos(pitch) * sin(yaw)
        ], dtype=np.float32)
        self.front = normalize(front)
        self.right = normalize(np.cross(self.front, [0, 1, 0]))
        self.up = normalize(np.cross(self.right, self.front))

        # update raster pos
        self.raster_pos[2] = self.world_pos[2]
        self.raster_pos[0] = (self.world_pos[0] / 100.0 * self.width) + self.width // 2
        self.raster_pos[1] = -(self.world_pos[1] / 100.0 * self.height) + self.height // 2


    def view_matrix(self):
        return self.look_at(self.world_pos, self.world_pos + self.front, self.up)