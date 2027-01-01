"""The numbers of the workshop of Chapter 10: four bills, grain in a quarter disc, a potato in slices, and the puzzles."""
import random
from fractions import Fraction as F
from math import cos, exp, isclose, log, pi, sin, sqrt

BILLS = (.5, .6, .67, .72)


def low(n):
    """The lower sum of x^2 + y^2 on the floor of 1 by 1 metre with n strips in each direction."""
    return F(sum(i * i + j * j for i in range(n) for j in range(n)), n**4)


def high(n):
    return F(sum(i * i + j * j for i in range(1, n + 1) for j in range(1, n + 1)), n**4)


def falls(bill, most=400):
    """The first number of strips at which the bill no longer lies between the two sums."""
    lo, hi = (lambda n: 2 / 3 - 1 / n + 1 / (3 * n * n)), (lambda n: 2 / 3 + 1 / n + 1 / (3 * n * n))
    return next(n for n in range(1, most) if not lo(n) <= bill <= hi(n))


def grains(n, seed=1):
    r = random.Random(seed)
    return [(r.random(), r.random()) for _ in range(n)]


def hits(spots):
    return sum(x * x + y * y <= 1 for x, y in spots)


def potato(x):
    """The area of the cut at x centimetres from the middle, for a potato that is 8 long, 6 wide and 5 high."""
    return 7.5 * pi * (1 - x * x / 16)


def middle(f, a, b, n=400):
    h = (b - a) / n
    return h * sum(f(a + (k + .5) * h) for k in range(n))


if __name__ == '__main__':
    for n in (1, 2, 4, 6, 15, 20, 24):
        assert isclose(low(n), 2 / 3 - 1 / n + 1 / (3 * n * n), abs_tol=1e-12) and isclose(high(n), 2 / 3 + 1 / n + 1 / (3 * n * n))
    assert [falls(b) for b in BILLS] == [6, 15, 301, 20]
    assert [(round(float(low(n)), 3), round(float(high(n)), 3)) for n in (4, 6, 15, 20, 24)] == [
        (.438, .938), (.509, .843), (.601, .735), (.618, .718), (.626, .709)]
    assert low(4) == F(7, 16) and high(4) == F(15, 16)
    spots = grains(10000)
    found = [hits(spots[:n]) for n in (10, 100, 1000, 10000)]
    assert found == [9, 80, 778, 7854] and [4 * h / n for h, n in zip(found, (10, 100, 1000, 10000), strict=True)] == [3.6, 3.2, 3.112, 3.1416]
    usual = 4 * sqrt(pi / 4 * (1 - pi / 4))
    assert [round(usual / sqrt(n), 3) for n in (10, 100, 1000, 10000)] == [.519, .164, .052, .016] and round(usual, 2) == 1.64
    assert round(usual**2 / .01**2, -3) == 27000
    cuts = [potato(x) for x in range(-3, 4)]
    assert [round(potato(x), 2) for x in range(5)] == [23.56, 22.09, 17.67, 10.31, 0] and round(sum(cuts), 1) == 123.7
    assert isclose(4 / 3 * pi * 4 * 3 * 2.5, 40 * pi) and round(40 * pi, 1) == 125.7
    small, large = 2 * sum(potato(x) for x in (1, 2, 3, 4)), 2 * sum(potato(x) for x in (0, 1, 2, 3))
    assert (round(small, 1), round(large, 1)) == (100.1, 147.3) and isclose((small + large) / 2, sum(cuts))
    assert 8 * 6 * 5 == 240 and isclose(40 * pi / 240, pi / 6) and round(pi / 6, 2) == .52
    assert isclose(middle(potato, -4, 4), 40 * pi, rel_tol=1e-4)
    # the puzzles
    assert 3 * 2 * 400 / 10 == 240
    assert isclose(middle(lambda x: middle(lambda y: x + y, 0, 1, 7), 0, 1, 7), 1)
    assert isclose(middle(lambda x: middle(lambda y: x * y * y, 0, 3), 0, 2), 18, rel_tol=1e-4)
    assert isclose(middle(lambda x: middle(lambda y: min(x, y), 0, 1), 0, 1), 1 / 3, rel_tol=1e-4)
    assert isclose(middle(lambda x: middle(lambda y: cos(y**3), sqrt(x), 1, 100), 0, 1, 1000), sin(1) / 3, rel_tol=1e-4) and round(sin(1) / 3, 3) == .28
    assert F(4 * 1) - F(3, 2) == F(5, 2) and F(5, 2) / 3 == F(5, 6)
    assert isclose(middle(lambda z: 4 * (1 - z * z), 0, 1), 8 / 3, rel_tol=1e-4) and (8 / 2)**2 * 100 == 1600
    a = -log(1 - sqrt(.99))
    assert round(a, 2) == 5.3 and isclose((1 - exp(-a))**2, .99)
    # the next door: a net of squares with the side 1/4 and a net of 4 rings with 12 pieces on the disc of radius 1
    inside = 4 * sum((i + 1)**2 + (j + 1)**2 <= 16 for i in range(4) for j in range(4))
    touched = 4 * sum(i * i + j * j < 16 for i in range(4) for j in range(4))
    assert (inside, touched - inside, 4 * 12) == (32, 28, 48)
    rings = [F((k + 1)**2 - k * k, 16 * 12) for k in range(4)]
    # times pi, that is the area of a piece of each ring
    assert [x / rings[0] for x in rings] == [1, 3, 5, 7]
    print('ok')
