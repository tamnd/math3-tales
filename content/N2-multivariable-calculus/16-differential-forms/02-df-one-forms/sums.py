"""The numbers of N2 16.2: what the eater at (1, 2) makes of a step, a path in one bite and in many, a ring, and two units of length."""
from fractions import Fraction as F
from math import cos, isclose, pi, sin

PLACE, STEP = (1, 2), (3, 1)
MEALS = ((1, 0), (0, 1), (3, 1), (6, 2), (-3, -1), (3, 2))
PLACES = ((1, 2), (2, 1), (0, 0), (0, -1))
BITES = (1, 2, 4, 10, 100)


def eater(x, y):
    """y^2 dx + x dy"""
    return y * y, x


def eat(row, step):
    return sum(a * b for a, b in zip(row, step, strict=True))


def bites(n, form=lambda x, y: (y, x)):
    """The path (t, t^2) in n bites, each served at the place where it begins."""
    total = F(0)
    for k in range(n):
        a, b = F(k, n), F(k + 1, n)
        total += eat(form(a, a * a), (b - a, b * b - a * a))
    return total


def along(form, place, n=20000):
    """The sum along place(t), t from 0 to 1, with the form in the middle of each bite."""
    total = 0
    for k in range(n):
        a, b = place(k / n), place((k + 1) / n)
        m = place((k + .5) / n)
        total += eat(form(*m), [q - p for p, q in zip(a, b, strict=True)])
    return total


def height(x, y):
    return 1200 + 100 * (3 * x - x**3 + 3 * y - y**3)


if __name__ == '__main__':
    row = eater(*PLACE)
    assert row == (4, 1) and [eat(row, v) for v in MEALS] == [4, 1, 13, 26, -13, 14] and 13 + 1 == 14
    assert [eat(eater(*q), STEP) for q in PLACES] == [13, 5, 0, 3]
    # the eater of the height at the hut
    d = 1e-6
    assert isclose((height(d, 0) - height(0, 0)) / d, 300, rel_tol=1e-6) and eat((300, 300), (.1, .1)) == 60
    assert isclose(height(.1, .1), 1259.8) and isclose(height(.01, .01), 1205.9998) and eat((300, 300), (.01, .01)) == 6
    # the path in bites: 1 - 1/n, and in the end 1 = xy at the end less xy at the start
    assert [bites(n) for n in BITES] == [0, F(1, 2), F(3, 4), F(9, 10), F(99, 100)] and all(bites(n) == 1 - F(1, n) for n in range(1, 30))
    assert isclose(along(lambda x, y: (y, x), lambda t: (t, t * t)), 1, rel_tol=1e-8) and 1 * 1 - 0 * 0 == 1
    # the two bites by hand
    assert eat((0, 0), (F(1, 2), F(1, 4))) == 0 and eat((F(1, 4), F(1, 2)), (F(1, 2), F(3, 4))) == F(1, 8) + F(3, 8) == F(1, 2)
    # the ring
    assert isclose(along(lambda x, y: (-y, x), lambda t: (cos(2 * pi * t), sin(2 * pi * t))), 2 * pi, rel_tol=1e-6)
    # kilometres and half kilometres
    assert eat((2, F(1, 2)), (6, 2)) == 13 and eat((4, 1), (6, 2)) == 26
    # the questions
    assert eat((-1, 1), (2, 3)) == 1

    def f(x, y):
        return x * x + 3 * y
    assert eat((2 * 2, 3), (1, 1)) == 7 and f(3, 6) - f(2, 5) == 8
    assert isclose(along(eater, lambda t: (t, t * t)), F(1, 5) + F(2, 3), rel_tol=1e-7) and F(1, 5) + F(2, 3) == F(13, 15)
    assert isclose(along(eater, lambda t: (t, t)), F(5, 6), rel_tol=1e-7) and F(1, 3) + F(1, 2) == F(5, 6)
    # what is missing with n bites: each step east times its step north, together 1/n
    for n in (1, 2, 4, 10, 100):
        missing = sum(F(1, n) * (F(i + 1, n)**2 - F(i, n)**2) for i in range(n))
        assert missing == F(1, n)
    print('ok')
