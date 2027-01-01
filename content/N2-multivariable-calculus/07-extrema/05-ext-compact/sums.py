"""The numbers of N2 7.5: a round pasture with a fence. One unit of way is 100 m and one unit of height is 10 m."""
from fractions import Fraction as F
from math import cos, hypot, isclose, pi, sin, sqrt


def f(x, y):
    return x ** 2 + 2 * y ** 2 - x


def fence(c):
    """The height on the fence at the place with the east number c."""
    return 2 - c ** 2 - c


TOP = (-.5, sqrt(3) / 2)
ROUND = [F(-1), F(-1, 2), F(0), F(1, 2), F(1)]


QUARTERS = {(-1, 1): F(9, 4), (1, 1): F(2), (-1, -1): F(9, 4), (1, -1): F(2)}  # west or east, south or north: the largest height there


def shrink(times):
    """The square around the pasture and the good parts: (west edge, south edge, side). Each part holds the northern highest place."""
    boxes = [(-1., -1., 2.)]
    for _ in range(times):
        a, b, side = boxes[-1]
        half = side / 2
        boxes.append((a + half if TOP[0] >= a + half else a, b + half if TOP[1] >= b + half else b, half))
    return boxes


if __name__ == '__main__':
    h = F(1, 2)
    assert f(h, F(0)) == F(-1, 4)
    e = F(1, 1000)
    for x, y in ((h, F(0)), (F(-1, 2), F(3, 4)), (F(1), F(1, 3))):
        assert (f(x + e, y) - f(x - e, y)) / (2 * e) == 2 * x - 1 and (f(x, y + e) - f(x, y - e)) / (2 * e) == 4 * y
        assert f(x, y) == (x - h) ** 2 + 2 * y ** 2 - F(1, 4)
    assert [fence(c) for c in ROUND] == [2, F(9, 4), 2, F(5, 4), 0]
    for c in ROUND:
        assert isclose(f(float(c), sqrt(1 - float(c) ** 2)), float(fence(c)), abs_tol=1e-12)
    # the highest and the lowest value, a second time, on a fine net of the whole pasture
    net = [(r / 100 * cos(k * pi / 180), r / 100 * sin(k * pi / 180)) for r in range(101) for k in range(360)]
    assert abs(max(f(*q) for q in net) - 2.25) < 1e-9 and abs(min(f(*q) for q in net) + .25) < 1e-9
    for (a, b), z in QUARTERS.items():
        assert abs(max(f(*q) for q in net if q[0] * a >= -1e-12 and q[1] * b >= -1e-12) - z) < 1e-9
    for a, b, side in shrink(9):
        assert a <= TOP[0] <= a + side and b <= TOP[1] <= b + side
    assert shrink(1)[1] == (-1, 0, 1)
    assert abs(max(net, key=lambda q: f(*q))[0] + .5) < 1e-9
    assert round(TOP[1], 2) == .87 and abs(f(*TOP) - 2.25) < 1e-12
    # the arrow at the top is four times the way from the middle
    assert isclose(2 * TOP[0] - 1, 4 * TOP[0]) and isclose(4 * TOP[1], 4 * TOP[1]) and round(4 * TOP[1], 2) == 3.46
    # from the middle to the top and farther: 7/4 s^2 + s/2
    assert all(isclose(f(s * TOP[0], s * TOP[1]), 1.75 * s * s + .5 * s) for s in (.1, .5, .9, 1, 1.2))
    assert round(1.75 * .99 ** 2 + .5 * .99, 2) == 2.21 and round(1.75 * .999 ** 2 + .5 * .999, 3) == 2.246
    assert round(1.75 * .9 ** 2 + .5 * .9, 2) == 1.87 and F(1, 4) + 2 * F(3, 4) == F(7, 4)
    # outside the circle of radius 1 around (1/2, 0) the height is more than 3/4
    for k in range(360):
        for d in (1, 1.3, 2, 7):
            x, y = .5 + d * cos(k * pi / 180), d * sin(k * pi / 180)
            assert f(x, y) >= d * d - .25 - 1e-9
    assert f(0, 0) == 0 and hypot(0 - .5, 0) < 1
    # the questions
    best = max((cos(k / 1000) + sin(k / 1000), k / 1000) for k in range(6284))
    assert abs(best[0] - sqrt(2)) < 1e-6 and abs(best[1] - pi / 4) < 1e-3
    grid = [F(i, 10) for i in range(-10, 21)]
    assert max(x * x - 2 * x + y * y for x in grid if x >= 0 for y in grid if 0 <= y <= 1) == 1
    assert min(x * x - 2 * x + y * y for x in grid if x >= 0 for y in grid if 0 <= y <= 1) == -1
    print('ok')
