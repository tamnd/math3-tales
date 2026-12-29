"""The numbers of P1 4.2: the brass band on a wedge, and the lamp in front of the long wall."""
from fractions import Fraction as F
from math import atan, degrees, exp, isclose, log, pi, tan

HALVES = [1, 3, 5, 7, 9, 11]                            # evenings of 36 on which the band stopped in each half hour from six to nine


def chance(a, b):
    """The band stops between a and b hours after six; the thickness is 2t/9."""
    return (F(b) ** 2 - F(a) ** 2) / 9


def stairs(n):
    """The mean if each time is moved to the left end of its slice, and to the right end; n slices."""
    h = F(3, n)
    return sum(k * h * chance(k * h, (k + 1) * h) for k in range(n)), sum((k + 1) * h * chance(k * h, (k + 1) * h) for k in range(n))


def beyond(x):
    """The chance that the spot is further away than x ropes, on either side."""
    return 2 / pi * atan(1 / x)


def share(a, b):
    """What the stretch from a to b ropes adds to the mean distance, both sides together."""
    return log((1 + b * b) / (1 + a * a)) / pi


STRETCHES = [(1, 10), (10, 100), (100, 1000), (1000, 10000)]
BOARDS = {'flat': F(3, 2), 'up': F(2), 'down': F(1)}     # the play: where the three boards balance

if __name__ == '__main__':
    # the book: 36 evenings, by half hours and by hours
    assert sum(HALVES) == 36 and [F(k, 36) for k in HALVES] == [chance(F(k, 2), F(k + 1, 2)) for k in range(6)]
    assert [HALVES[2 * k] + HALVES[2 * k + 1] for k in range(3)] == [4, 12, 20] and chance(0, 3) == 1
    # the mean of 2t/9 on [0, 3] is 2t^3/27 at 3; the slices close in on it
    assert F(2 * 3 ** 3, 27) == 2 and stairs(3) == (F(13, 9), F(22, 9)) and stairs(6) == (F(7, 4) - F(1, 72), F(7, 4) - F(1, 72) + F(1, 2))
    lo, hi = stairs(300)
    assert lo < 2 < hi and hi - lo == F(1, 100)
    # at eight o'clock the pulls agree: integral of (2 - t) 2t/9 on [0, 2] and of (t - 2) 2t/9 on [2, 3]
    def G(t): return (F(2) * t ** 2 - F(2, 3) * t ** 3) / 9
    assert G(2) - G(0) == F(8, 27) and -(G(3) - G(2)) == F(8, 27)
    # the other boards of the play
    assert F(3 ** 2, 2 * 3) == BOARDS['flat'] and 3 - BOARDS['up'] == BOARDS['down']
    # the lamp: the gap beside the wall, and the chances
    assert round(degrees(atan(1 / 10)), 1) == 5.7 and round(degrees(atan(1 / 100)), 2) == .57 and isclose(tan(pi / 4), 1)
    assert [round(1 / beyond(x)) for x in (10, 100, 1000)] == [16, 157, 1571] and isclose(beyond(1), .5)
    assert [round(share(a, b), 2) for a, b in STRETCHES] == [1.25, 1.46, 1.47, 1.47] and round(2 / pi * log(10), 2) == 1.47 and round(share(0, 1), 2) == .22
    assert [round(share(0, 10 ** k), 1) for k in (1, 2, 3)] == [1.5, 2.9, 4.4]
    # five coins are the fair price for a wall of about 2,600 ropes on each side
    assert 2500 < exp(5 * pi / 2) < 2650 and isclose(share(0, 2576), 5, abs_tol=.001)
    # puzzles: a flat board from 2 to 6; the wedge that falls; x^-4 against x^-2
    assert F(2 + 6, 2) == 4 and 3 - F(2) == 1 and F(3, 2) * 1 == F(3, 2)
    print('P1 4.2: all numbers agree')
