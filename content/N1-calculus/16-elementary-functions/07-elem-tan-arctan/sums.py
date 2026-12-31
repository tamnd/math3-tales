"""The numbers of N1 16.7: the payments, the string over the soap, the area and the smaller coins."""
from fractions import Fraction
from math import atan, cos, pi, sin, tan


def arc(x, n):
    """The first n terms of x - x^3/3 + x^5/5 - ... as an exact number."""
    return sum(Fraction((-1)**k, 2 * k + 1) * x**(2 * k + 1) for k in range(n))


def paid(n):
    """What the plumber has after n payments of the long way."""
    return 4 * arc(Fraction(1), n)


def halves(n):
    """The way with 1/2 and 1/3, n terms from each sum."""
    return 4 * (arc(Fraction(1, 2), n) + arc(Fraction(1, 3), n))


def machin(n):
    """The way of Machin, n terms from each sum."""
    return 16 * arc(Fraction(1, 5), n) - 4 * arc(Fraction(1, 239), n)


FIRST = tuple(float(paid(n)) for n in range(1, 31))
ERRORS = {way.__name__: tuple(abs(float(way(n)) - pi) for n in range(1, 7)) for way in (paid, halves, machin)}

if __name__ == '__main__':
    print([(n, round(4 / (2 * n - 1), 4), round(float(paid(n)), 4)) for n in (1, 2, 3, 4, 5, 10, 100, 1000)])
    assert all(abs(float(paid(n)) - pi) <= 4 / (2 * n + 1) for n in range(1, 200))
    # the string: height sin/cos, and its speed
    for x in (0, .5, 1, 1.5):
        print(x, round(tan(x), 4), round(1 + tan(x)**2, 2))
    h = 1e-6
    assert all(abs((tan(x + h) - tan(x - h)) / 2 / h - 1 - tan(x)**2) < 1e-5 for x in (0, .5, 1)) and abs(sin(pi / 4) - cos(pi / 4)) < 1e-12
    # the geometric sum with its rest
    for n in range(1, 8):
        for t in (Fraction(1, 2), Fraction(1), Fraction(9, 10)):
            assert sum((-1)**k * t**(2 * k) for k in range(n)) + (-1)**n * t**(2 * n) / (1 + t * t) == 1 / (1 + t * t)
    # smaller coins
    a, b = Fraction(1, 2), Fraction(1, 3)
    assert (a + b) / (1 - a * b) == 1 and abs(atan(.5) + atan(1 / 3) - pi / 4) < 1e-12
    p = 2 * Fraction(1, 5) / (1 - Fraction(1, 25))
    q = 2 * p / (1 - p * p)
    assert (p, q) == (Fraction(5, 12), Fraction(120, 119)) and (q - 1) / (1 + q) == Fraction(1, 239)
    for n in range(1, 7):
        print(n, round(float(paid(n)), 6), round(float(halves(n)), 6), round(float(machin(n)), 8))
    assert ERRORS['machin'][3] < 1e-6 < ERRORS['machin'][2] and .9e-3 < abs(float(paid(1000)) - pi) < 1.1e-3
    assert round(1 + 3**2) == 10 and round(.6 / .8, 2) == .75
    print(1e6 / 60 / 24 / 365, float(arc(Fraction(1, 2), 3)), atan(.5))
