import math

import pygame

from ..core import Collider
from ..core.maths import (
    Vector2,
    centroid,
    distance_midpoint,
    left_normal,
    normal_expand,
    normalize_safe,
    poly_area,
    rescale,
)
from .base import Player


class SoftbodyRenderer:
    def draw(self, owner, camera):
        camera.draw_poly(owner.body.pts, "pink")


class SoftbodyBody:
    def __init__(self, pos, radius=50, n_pts=15, rigidness=1e-2, puffiness=1):
        self.radius = radius
        self.pts = [
            pos + radius * Vector2(math.cos(2 * math.pi * n / n_pts), math.sin(2 * math.pi * n / n_pts))
            for n in range(n_pts)
        ]
        self.target_area = puffiness * poly_area(self.pts)
        self.circumference = 2 * math.pi * radius
        self.segment_spacing = 2 * radius * math.tan(math.pi / n_pts)
        self.rigidness = rigidness
        self.phase = 0
        self.axis_prev = Vector2()

    def apply_input(self, pos, axis, spd, dt, eps=1e-8):
        ds = spd * dt

        if axis.length_squared() < eps:
            return Vector2(pos)

        self.phase = (self.phase + 5 * dt) % (2 * math.pi)

        factor = (1 + math.cos(self.phase)) / 2
        bias = 0.5
        new = Vector2(pos) + axis * ds * (bias + (1 - bias) * factor)

        o = centroid(self.pts)
        v = new - o
        max_offset = 60
        if v.length() > max_offset:
            new = o + max_offset * normalize_safe(v)

            max_forward = max((pt - o) * axis for pt in self.pts)
            min_forward = min((pt - o) * axis for pt in self.pts)
            for i, pt in enumerate(self.pts):
                forward = (pt - o) * axis
                left = (pt - o) * left_normal(axis)
                x = rescale(forward, min_forward, max_forward) if max_forward != min_forward else 0
                y = (abs(left) - self.radius) / self.radius
                y = pygame.math.clamp(y, 0, 1)
                factor = (1 + math.sin(self.phase + 2 * math.pi * x)) / 2
                blend = 0.85
                self.pts[i] += ((1 - blend) * x + blend * factor) * ds * axis

        return new

    def relax(self, pos, nucleus_radius=60, iterations=3):
        spac = self.segment_spacing

        for _ in range(iterations):
            area = poly_area(self.pts)
            s = self.rigidness * (self.target_area - area) / self.circumference

            pts = self.pts
            n_pts = len(self.pts)
            new = [[] for _ in range(n_pts)]
            for i in range(n_pts):
                j = (i + 1) % n_pts
                k = (i + 2) % n_pts

                pti, ptj = distance_midpoint(spac, pts[i], pts[j])
                new[i].append(pti)
                new[j].append(ptj)

                ptj = normal_expand(s, pts[i], pts[j], pts[k])
                new[j].append(ptj)

                d = (pts[i] - pos).length()
                if d < nucleus_radius:
                    pti = pos + nucleus_radius * normalize_safe(pts[i] - pos)
                    new[i].append(pti)

            for i in range(n_pts):
                self.pts[i] = sum(new[i], Vector2()) / len(new[i])


class Softbody(Player):
    def __init__(self, pos, input_map, stats, spd, radius=50, n_pts=15, rigidness=1e-2, puffiness=1):
        super().__init__(pos, input_map, stats, spd)
        self.body = SoftbodyBody(pos, radius=radius, n_pts=n_pts, rigidness=rigidness, puffiness=puffiness)
        self.pos = centroid(self.body.pts)
        self.renderer = SoftbodyRenderer()
        self.collider = Collider(self, radius)

    def update(self, dt):
        axis = self.controller.axis
        self.pos = self.body.apply_input(self.pos, axis, self.controller.spd, dt)
        self.body.relax(self.pos)

    def draw(self, camera):
        self.renderer.draw(self, camera)
