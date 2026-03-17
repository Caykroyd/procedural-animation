from ..core import Collider
from ..core.maths import Vector2, joint_normal, left_normal, normalize_safe
from ..physics import AngleJoint, DistanceConstraint, PhysicsPoint
from .base import Player


class SnakeBody:
    def __init__(self, pos, pts, segment_spacing, angle_limit):
        self.segment_spacing = segment_spacing
        self.angle_limit = angle_limit
        self.pts = [PhysicsPoint(pos + Vector2(i * self.segment_spacing, 0)) for i in range(pts)]
        self.constraints = (
            [DistanceConstraint(pt1, pt2, self.segment_spacing, True) for pt1, pt2 in self.segments]
            + [AngleJoint(pt1, pt2, pt3, self.angle_limit, None, True) for pt1, pt2, pt3 in self.joints]
        )

    @property
    def segments(self):
        return list(zip(self.pts, self.pts[1:]))

    @property
    def joints(self):
        return list(zip(self.pts, self.pts[1:], self.pts[2:]))

    def step(self, head_pos):
        self.pts[0].data = Vector2(head_pos)
        for constraint in self.constraints:
            constraint.apply()
        for pt in self.pts:
            pt.apply()


class SnakeRenderer:
    def draw(self, owner, camera):
        body = owner.body

        for i, (pt1, pt2) in enumerate(body.segments):
            camera.draw_line(pt1.data, pt2.data, "white", 1.5 * owner.thickness[i])

        camera.draw_circle(owner.pos, owner.headsize, "darkgreen")

        skin = owner.skin_pts()
        camera.draw_poly(skin, "darkgreen")
        camera.draw_poly(skin, "white", width=6)

        v = normalize_safe(owner.pos - body.pts[1].data)
        n = left_normal(v)
        camera.draw_circle(owner.pos - 1.0 * owner.headsize * v + 0.7 * owner.headsize * n, 4, "white")
        camera.draw_circle(owner.pos - 1.0 * owner.headsize * v - 0.7 * owner.headsize * n, 4, "white")


class Snek(Player):
    def __init__(self, pos, input_map, stats, spd, pts, thickness):
        super().__init__(pos, input_map, stats, spd)
        self.headsize = 22
        self.thickness = thickness
        self.segment_spacing = 30
        self.angle_limit = 60
        self.body = SnakeBody(pos, pts=pts, segment_spacing=self.segment_spacing, angle_limit=self.angle_limit)
        self.renderer = SnakeRenderer()
        self.collider = Collider(self, self.headsize)

    def update(self, dt):
        self.pos += self.controller.displacement(dt)
        self.body.step(self.pos)

    def skin_pts(self):
        skin_l, skin_r = [], []
        for i, (pt1, pt2, pt3) in enumerate(self.body.joints):
            n = joint_normal(pt1.data, pt2.data, pt3.data)
            v1 = self.thickness[i] * n
            v2 = -v1
            skin_l.append(pt2.data + v1)
            skin_r.append(pt2.data + v2)

        v = normalize_safe(self.pos - self.body.pts[1].data)
        head = [self.pos + self.headsize * v.rotate(th) for th in range(-90, 91, 30)]

        v = normalize_safe(self.body.pts[-1].data - self.body.pts[-2].data)
        tail = [self.body.pts[-1].data + self.thickness[-1] * v.rotate(th) for th in range(-90, 91, 45)]

        return head + skin_r + tail + skin_l[::-1]

    def draw(self, camera):
        self.renderer.draw(self, camera)
