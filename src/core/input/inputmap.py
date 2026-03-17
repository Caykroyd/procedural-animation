import math

import pygame
from pygame import Vector2


class Axis:
    def __init__(self, p_keys=None, n_keys=None, momentum=30):
        self.p_keys = set() if p_keys is None else set(p_keys)
        self.n_keys = set() if n_keys is None else set(n_keys)
        self.value = 0
        self.m = momentum

    def update(self, pressed, dt):
        new = any(pressed[k] for k in self.p_keys) - any(pressed[k] for k in self.n_keys)
        w = pygame.math.clamp(self.m * dt, 0, 1)
        self.value = pygame.math.lerp(self.value, new, w)
        if math.isclose(self.value, 0, abs_tol=1e-2):
            self.value = 0


class Axis2D:
    def __init__(self, axis1, axis2):
        self.axis1 = axis1
        self.axis2 = axis2
        self.value = Vector2(0, 0)

    def update(self, pressed, dt):
        self.axis1.update(pressed, dt)
        self.axis2.update(pressed, dt)
        self.value = Vector2(self.axis1.value, self.axis2.value)


class Input:
    WASD = Axis2D(
        Axis(p_keys={pygame.K_d, pygame.K_RIGHT}, n_keys={pygame.K_a, pygame.K_LEFT}),
        Axis(p_keys={pygame.K_s, pygame.K_DOWN}, n_keys={pygame.K_w, pygame.K_UP}),
    )

    def __init__(self):
        self._pressed = pygame.key.get_pressed()

    def update(self, dt):
        self._pressed = pygame.key.get_pressed()
        Input.WASD.update(self._pressed, dt)

    def is_pressed(self, key):
        return self._pressed[key]
