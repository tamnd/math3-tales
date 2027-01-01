"""The numbers of N2 14.5: a net in the wind, rain and wind on the round tent, a box, a ball, and the sash with the half twist."""
from fractions import Fraction as F
from math import cos, isclose, pi, sin, sqrt

WIND = (2, 0, 0)
NETS = ((1, 0, 0), (F(4, 5), 0, F(3, 5)), (F(3, 5), 0, F(4, 5)), (0, 0, 1), (-F(3, 5), 0, F(4, 5)), (-1, 0, 0))
RINGS = (.5, 1.5, 2.5)
TURNS = (0, pi / 2, pi, 3 * pi / 2, 2 * pi)


def dot(p, q):
    return sum(a * b for a, b in zip(p, q, strict=True))


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def ring(r):
    """Cloth of a ring of width 1, rain through one square metre of it, and rain through the ring."""
    size = sqrt(1 + r * r)
    return 2 * pi * r * size, -1 / size, -2 * pi * r


def sash(u, v=0.0, half=1):
    """The sash of width 1 on a circle of radius 2. half = 1 is the half twist, half = 0 is no twist."""
    w = half * u / 2
    return (2 + v * cos(w)) * cos(u), (2 + v * cos(w)) * sin(u), v * sin(w)


def pole(u):
    """The pole of length 1 on the middle line of the sash, r_u x r_v divided by 2."""
    return cos(u) * sin(u / 2), sin(u) * sin(u / 2), -cos(u / 2)


if __name__ == '__main__':
    assert all(dot(n, n) == 1 for n in NETS)
    assert [dot(WIND, n) for n in NETS] == [2, F(8, 5), F(6, 5), 0, -F(6, 5), -2]
    # rain on the round tent, pole (u, v, 1)
    assert [tuple(round(x, 2) for x in ring(r)) for r in RINGS] == [(3.51, -.89, -3.14), (16.99, -.55, -9.42), (42.29, -.37, -15.71)]
    assert round(sum(ring(r)[2] for r in RINGS), 2) == -28.27 and isclose(sum(ring(r)[2] for r in RINGS), -9 * pi)
    # wind (2, 0, 0) through the tent: F.N = 2u over the disc of radius 3
    n = 600
    h = 6 / n
    places = [(-3 + (i + .5) * h, -3 + (j + .5) * h) for i in range(n) for j in range(n)]
    west = sum(2 * u for u, v in places if u < 0 and u * u + v * v <= 9) * h * h
    assert abs(west + 36) < .05 and isclose(2 * 2 / 3 * 27, 36)
    shadow = sum(4.5 - (-3 + (i + .5) * h) ** 2 / 2 for i in range(n)) * h
    assert abs(shadow - 18) < 1e-3
    # the box and the ball with the wind (x, y, z)
    faces = [((1, 0, 0), 1), ((-1, 0, 0), 0), ((0, 1, 0), 1), ((0, -1, 0), 0), ((0, 0, 1), 1), ((0, 0, -1), 0)]
    for normal, want in faces:
        m = 7
        total = F(0)
        for i in range(m):
            for j in range(m):
                a, b = F(2 * i + 1, 2 * m), F(2 * j + 1, 2 * m)
                k = next(i for i, x in enumerate(normal) if x)
                p = [a, b]
                p.insert(k, 1 if normal[k] > 0 else 0)
                total += dot(p, normal) * F(1, m * m)
        assert total == want
    for a in (1, 2):
        m = 2000
        skin = sum(a ** 3 * sin((i + .5) * pi / m) for i in range(m)) * pi / m * 2 * pi
        assert isclose(skin, 4 * pi * a ** 3, rel_tol=1e-5) and isclose(4 * pi * a ** 3, 3 * 4 / 3 * pi * a ** 3)
    # the sash: the pole by small steps, and its start and end
    for u in (.3, 1, 2.5, 4, 6):
        e = 1e-6
        ru = [(p - q) / 2 / e for p, q in zip(sash(u + e), sash(u - e), strict=True)]
        rv = [(p - q) / 2 / e for p, q in zip(sash(u, e), sash(u, -e), strict=True)]
        assert all(abs(x / 2 - y) < 1e-6 for x, y in zip(cross(ru, rv), pole(u), strict=True))
        assert isclose(dot(pole(u), pole(u)), 1)
    assert sash(0) == (2, 0, 0) and cross((0, 2, 0), (1, 0, 0)) == (0, 0, -2)
    shown = [tuple(round(x, 2) + 0 for x in pole(u)) for u in TURNS]
    assert shown == [(0, 0, -1), (0, .71, -.71), (-1, 0, 0), (0, -.71, .71), (0, 0, 1)], shown
    assert all(abs(x - y) < 1e-9 for x, y in zip(sash(0, .3), sash(2 * pi, -.3), strict=True))
    # questions: tent with a flat ground; wind (0, 0, z) out of the box
    print('ok')
