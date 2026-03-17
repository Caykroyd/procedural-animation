import pygame

Vector2 = pygame.Vector2


def rescale(x, a, b):
    return (x - a) / (b - a)


def normalize_safe(v: pygame.Vector2, eps=1e-9) -> pygame.Vector2:
    length = v.length()
    return v.normalize() if length > eps else Vector2()


def divide(u, v):
    return Vector2(u[0] / v[0], u[1] / v[1])


def multiply(u, v):
    return Vector2(u[0] * v[0], u[1] * v[1])


def slerp(v1, v2, t):
    r1, th1 = v1.as_polar()
    r2, th2 = v2.as_polar()
    r = r1 * (1 - t) + r2 * t
    th = lerp_angle(th1, th2, t)
    v = Vector2()
    v.from_polar((r, th))
    return v


def angle_difference(th1, th2):
    delta = (th2 - th1) % 360
    return ((2 * delta) % 360) - delta


def lerp_angle(th1, th2, t):
    return th1 + t * angle_difference(th1, th2)
