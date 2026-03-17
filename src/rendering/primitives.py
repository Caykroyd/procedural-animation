from ..core.maths import Vector2


class DrawSegment:
    def __init__(self, pt1, pt2, polar_pts, fill: dict = None, outline: dict = None):
        self.pt1 = pt1
        self.pt2 = pt2
        self.polar_pts = polar_pts
        self.fill = fill
        self.outline = outline

    def _to_cartesian(self, polar):
        if isinstance(polar, Vector2):
            return Vector2(polar)
        v = Vector2()
        v.from_polar(tuple(polar))
        return v

    def draw(self, camera):
        origin = (self.pt1.data + self.pt2.data) / 2
        pts = [origin + self._to_cartesian(pt) for pt in self.polar_pts]
        if self.fill:
            camera.draw_poly(pts, *self.fill)
        if self.outline:
            camera.draw_poly(pts, *self.outline)
