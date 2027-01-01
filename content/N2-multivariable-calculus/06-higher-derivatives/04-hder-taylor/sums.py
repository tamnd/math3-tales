"""The numbers of N2 6.4: the flat and the bent board at the summit, at the post and for e^x cos y."""
from fractions import Fraction as F
from math import cos, exp


def p(t):
    return 3 * t - t**3


def h(x, y):
    """The map of the hut, in metres, with x and y in kilometres."""
    return 1200 + 100 * (p(x) + p(y))


def f(x, y):
    """The slope of the warden, in metres above her hut, with x and y in ropes."""
    return x**3 * y + y * y


def bent(f0, slopes, bends, a, b):
    """The board of degree 2 after the step (a, b). bends has f_xx, f_xy and f_yy."""
    (fx, fy), (fxx, fxy, fyy) = slopes, bends
    return f0 + fx * a + fy * b + (fxx * a * a + 2 * fxy * a * b + fyy * b * b) / 2


SUMMIT = (1600, (0, 0), (-600, 0, -600))
POST = (0, (6, 5), (12, 3, 2))
WAVE = (1, (1, 0), (1, 0, -1))
STEPS = (F(1, 5), F(1, 10), F(1, 20))

if __name__ == '__main__':
    assert h(1, 1) == 1600 and h(-1, -1) == 800 and h(1, -1) == 1200
    for u in STEPS:
        assert h(1 + u, 1 + u) == 1600 - 600 * u * u - 200 * u**3
    assert [float(h(1 + u, 1 + u)) for u in STEPS] == [1574.4, 1593.8, 1598.475]
    assert [float(bent(*SUMMIT, u, u)) for u in STEPS] == [1576, 1594, 1598.5]
    assert [float(1600 - h(1 + u, 1 + u)) for u in STEPS] == [25.6, 6.2, 1.525]
    assert [float(bent(*SUMMIT, u, u) - h(1 + u, 1 + u)) for u in STEPS] == [1.6, .2, .025]
    u = F(1, 10)
    c = u / 3  # the place on the way: there the bends are -620
    assert -600 * (1 + c) == -620 and 1600 - 620 * u * u == h(1 + u, 1 + u)
    # the gap under a level board: 0.3 mm after one metre, 3 m after 100 metres
    assert [F(600, 2) * w * w for w in (F(1, 1000), F(1, 10))] == [F(3, 10000), 3]
    assert (12 * F(1, 100) + 2 * 3 * F(2, 100) + 2 * F(4, 100)) / 2 == F(16, 100)
    assert bent(*SUMMIT, -2, -2) == -800 and h(-1, -1) == 800
    # the walk round the corner at the post
    a, b = F(1, 10), F(1, 5)
    east, slope_north = 6 * a + F(12, 2) * a * a, 5 + 3 * a
    north = slope_north * b + F(2, 2) * b * b
    assert (east, slope_north, north, east + north) == (F(66, 100), F(53, 10), F(11, 10), F(176, 100)) and bent(*POST, a, b) == F(176, 100)
    assert 6 * a + 5 * b == F(8, 5) and f(1 + a, 2 + b) - 6 == F(17682, 10000)
    # e^x cos y
    assert abs(bent(*WAVE, .1, .2) - 1.085) < 1e-12 and abs(exp(.1) * cos(.2) - 1.083141) < 1e-6
    # answers: sin(x + 2y) is 0 + x + 2y and no bends; x^2 y from (1, 1) with the step (0.1, 0.2)
    assert bent(1, (2, 1), (2, 2, 0), a, b) == F(145, 100) and (1 + a)**2 * (1 + b) == F(1452, 1000)
    # the joint: with one bend B the mistake divided by the square of the step is |1/4 - B/2| on the right and |B/2| on the left
    assert min(max(abs(.25 - B / 2), abs(B / 2)) for B in (k / 100 for k in range(-100, 100))) == .125
