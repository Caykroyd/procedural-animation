import math

from ..core.maths import Vector2, normalize_safe
from .points import PhysicsPoint


class DistanceConstraint:
    def __init__(self, pt1: PhysicsPoint, pt2: PhysicsPoint, dist: float, hierarchical: bool = False):
        self.pt1 = pt1
        self.pt2 = pt2
        self.dist = dist
        self.hierarchical = hierarchical

    def apply(self) -> None:
        if self.hierarchical:
            self._apply_hierarchical()
        else:
            self._apply_equal()

    def _apply_hierarchical(self) -> None:
        p1 = self.pt1.data
        p2 = self.pt2.data
        v = normalize_safe(p2 - p1)
        p2_new = p1 + self.dist * v
        self.pt2.data = p2_new

    def _apply_equal(self) -> None:
        p1 = self.pt1.data
        p2 = self.pt2.data
        v = normalize_safe(p1 - p2)
        p1_new = p2 + self.dist * v / 2
        p2_new = p1 - self.dist * v / 2
        self.pt1.push(p1_new)
        self.pt2.push(p2_new)


class AngleJoint:
    def __init__(
        self,
        pt1: PhysicsPoint,
        pt2: PhysicsPoint,
        pt3: PhysicsPoint,
        angle_min=None,
        angle_max=None,
        hierarchical: bool = False,
    ):
        self.pt1 = pt1
        self.pt2 = pt2
        self.pt3 = pt3
        self.angle_min = angle_min if angle_min is not None else None
        self.angle_max = angle_max if angle_max is not None else None
        self.hierarchical = hierarchical  # Whether all points are free or pt3 is fixed

    def apply(self) -> None:
        p1 = self.pt1.data
        p2 = self.pt2.data
        p3 = self.pt3.data

        v1 = normalize_safe(p1 - p2)
        v3 = normalize_safe(p3 - p2)

        dot = v1 * v3

        apply_constraint = self._apply_hierarchical if self.hierarchical else self._apply_equal

        if not self._in_range_min(dot):
            apply_constraint(self.angle_min, v1, v3)
        elif not self._in_range_max(dot):
            apply_constraint(self.angle_max, v1, v3)

    def _in_range_min(self, x: float) -> bool:
        return self.angle_min is None or x < math.cos(math.radians(self.angle_min))

    def _in_range_max(self, x: float) -> bool:
        return self.angle_max is None or x > math.cos(math.radians(self.angle_max))

    def _apply_hierarchical(self, angle: float, v1: Vector2, v3: Vector2) -> None:
        """
        Apply constraint assuming pt1 is fixed.
        """
        p2 = self.pt2.data
        p3 = self.pt3.data

        cross = Vector2.cross(v1, v3)
        angle = math.copysign(angle, cross)
        v3 = v1.rotate(angle)
        p3_new = p2 + v3 * (p3 - p2).length()
        self.pt3.data = p3_new

    def _apply_equal(self, angle: float, v1: Vector2, v3: Vector2) -> None:
        """
        Apply constraint equally to pt1 and pt3.
        """
        p1 = self.pt1.data
        p2 = self.pt2.data
        p3 = self.pt3.data

        cross = Vector2.cross(v3, v1)

        angle0 = v3.angle_to(v1)
        angle1 = math.copysign(angle, cross)

        u1 = v3.rotate(+(angle0 + angle1) / 2)
        u3 = v1.rotate(-(angle0 + angle1) / 2)

        p1_new = p2 + u1 * (p1 - p2).length()
        p3_new = p2 + u3 * (p3 - p2).length()

        self.pt1.push(p1_new)
        self.pt3.push(p3_new)
