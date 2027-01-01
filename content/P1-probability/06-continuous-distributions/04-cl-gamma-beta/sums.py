"""The numbers of P1 6.4: guests that come one every six minutes on average, and nine guests on one day. Time is counted in minutes."""
from fractions import Fraction as F
from itertools import product
from math import comb, exp, factorial, sqrt
from random import Random

GAP, FIVE = 6, 5
SEED = 4


def few(t, r=FIVE):
    """The parts of the chance that fewer than r guests have come by the time t: 0, 1, ... r - 1 guests."""
    m = t / GAP
    return [exp(-m) * m ** k / factorial(k) for k in range(r)]


def later(t, r=FIVE):
    """The chance that the guest number r comes after the time t."""
    return sum(few(t, r))


def gamma(t, r=FIVE, rate=1 / GAP):
    """The density of the wait for the guest number r."""
    return rate * exp(-rate * t) * (rate * t) ** (r - 1) / factorial(r - 1)


def beta(x, a, b):
    """The density of the beta law for whole numbers a and b."""
    return factorial(a + b - 1) // (factorial(a - 1) * factorial(b - 1)) * x ** (a - 1) * (1 - x) ** (b - 1)


def at_least(k, n, x):
    """The chance that at least k of n guests have come when the share x of the day is over."""
    return sum(comb(n, j) * x ** j * (1 - x) ** (n - j) for j in range(k, n + 1))


if __name__ == '__main__':
    # half an hour: fewer than five guests
    assert [round(1000 * x) for x in few(30)] == [7, 34, 84, 140, 175] and round(.007 + .034 + .084 + .140 + .175, 3) == .44 == round(later(30), 2)
    assert [round(1000 * later(t)) for t in (0, 12, 24, 30, 42, 48, 60)] == [1000, 947, 629, 440, 173, 100, 29]
    # the density: the difference of the chances in a thin slice, the area, the peak
    for t in (6, 24, 50):
        assert abs((later(t) - later(t + .001)) / .001 - gamma(t)) < 1e-5
    area = sum(gamma((k + .5) / 10) for k in range(4000)) / 10
    mean = sum((k + .5) / 10 * gamma((k + .5) / 10) for k in range(4000)) / 10
    var = sum(((k + .5) / 10 - 30) ** 2 * gamma((k + .5) / 10) for k in range(4000)) / 10
    assert abs(area - 1) < 1e-6 and abs(mean - 30) < 1e-3 and abs(var - 180) < .01 and round(sqrt(180), 1) == 13.4
    assert max(range(1, 100), key=gamma) == 24 and round(gamma(24), 4) == .0326
    # a second way: add five waits, with a fixed start
    r = Random(SEED)
    sums = [sum(r.expovariate(1 / GAP) for _ in range(FIVE)) for _ in range(100000)]
    assert abs(sum(x > 30 for x in sums) / 100000 - later(30)) < .005 and abs(sum(sums) / 100000 - 30) < .15
    # the memory of the chairs
    assert round(1 - later(42) / later(30), 2) == .61 and round(1 - later(12), 2) == .05 and round(1 - exp(-2), 2) == .86
    assert round(1000 * later(42)) == 173 and round(1 - .173 / .440, 2) == .61
    # nine guests between eight and four o'clock: hour by hour
    done = [at_least(5, 9, F(h, 8)) for h in range(9)]
    assert [round(1000 * float(b - a)) for a, b in zip(done, done[1:], strict=False)] == [2, 46, 168, 283, 283, 168, 46, 2]
    assert round(100 * float(1 - done[5] + done[3])) == 43
    assert done[4] == F(1, 2) and 9 * comb(8, 4) == 630 == factorial(9) // (24 * 24)
    whole = lambda a, b: sum(F(comb(b - 1, j) * (-1) ** j, a + j) for j in range(b))
    assert whole(5, 5) == F(1, 630) and whole(5, 5) * 630 == 1
    assert sum(comb(8, k) for k in range(9)) == 256 and beta(.5, 5, 5) * 256 == 630 and round(630 / 256, 2) == 2.46
    # a second way, in small: three guests on a day of five hours, all cases
    cases = list(product(range(5), repeat=3))
    assert sum(sorted(c)[1] < 2 for c in cases) == at_least(2, 3, F(2, 5)) * 125
    # means a / (a + b)
    for a, b in ((1, 9), (5, 5), (9, 1), (2, 1)):
        m = factorial(a + b - 1) // (factorial(a - 1) * factorial(b - 1)) * whole(a + 1, b)
        assert m == F(a, a + b)
    # the share with the density 2x: a triangle up to one half
    assert beta(.5, 2, 1) == 1 and F(1, 2) * F(1, 2) * 1 == F(1, 4) and 1 - F(1, 4) == F(3, 4)
    # the peak: in a short step the gain 4 / t against the loss 1 / 6
    assert F(4, 12) > F(1, 6) > F(4, 48) and F(4, 24) == F(1, 6)
    assert 480 / 10 == 48 and F(1, 10) * 480 == 48
    # think about it
    assert round(later(6, 2), 2) == .74 and 10 * GAP == 60 and round(sqrt(10) * GAP) == 19 and round(at_least(1, 9, .25), 2) == .92
