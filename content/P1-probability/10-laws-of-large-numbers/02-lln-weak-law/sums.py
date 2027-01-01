"""The numbers of P1 10.2: Arthur's logbook with 10,000 throws, the spread of a share, and a lantern whose light has no mean."""
import random
from fractions import Fraction as F
from itertools import accumulate, product
from math import atan, comb, log, pi, sqrt, tan

START = 1713  # the fixed start of the generator that fills the logbook


def book(start=START, n=10_000):
    """The logbook: 1 for heads and 0 for tails, from a generator with a fixed start."""
    r = random.Random(start)
    return [int(r.random() < .5) for _ in range(n)]


BOOK = book()
HEADS = list(accumulate(BOOK))                               # HEADS[n - 1] is the number of heads in the first n crossings
JETTY = [2 * h - n for n, h in enumerate(HEADS, 1)]           # heads minus tails: the number of the jetty
SHARE = [h / n for n, h in enumerate(HEADS, 1)]
AFTER = [BOOK[i + 3] for i in range(len(BOOK) - 3) if BOOK[i:i + 3] == [1, 1, 1]]  # what follows three heads


def var_one():
    """The mean and the variance of one throw that is written as 1 or 0."""
    m = F(1, 2)
    return m, sum(F(1, 2) * (x - m) ** 2 for x in (0, 1))


def bound(n, d, var=F(1, 4)):
    """The promise of Chebyshev for the mean of n independent numbers."""
    return var / (n * F(d) ** 2)


def far(n, d):
    """The exact chance that the share of heads in n throws is at least d away from 1/2."""
    return F(sum(comb(n, k) for k in range(n + 1) if abs(F(k, n) - F(1, 2)) >= F(d)), 2 ** n)


def lantern(start=5, n=10_000):
    """The running mean of n light spots at tan(angle), with an angle that is uniform between -90 and 90 degrees."""
    r, total, means = random.Random(start), 0., []
    for k in range(1, n + 1):
        total += tan(pi * (r.random() - .5))
        means.append(total / k)
    return means


def ring(d):
    """The chance that a light spot is between d and 2d away from the foot of the lantern."""
    return 2 / pi * (atan(2 * d) - atan(d))


if __name__ == '__main__':
    assert [HEADS[n - 1] for n in (10, 100, 1000, 10_000)] == [5, 59, 502, 5043]
    assert [JETTY[n - 1] for n in (10, 100, 1000, 10_000)] == [0, 18, 4, 86]
    assert max(map(abs, JETTY)) == 163 and len(AFTER) == 1245 and sum(AFTER) == 624 and len(AFTER) - sum(AFTER) == 621
    # the nine heads too many are not paid back, they are thinned
    assert F(59 + 450, 1000) == F(509, 1000) and F(59 + 4950, 10_000) == F(5009, 10_000)
    assert var_one() == (F(1, 2), F(1, 4))
    # the variance of the share, once by the rule and once from all rows of throws
    for n in (1, 2, 5, 8):
        rows = [F(sum(row), n) for row in product((0, 1), repeat=n)]
        assert sum(rows) / len(rows) == F(1, 2) and sum((x - F(1, 2)) ** 2 for x in rows) / len(rows) == F(1, 4 * n)
    for n, count, share in ((100, 5, .05), (10_000, 50, .005), (1_000_000, 500, .0005)):
        assert sqrt(n) / 2 == count and abs(1 / (2 * sqrt(n)) - share) < 1e-15
    assert [bound(n, F(1, 10)) for n in (100, 1000, 10_000)] == [F(1, 4), F(1, 40), F(1, 400)]
    assert [bound(n, F(1, 100)) for n in (100, 1000, 10_000, 1_000_000)] == [25, F(5, 2), F(1, 4), F(1, 400)]
    assert all(far(n, F(1, 10)) <= bound(n, F(1, 10)) for n in (10, 50, 100, 1000)) and round(float(far(100, F(1, 10))), 3) == .057
    assert all(n * d * d == F(1, 4) / F(1, 20) for n, d in ((500, F(1, 10)), (50_000, F(1, 100))))
    # six hundred dice: variance 35/12, distance 1/2
    die = [F(k) for k in range(1, 7)]
    v = sum((x - F(7, 2)) ** 2 for x in die) / 6
    assert v == F(35, 12) and round(float(bound(600, F(1, 2), v)), 3) == .019
    # the lantern
    assert abs(2 / pi * atan(1) - .5) < 1e-12
    assert [round(ring(d), 6) for d in (10, 100, 1000)] == [.031647, .003183, .000318] and [round(d * ring(d), 2) for d in (10, 100, 1000)] == [.32] * 3
    # left and right do not cancel to a number: twice as far on the right as on the left gives log(2)/pi instead of 0
    part = log((1 + 4e12) / (1 + 1e12)) / (2 * pi)
    assert abs(part - log(2) / pi) < 1e-9 and round(part, 2) == .22
    assert JETTY[:12] == [-1, 0, 1, 2, 1, 0, 1, 2, 1, 0, 1, 0]
    r = random.Random(1)
    outside = sum(abs(sum(tan(pi * (r.random() - .5)) for _ in range(50)) / 50) > 1 for _ in range(4000)) / 4000
    assert abs(outside - .5) < .03  # the mean of 50 spots is outside of -1 to 1 as often as one spot
    m = lantern()
    print('lantern', [round(m[k - 1], 2) for k in (10, 100, 1000, 3000, 10_000)], round(min(m), 2), round(max(m), 2))
    print('ok')
