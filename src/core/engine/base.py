from abc import ABC

from ..maths.vector import Vector2


class GameObject(ABC):
    def __init__(self, pos, layer: int = 0):
        self.pos = Vector2(pos)
        self.layer = layer
        self.game = None
        self.world = None
        self.destroyed = False

    def create(self):
        pass

    def update(self, dt):
        pass

    def draw(self, camera):
        pass

    def destroy(self):
        pass
