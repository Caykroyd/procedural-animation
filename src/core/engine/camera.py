import math

import pygame
import pygame.gfxdraw

from .base import GameObject
from ..maths.vector import Vector2, divide, multiply, normalize_safe


class Camera:
    def __init__(self, canvas: pygame.Surface, pos, fov, res):
        self.canvas = canvas
        self.fov = Vector2(fov)  # in world coords
        self.res = Vector2(res)  # in screen coords
        self.pos = Vector2(pos)  # in world coords
        self.scale = divide(self.res, self.fov)  # px / cm

    def world_to_screen_point(self, pos):
        return multiply(Vector2(pos) - self.pos, self.scale) + self.res / 2

    def screen_to_world_point(self, spos):
        return divide(Vector2(spos) - self.res / 2, self.scale) + self.pos

    def draw_circle(self, pos, radius, color):
        spos = self.world_to_screen_point(pos)
        srad = max(1, int(round(radius * max(*self.scale))))
        pygame.draw.circle(self.canvas, color, spos, srad)

    def draw_line(self, pos1, pos2, color, width = 1):
        spos1 = self.world_to_screen_point(pos1)
        spos2 = self.world_to_screen_point(pos2)
        swidth = max(1, int(math.ceil(width * max(*self.scale))))
        pygame.draw.line(self.canvas, color, spos1, spos2, swidth)

    def draw_poly(self, pts, color, width = 0):
        spts = [self.world_to_screen_point(pt) for pt in pts]
        swidth = int(math.ceil(width * max(*self.scale))) if width > 0 else 0
        pygame.draw.polygon(self.canvas, color, spts, swidth)

    def draw_curve(self, pts, color, steps: int = 5):
        spts = [self.world_to_screen_point(pt) for pt in pts]
        pygame.gfxdraw.bezier(self.canvas, spts, steps, color)

class SmoothCameraFollow(GameObject):
    def __init__(self, camera, target, speed):
        super().__init__(Vector2(0, 0))
        self.camera = camera
        self.target = target
        self.speed = speed

    def update(self, dt):
        pos_cam = self.camera.pos
        pos_tar = self.target.pos

        t = pygame.math.clamp(self.speed * dt, 0, 1)
        pos_new = pos_cam * (1 - t) + pos_tar * t

        self.camera.pos = pos_new

