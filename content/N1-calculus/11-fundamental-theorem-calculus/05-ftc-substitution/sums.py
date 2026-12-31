"""The numbers of tale 11.5: the clock that the river drives, the water of one afternoon by two clocks, the clock inside a formula, the clock that runs back."""
import os
import sys
from fractions import Fraction as F
from math import sqrt

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from archive import area


def wall(t):
    """The time on the wall clock when the watch shows t hours after noon."""
    return t * t


def rate(u):
    """Ten thousand cubic metres for one hour of the wall clock."""
    return 1 + u


def page(u):
    """The page of How Much, by the wall clock."""
    return u + u * u / 2


HALVES = [F(k, 2) for k in range(5)]
PIECES = [(a, b, wall(b) - wall(a), rate((wall(a) + wall(b)) / 2)) for a, b in zip(HALVES, HALVES[1:], strict=False)]
HOURS = [60 * (sqrt(k + 1) - sqrt(k)) for k in range(4)]

if __name__ == '__main__':
    print([round(x, 1) for x in HOURS])
    assert [round(x) for x in HOURS] == [60, 25, 19, 16] and round(sqrt(3), 3) == 1.732 and round(2 - sqrt(3), 3) == .268
    print([(float(w), float(r), round(float(w * r), 3)) for _, _, w, r in PIECES])
    assert [w for _, _, w, _ in PIECES] == [F(1, 4), F(3, 4), F(5, 4), F(7, 4)] and sum(w * r for _, _, w, r in PIECES) == 12
    for a, b, w, r in PIECES:
        assert w * r == page(wall(b)) - page(wall(a))
    assert page(F(4)) - page(F(0)) == 12
    assert abs(area(lambda t: rate(wall(t)) * 2 * t, 0, 2) - 12) < 1e-4
    assert abs(area(lambda t: rate(wall(t)), 0, 2) - 14 / 3) < 1e-5 and round(14 / 3, 2) == 4.67
    assert page(F(16)) == 144
    # the step of the wall clock in a short time h
    t, h = F(3, 2), F(1, 10)
    assert wall(t + h) - wall(t) == (2 * t + h) * h == F(31, 100)
    # the clock inside t sqrt(1 + t^2)
    exact = (5 * sqrt(5) - 1) / 3
    four = sum(.5 * x * sqrt(1 + x * x) for x in (.25, .75, 1.25, 1.75))
    print(round(exact, 3), round(four, 2))
    assert abs(area(lambda t: t * sqrt(1 + t * t), 0, 2) - exact) < 1e-5 and abs(area(sqrt, 1, 5) / 2 - exact) < 1e-5
    assert round(exact, 3) == 3.393 and round(four, 2) == 3.36
    # from eleven o'clock: the clock runs back from 1 to 0 and then on to 4
    assert page(F(0)) - page(F(1)) == F(-3, 2) and page(F(4)) - page(F(1)) == F(21, 2)
    assert abs(area(lambda t: rate(wall(t)) * 2 * t, -1, 2) - 10.5) < 1e-4
    # the clock 1/t on 1/(1 + x^2): the formula gives the negative of the integral
    for t in (F(1, 3), F(-2, 5), F(7, 8)):
        assert 1 / (1 + (1 / t)**2) * (-1 / t**2) == -1 / (1 + t * t)
    assert area(lambda x: 1 / (1 + x * x), -1, 1) > 1.5
    # the questions
    assert abs(area(lambda x: x**2 * (1 + x**3)**4, 0, 1) - 31 / 15) < 1e-5
    assert abs(area(lambda x: (2 * x + 1)**5, 0, 1) - 182 / 3) < 1e-3 and F(3**6 - 1, 12) == F(182, 3)
    assert abs(area(lambda x: x**3 * (4 + x * x)**7, -2, 2)) < 1e-3
    print('ok')
