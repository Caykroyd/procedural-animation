import math
from .vector import *

## Vectors ##

def left_normal(u):
    return Vector2(-u.y, u.x)

def joint_normal(pt1, pt2, pt3, eps=1e-8):
    v1 = normalize_safe(pt2 - pt1)
    v2 = normalize_safe(pt3 - pt2)

    n1 = left_normal(v1)
    n2 = left_normal(v2)

    n = (n1 + n2)
    if n.length_squared() < eps: # colinear edge case
        n = n1 * math.copysign(1, v1.cross(v2))

    return normalize_safe(n)


## Constraints ##

def distance_constraint(dist, point, anchor):
    # hierarchical constraint
    v = normalize_safe(point - anchor)
    return anchor + dist * v

def distance_midpoint(dist, p1, p2):
    # modifies both points simultaneously
    v = normalize_safe(p1 - p2)
    m = (p1 + p2)/2
    return m + v*dist/2, m - v*dist/2

def normal_expand(dist, p1, p2, p3):
    v = p1 - p3
    n = left_normal(v)
    return p2 + dist * n

def angle_constraint(angle, pt1, pt2, pt3):
    n1 = normalize_safe(pt1 - pt2)
    n2 = normalize_safe(pt3 - pt2)
    if n1 * n2 > math.cos(math.radians(angle)):
        angle = math.copysign(angle, Vector2.cross(n2, n1))
        n1 = n2.rotate(angle)
        pt1 = pt2 + n1 * (pt1 - pt2).length()
    return pt1


## Area ##

def trapezoid(pt1, pt2):
    x1, y1 = pt1
    x2, y2 = pt2
    return (x2-x1)*(y1+y2)/2

def centroid(pts):
    return sum(pts, Vector2()) / len(pts)

def poly_area(pts):
    # Origin
    o = centroid(pts)
    
    area = 0
    pt1 = pts[-1]
    for pt2 in pts:
        area += trapezoid(pt1-o,pt2-o)
        pt1 = pt2
    return abs(area)

