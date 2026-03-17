from ..core.maths import Vector2, normalize_safe


class DirectionalController:
    def __init__(self, input_map, spd):
        self.input = input_map
        self.spd = spd

    @property
    def axis(self):
        return Vector2(self.input.WASD.value)

    def displacement(self, dt):
        return normalize_safe(self.axis) * self.spd * dt
