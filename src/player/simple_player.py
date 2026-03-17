from ..core import Collider
from .base import Player


class SimplePlayerRenderer:
    def __init__(self, radius=40, color="red"):
        self.radius = radius
        self.color = color

    def draw(self, owner, camera):
        camera.draw_circle(owner.pos, self.radius, self.color)


class SimplePlayer(Player):
    def __init__(self, pos, input_map, stats, spd, radius=40, color="red"):
        super().__init__(pos, input_map, stats, spd)
        self.renderer = SimplePlayerRenderer(radius=radius, color=color)
        self.collider = Collider(self, radius)

    def update(self, dt):
        self.pos += self.controller.displacement(dt)

    def draw(self, camera):
        self.renderer.draw(self, camera)
