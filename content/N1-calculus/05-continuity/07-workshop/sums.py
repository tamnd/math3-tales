"""The numbers of the workshop of N1 5: three sheets before noon, a paper cone, a ruler above the rain, and the puzzles."""
from fractions import Fraction as F
from math import gcd, pi, sin, sqrt

SHEETS = (lambda s: 240 + 10 * s * sin(pi / s), lambda s: 240 - 4 * s + s * s, lambda s: 240 + 10 * sin(pi / s))
WINDOWS = (1, .5, .2, .1, .01)
CLOSE = (20, 5, 1)


def worst(sheet, window):
    """The instant of the window where the sheet is farthest from 240."""
    if sheet == 1:
        return window
    # The crests lie near the odd multiples of a half, and the edge of the window counts too.
    k = int(1 / window)
    times = [1 / u for j in range(2000 * 3) if (u := 1 / window + j / 2000) >= 1 / window]
    return max([*times, *(2 / (2 * m + 1) for m in range(k, k + 4) if 2 / (2 * m + 1) <= window)], key=lambda s: abs(SHEETS[sheet](s) - 240))


def best(sheet, close):
    """The largest window of the buttons that wins, or None."""
    return next((w for w in WINDOWS if abs(SHEETS[sheet](worst(sheet, w)) - 240) < close), None)


def cone(ml):
    """The level in cm in a cone from a circle folded twice: it is as deep as the root of 3 times its radius."""
    return (9 * ml / pi) ** (1 / 3)


def fractions(m):
    return sorted(F(p, q) for q in range(1, m + 1) for p in range(q + 1) if gcd(p, q) == 1)


if __name__ == '__main__':
    assert [[best(k, c) for c in CLOSE] for k in range(3)] == [[1, .5, .1], [1, 1, .2], [1, None, None]]
    # The paper cone: a half circle rolled up has half the radius, so its height is sqrt(1 - 1/4) of the side.
    assert abs(pi * (1 / sqrt(3)) ** 2 / 3 - pi / 9) < 1e-12
    assert [round(cone(5 * n), 1) for n in (1, 2, 3, 8)] == [2.4, 3.1, 3.5, 4.9]
    assert [round(cone(5 * n) - cone(5 * n - 5), 1) for n in (1, 2, 3, 8)] == [2.4, .6, .4, .2]
    assert all(abs(cone(5 * n) - 2.43 * n ** (1 / 3)) < .01 for n in range(1, 15))
    assert (round(cone(5), 2), round(cone(10), 2), round(cone(10) - cone(5), 2)) == (2.43, 3.06, .63)
    assert round(cone(.05), 1) == .5 and cone(6 * .05) < 1 < cone(7.1 * .05)
    assert .99 < cone(14 * 5) - cone(8 * 5) < 1 < cone(15 * 5) - cone(8 * 5)
    assert cone(.01 * .05) > .1
    # The ruler above the rain, on a strip of 10 cm.
    a = sqrt(2) / 2
    assert round(sqrt(50), 2) == 7.07
    for q, count, near, mm in ((3, 5, F(2, 3), 4.0), (5, 11, F(2, 3), 4.0), (7, 19, F(5, 7), .7)):
        drops = fractions(q)
        assert len(drops) == count and min(drops, key=lambda x: abs(x - a)) == near and round(100 * abs(near - a), 1) == mm
    assert [round(10 / q, 1) for q in range(1, 8)] == [10, 5, 3.3, 2.5, 2, 1.7, 1.4]
    # Around one half no other drop reaches 4 cm.
    assert max(F(10, x.denominator) for x in fractions(60) if x != F(1, 2) and 0 < x < 1) == F(10, 3) < 4
    # Puzzles.
    f = F(1, 1000)
    assert (f * f + 5 * f) / f - 5 == f
    assert abs((sqrt(9.0001) - 3) / .0001 - 1 / 6) < 1e-5
    assert 2 ** 2 + 2 == 3 * 2
    assert 14 * 7 < 100 < 15 * 7
    six = fractions(6)
    assert len(six) == 13 and min(abs(x - F(1, 3)) for x in six if x != F(1, 3)) == F(1, 15) == F(2, 5) - F(1, 3)
    assert 1 - F(1, 1) == 0 and (1.5 ** 2, F(7, 5) ** 2, F(17, 12) ** 2 > 2) == (2.25, F(49, 25), True)
    print('N1 5.7: all numbers are right')
