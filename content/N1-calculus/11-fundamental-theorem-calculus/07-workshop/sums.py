"""The numbers of the workshop of N1 Chapter 11: four pages of each book and which belong together, the jug under the tap, squares under 1/x, the puzzles."""
import os
import sys
from fractions import Fraction as F
from math import asinh, ceil, floor, log, sqrt

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from archive import area

# How Fast, days 0 to 4. The fourth one jumps at day 2: it has 3 before and -1 from then on.
FAST = [lambda x: 2, lambda x: 4 - x, lambda x: 4 - 2 * x, lambda x: 3 if x < 2 else -1]
# How Much: the amount, and its slope (None at a corner)
MUCH = {'A': (lambda x: 4 * x - x * x, lambda x: 4 - 2 * x), 'B': (lambda x: 1 + 2 * x, lambda x: 2),
        'C': (lambda x: 3 * x if x <= 2 else 8 - x, lambda x: None if x == 2 else 3 if x < 2 else -1), 'D': (lambda x: 4 * x - x * x / 2, lambda x: 4 - x)}
FITS = {0: 'B', 1: 'D', 2: 'A', 3: 'C'}
JUG = [0, 100, 250, 450, 700]


def first(i, name):
    """The first day on which the page name does not climb as fast as the flow i, or None."""
    return next((d for d in range(5) if MUCH[name][1](d) not in (None, FAST[i](d))), None)


def squares(a, b, unit=10):
    """Squares wholly under 1/x from a to b, and squares that are touched, with unit squares on a length of 1."""
    full = sum(floor(F(unit * unit, k + 1)) for k in range(a * unit, b * unit))
    return full, sum(ceil(F(unit * unit, k)) for k in range(a * unit, b * unit))


if __name__ == '__main__':
    print({n: [f(F(d)) for d in range(5)] for n, (f, _) in MUCH.items()})
    print([[first(i, n) for n in 'ABCD'] for i in range(4)])
    assert [[first(i, n) for n in 'ABCD'] for i in range(4)] == [[0, None, 0, 0], [1, 0, 0, None], [None, 0, 0, 1], [0, 0, None, 0]]
    for i, n in FITS.items():
        for d in range(5):
            assert abs(area(FAST[i], 0, d, 1200) - (MUCH[n][0](d) - MUCH[n][0](0))) < 1e-6
    # the jug: 5 seconds between two looks
    steps = [b - a for a, b in zip(JUG, JUG[1:], strict=False)]
    assert steps == [100, 150, 200, 250] and [s / 5 for s in steps] == [20, 30, 40, 50] and sum(steps) == 700
    assert 20 / 5 == 4 and 20 / 1 == 20 and 20 / 20 == 1
    # the curve through the readings: the flow 15 + 2t grows evenly
    assert [15 * t + t * t for t in range(0, 21, 5)] == JUG
    # the squares
    assert squares(1, 2) == (63, 77) and squares(2, 4) == (58, 79) and round(100 * log(2)) == 69
    count = 0
    for k in range(10, 28):
        count += (floor(F(100, k + 1)) + ceil(F(100, k))) / 2
        if k in (26, 27):
            print((k + 1) / 10, count)
            assert (count < 100) == (k == 26)
    # the puzzles
    assert area(lambda t: 3 + 2 * t, 0, 5) == 40 or abs(area(lambda t: 3 + 2 * t, 0, 5) - 40) < 1e-6
    h = 1e-5
    up = area(lambda t: sqrt(1 + t**4), 1, (1 + h)**2, 2000) / h
    assert abs(up - 2 * sqrt(2)) < 1e-3
    assert abs(area(lambda x: x * (1 - x)**20, 0, 1) - 1 / 462) < 1e-6
    assert abs(area(lambda x: x**3 * (1 + x**4)**2, 0, 1) - 7 / 12) < 1e-5
    assert round(3 * .693 + 2 * 1.099, 3) == 4.277 and 72 == 2**3 * 3**2 and round(log(72), 3) == 4.277
    assert 28 * log(2) < 20 < 29 * log(2) and 28 * .693 < 20 < 29 * .693
    # the next door: by parts with v = x the new integral has the height x^2 / sqrt(1 + x^2)
    assert abs(area(lambda x: sqrt(1 + x * x) + x * x / sqrt(1 + x * x), 0, 2) - 2 * sqrt(5)) < 1e-5
    exact = (2 * sqrt(5) + asinh(2)) / 2
    low = sum(.5 * sqrt(1 + (k / 2)**2) for k in range(4))
    high = low + .5 * (sqrt(5) - 1)
    print(round(low, 3), round(high, 3), round(exact, 3))
    assert round(low, 2) == 2.67 and round(high, 2) == 3.29 and abs(area(lambda x: sqrt(1 + x * x), 0, 2) - exact) < 1e-5 and round(exact, 3) == 2.958
    print('ok')
