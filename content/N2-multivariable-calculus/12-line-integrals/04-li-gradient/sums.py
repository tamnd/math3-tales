"""The numbers of tale 12.4: the arrows of the hill and the two ends."""
from math import cos, isclose, pi, sin, sqrt

LEGS = [(-1, -1), (1, -1), (1, 0), (0, 0), (0, 1), (-1, 1), (1, 1)]  # the way of the second porter


def p(t):
    return 3 * t - t ** 3


def height(x, y):
    return 1200 + 100 * (p(x) + p(y))


def arrow(x, y):
    return 300 * (1 - x * x), 300 * (1 - y * y)


def simpson(f, a, b, n=2000):
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if k % 2 else 2) * f(a + k * h) for k in range(1, n)))


def along(wind, path, speed, a, b):
    def product(t):
        (u, v), (x, y) = wind(*path(t)), speed(t)
        return u * x + v * y
    return simpson(product, a, b)


def straight(wind, a, b):
    d = (b[0] - a[0], b[1] - a[1])
    return along(wind, lambda t: (a[0] + t * d[0], a[1] + t * d[1]), lambda t: d, 0, 1)


def leg_sums():
    return [straight(arrow, LEGS[k], LEGS[k + 1]) for k in range(6)]


def hill(x, y):
    return x * x * y + y ** 3


def hill_wind(x, y):
    return 2 * x * y, x * x + 3 * y * y


if __name__ == '__main__':
    gains = [round(g, 6) for g in leg_sums()]
    assert gains == [400, 200, -200, 200, -200, 400] and sum(gains) == 800
    assert [height(*a) for a in LEGS] == [800, 1200, 1400, 1200, 1400, 1200, 1600]
    assert all(isclose(g, height(*b) - height(*a)) for g, a, b in zip(gains, LEGS, LEGS[1:], strict=False))
    assert sum(g for g in gains if g > 0) == 1200 and sum(g for g in gains if g < 0) == -400
    assert isclose(300 * (2 - 2 / 3), 400) and isclose(600 * (2 - 2 / 3), 800)
    assert isclose(straight(arrow, (-1, -1), (1, 1)), 800)
    length = sum(abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(LEGS, LEGS[1:], strict=False))
    assert length == 8 and round(2 * sqrt(2), 2) == 2.83
    # another path altogether: a wave from the hollow to the summit
    assert isclose(along(arrow, lambda t: (t, t + sin(pi * t)), lambda t: (1, 1 + pi * cos(pi * t)), -1, 1), 800)
    # the small step at the hut
    assert arrow(0, 0) == (300, 300) and isclose(300 * .01 + 300 * .02, 9) and round(height(.01, .02) - 1200, 4) == 8.9991
    # the hill that Alice builds
    for x, y in ((1, 2), (-2, .5), (.3, -1.7)):
        e = 1e-5
        assert abs((hill(x + e, y) - hill(x - e, y)) / (2 * e) - hill_wind(x, y)[0]) < 1e-6
        assert abs((hill(x, y + e) - hill(x, y - e)) / (2 * e) - hill_wind(x, y)[1]) < 1e-6
        assert isclose(straight(hill_wind, (0, 0), (x, 0)) + straight(hill_wind, (x, 0), (x, y)), hill(x, y))
    assert hill(1, 2) == 10 and hill(1, 0) == 0
    big = along(hill_wind, lambda t: (cos(t), t * t), lambda t: (-sin(t), 2 * t), 0, pi)
    assert isclose(big, pi ** 2 + pi ** 6, rel_tol=1e-7) and round(big, 1) == 971.3
    # weight and friction
    assert isclose(10 * 9.81 * 800, 78480) and 50 * 8000 == 400000 and round(50 * 2000 * sqrt(2), -3) == 141000
    # the questions
    def yx(x, y):
        return y, x
    assert isclose(straight(yx, (1, 2), (3, 4)), 10)
    assert height(1, 1) - height(0, 0) == 400 and height(1, -1) - height(1, 1) == -400 and height(0, 0) - height(1, -1) == 0
    print('ok')
