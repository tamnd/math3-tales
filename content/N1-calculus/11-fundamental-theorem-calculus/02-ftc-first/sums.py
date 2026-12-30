"""The numbers of tale 11.2: the last water divided by its time, the lowest and the highest flow of a strip, the page that is written again, the corner, and one wrong entry."""
import os
import sys
from fractions import Fraction as F
from math import sqrt

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from archive import amount, area, flow

STEPS = [F(1), F(1, 2), F(1, 10), F(1, 100)]
# the time h after day 2: the lowest flow, the water, the water divided by h, the highest flow
LAST = [(h, flow(2), amount(2 + h) - amount(2), (amount(2 + h) - amount(2)) / h, flow(2 + h)) for h in STEPS]
PAGE = [(x, amount(x), flow(x)) for x in range(5)]


def rate(x, h):
    """The water between x and x + h, divided by h."""
    return (amount(x + h) - amount(x)) / h


if __name__ == '__main__':
    assert [float(q) for *_, q, _ in LAST] == [2.25, 2.125, 2.025, 2.0025]
    assert [float(w) for _, _, w, _, _ in LAST] == [2.25, 1.0625, .2025, .020025]
    assert [float(b) for *_, b in LAST] == [2.5, 2.25, 2.05, 2.005]
    assert all(a <= q <= b for _, a, _, q, b in LAST)
    assert float(rate(2, F(-1, 10))) == 1.975 and amount(2) / 2 == F(3, 2)
    # the whole page: 1 + x/2 + h/4
    assert all(rate(F(x, 4), h) == 1 + F(x, 8) + h / 4 for x in range(12) for h in STEPS if F(x, 4) + h <= 4)
    assert PAGE == [(0, 0, 1), (1, F(5, 4), F(3, 2)), (2, 3, 2), (3, F(21, 4), F(5, 2)), (4, 8, 3)]
    # the bet: the flow differs from 2 by less than 0.01 within 0.02 day, which is 28.8 minutes
    assert flow(2 + F(1, 50)) - 2 == F(1, 100) and F(1, 50) * 24 * 60 == F(144, 5)
    # the corner at day 8
    assert float(rate(8, F(-1, 100))) == 1.0025 and rate(8, F(1, 100)) == -1
    # a function without a formula for its area
    wild = lambda t: sqrt(1 + t**4)
    assert abs(area(wild, 1, 1.001) / .001 - sqrt(2)) < 1e-3 and 1.41 < sqrt(2) < 1.42
    # question 1: F'(x) = x(4 - x), highest at 4 with 32/3
    assert abs(area(lambda t: t * (4 - t), 0, 4) - 32 / 3) < 1e-4
    # question 2: the end x^2 for the flow 1 + t/2: x^2 + x^4/4
    assert all(amount(F(x, 10) ** 2) == F(x, 10) ** 2 + F(x, 10) ** 4 / 4 for x in range(20))
    assert abs(float(amount(F(10001, 10000) ** 2) - amount(1)) * 10000 - 3) < 1e-3
    print('ok')
