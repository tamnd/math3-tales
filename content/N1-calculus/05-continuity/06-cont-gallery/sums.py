"""The numbers of N1 5.6: a pen that obeys each rule, and fractions counted by their denominators."""
from fractions import Fraction as F
from math import ceil, floor, gcd, isqrt, sqrt

HALF_ROOT = sqrt(2) / 2


def fractions(m):
    """All fractions of [0, 1] in lowest terms with a denominator of at most m."""
    return sorted(F(p, q) for q in range(1, m + 1) for p in range(q + 1) if gcd(p, q) == 1)


def rain(x):
    """The height of the rain of points above the fraction x."""
    return F(1, F(x).denominator)


def nearest(m, a=HALF_ROOT):
    return min(fractions(m), key=lambda x: abs(x - a))


def tired(s):
    """The tired wave s hours before noon, with its value 240 at noon."""
    from math import pi, sin
    return 240 + 10 * s * sin(pi / s) if s else 240


if __name__ == '__main__':
    # A window that is a thousandth wide holds a fraction and a multiple of the half root.
    a, b = F(3, 10), F(301, 1000)
    n = 1001
    assert floor(a * n) + 1 < b * n and a < F(floor(a * n) + 1, n) < b
    k = ceil(.3 * 2000 / sqrt(2))
    assert .3 < k * sqrt(2) / 2000 < .301
    # The heights of the rain.
    assert [rain(x) for x in ('1/2', '6/9', '7/10', '0', '1')] == [F(1, 2), F(1, 3), F(1, 10), 1, 1]
    assert [sum(1 for x in fractions(9) if x.denominator == q) for q in (1, 2, 3, 4, 5)] == [2, 1, 2, 2, 4]
    assert [len(fractions(m)) for m in (4, 5, 10, 100)] == [7, 11, 33, 3045]
    # The bet at half the root of 2.
    assert round(HALF_ROOT, 4) == .7071
    assert [nearest(m) for m in (5, 10, 100)] == [F(2, 3), F(7, 10), F(70, 99)]
    assert round(HALF_ROOT - 2 / 3, 4) == .0404 and round(.75 - HALF_ROOT, 4) == .0429 and round(HALF_ROOT - .7, 4) == .0071 and round(5 / 7 - HALF_ROOT, 4) == .0072
    for m, d in ((5, .04), (10, .007), (100, .00003)):
        assert abs(nearest(m) - HALF_ROOT) > d and all(abs(x - HALF_ROOT) >= d for x in fractions(m))
        assert all(rain(x) < F(1, m) for x in fractions(300) if abs(x - HALF_ROOT) < d)
    # Around one half only the point itself is too high.
    assert min(abs(x - F(1, 2)) for x in fractions(5) if x != F(1, 2)) == F(1, 10)
    # The way of the pen on the tired waves grows without end: crests at 2/(2k+1) hours, heights 10 times that.
    assert all(abs(abs(tired(2 / (2 * k + 1)) - 240) - 20 / (2 * k + 1)) < 1e-9 for k in range(1, 60))
    way, k = 0, 0
    while way < 60:
        k += 1
        way += 2 * 20 / (2 * k + 1)
    assert k < 100
    # A machine with six decimals knows only fractions.
    assert F(isqrt(2 * 10 ** 12), 10 ** 6) == F('1.414213')
    print('N1 5.6: all numbers are right')
