"""The numbers of N2 14.6: the round tent in the books of two tailors, three rings counted twice, the half ball as a graph, and covers that count twice."""
from math import cos, hypot, isclose, pi, sin, sqrt

PATCH = (2, 2)
RINGS = (.5, 1.5, 2.5)
TENT = 2 * pi / 3 * (10 * sqrt(10) - 1)
CUTS = (1, 1.9, 1.99, 1.999)


def tent(u, v):
    return u, v, 4.5 - (u * u + v * v) / 2


def other(s, t):
    """The second tailor: distance from the mast and turn."""
    return tent(s * cos(t), s * sin(t))


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def pole(rule, a, b, h=1e-5):
    """The pole of a rule at the address (a, b), from small steps."""
    p = [(x - y) / 2 / h for x, y in zip(rule(a + h, b), rule(a - h, b), strict=True)]
    q = [(x - y) / 2 / h for x, y in zip(rule(a, b + h), rule(a, b - h), strict=True)]
    return cross(p, q)


def near(p, q):
    return all(abs(a - b) < 1e-6 for a, b in zip(p, q, strict=True))


def half_ball(b, a=2):
    """The cloth of the half ball of radius a over the disc of radius b."""
    return 2 * pi * a * (a - sqrt(a * a - b * b))


if __name__ == '__main__':
    s, t = sqrt(8), pi / 4
    assert near(other(s, t), (2, 2, .5)) and round(s, 2) == 2.83
    # three books at the patch
    assert near(pole(tent, 2, 2), (2, 2, 1)) and hypot(2, 2, 1) == 3
    his = pole(other, s, t)
    assert near(his, (s * 2, s * 2, s)) and round(hypot(*his), 2) == 8.49 and [round(x, 2) for x in his] == [5.66, 5.66, 2.83]
    assert near(pole(lambda p, q: tent(2 * p, q), 1, 2), (4, 4, 2)) and hypot(4, 4, 2) == 6
    assert near(cross((2, 0, -4), (0, 1, -2)), (4, 4, 2))
    # his arrows as a mixture of ours: a, b, c, d
    a, b, c, d = cos(t), sin(t), -s * sin(t), s * cos(t)
    assert [round(x, 2) for x in (a, b, c, d)] == [.71, .71, -2, 2] and isclose(a * d - b * c, s) and isclose(hypot(*his) / s, 3)
    ru, rv = (1, 0, -2), (0, 1, -2)
    first, second = (tuple(p * x + q * y for x, y in zip(ru, rv, strict=True)) for p, q in ((a, b), (c, d)))
    assert near(cross(first, second), his) and [round(x, 2) for x in first] == [.71, .71, -2.83] and near(second, (-2, 2, 0))
    # the other order turns the pole round
    assert near(pole(lambda q, p: other(p, q), t, s), [-x for x in his])
    # three rings, each in both books
    rows = [(2 * pi * r, sqrt(1 + r * r), 2 * pi, r * sqrt(1 + r * r)) for r in RINGS]
    assert [[round(x, 3) for x in (q[1], q[3])] for q in rows] == [[1.118, .559], [1.803, 2.704], [2.693, 6.731]]
    assert [round(q[0] * q[1], 2) for q in rows] == [round(q[2] * q[3], 2) for q in rows] == [3.51, 16.99, 42.29]
    assert [round(x * 6.283, 2) for x in (.559, 2.704, 6.731)] == [3.51, 16.99, 42.29]
    n = 20000
    mids = [3 * (i + .5) / n for i in range(n)]
    assert isclose(sum(r * sqrt(1 + r * r) for r in mids) * 3 / n * 2 * pi, TENT, rel_tol=1e-7) and round(TENT, 1) == 64.1
    assert round(2 * TENT, 1) == 128.3
    # rain: -s on his flat cloth, -1 on our ground
    assert isclose(-sum(mids) * 3 / n * 2 * pi, -9 * pi, rel_tol=1e-7) and round(9 * pi, 2) == 28.27
    # the half ball as a graph over the disc of radius b < 2
    assert [round(half_ball(b), 2) for b in CUTS] == [3.37, 17.29, 22.62, 24.34] and round(8 * pi, 2) == 25.13
    for b in (1, 1.9):
        m = 20000
        ring = sum(2 * r / sqrt(4 - r * r) * 2 * pi for r in (b * (i + .5) / m for i in range(m))) * b / m
        assert isclose(ring, half_ball(b), rel_tol=1e-6)
    assert [round(2 / sqrt(4 - b * b), 1) for b in CUTS] == [1.2, 3.2, 10.0, 31.6]
    # questions: the turn in degrees, and a cloth that is folded back
    assert round(2 * pi / 180, 4) == .0349 and isclose(2 * pi / 180 * 360 * 2, 8 * pi)
    m = 1000
    strip = [-1 + 2 * (i + .5) / m for i in range(m)]
    assert isclose(sum(abs(2 * p) for p in strip) * 2 / m, 2, rel_tol=1e-4) and abs(sum(2 * p for p in strip)) < 1e-9
    print('ok')
