from ..maths.vector import Vector2

class Collider:
    def __init__(self, owner, radius):
        self.owner = owner
        self.radius = radius
        self.objs = set()
        self.buff = set()

    @property
    def pos(self):
        return self.owner.pos

    def overlaps(self, other):
        u = self.pos - other.pos
        r = self.radius + other.radius
        return u.length_squared() <= r ** 2

    def overlaps_point(self, point):
        u = Vector2(point) - self.pos
        return u.length_squared() <= self.radius ** 2

    def flip_buffer(self):
        self.buff = self.objs
        self.objs = set()

    def add(self, other):
        self.objs.add(other)
        if other not in self.buff:
            if hasattr(self, "on_collider_enter"):
                self.on_collider_enter(other)