from ..core.maths import Vector2


class PhysicsPoint:
    def __init__(self, data: Vector2):
        self.data = Vector2(data)
        self.new: list[Vector2] = []

    def push(self, new: Vector2) -> None:
        """
        Sets new position to be averaged.
        """
        self.new.append(Vector2(new))

    def apply(self) -> None:
        """
        Average movement over all constraints.
        """
        if len(self.new) == 0:
            return
        self.data = sum(self.new, Vector2()) / len(self.new)
        self.new = []
