"""The numbers of P1 4.6: flowerpots with the mean 20 and the spread 10, and what these two numbers promise."""
from fractions import Fraction as F
from math import exp, sqrt

MEAN, SPREAD, LINE = 20, 10, 100
WORST = {0: F(4, 5), 100: F(1, 5)}                      # the mean alone: the largest chance of 100
BOTH_WAYS = {-100: F(1, 2), 140: F(1, 2)}               # with gains there is no promise
SHARP = {0: F(1, 8), 20: F(3, 4), 40: F(1, 8)}          # reaches the promise for two spreads
FOUND = {10: F(1, 2), 30: F(1, 2)}                      # the table under the teapot
SLIPS = [0] * 34 + [5] * 22 + [10] * 20 + [20] * 10 + [50] * 2 + [100] * 9 + [120] + [185] * 2


def mean(table, g=lambda x: x):
    return sum(g(x) * p for x, p in table.items())


def var(table):
    return mean(table, lambda x: (x - mean(table)) ** 2)


def chance(table, event):
    return sum(p for x, p in table.items() if event(x))


def markov(m, a):
    return F(m) / a


def chebyshev(k):
    return 1 / F(k) ** 2


def ferry(x):
    """The chance that the ferry of 4.2 is at least x minutes late."""
    return F(60 - x, 60) ** 2


if __name__ == '__main__':
    for t in (WORST, BOTH_WAYS, SHARP, FOUND):
        assert sum(t.values()) == 1 and mean(t) == MEAN
    assert markov(MEAN, LINE) == F(1, 5) == chance(WORST, lambda x: x >= 100) and 100 * MEAN == 2000 == 20 * LINE and 21 * 100 > 2000
    assert var(WORST) == 1600
    assert chance(BOTH_WAYS, lambda x: x >= 100) == F(1, 2)
    # the pile of slips in the picture
    assert len(SLIPS) == 100 and sum(SLIPS) == 2000 and sum(x >= 100 for x in SLIPS) == 12
    # squares of distances
    assert 30 ** 2 == 900 and markov(100, 900) == F(1, 9) == chebyshev(3)
    assert [chebyshev(k) for k in (1, 2, 3, 4, 5, 10)] == [1, F(1, 4), F(1, 9), F(1, 16), F(1, 25), F(1, 100)]
    assert (LINE - MEAN) / SPREAD == 8 and chebyshev(8) == F(1, 64)
    assert var(SHARP) == 100 == var(FOUND) and chance(SHARP, lambda x: abs(x - 20) >= 20) == F(1, 4)
    # the drawer
    assert markov(MEAN, 2000) == F(1, 100) == chebyshev(10) and MEAN + 10 * SPREAD == 120
    # the ferry: mean 20, variance 200
    n = 6000
    m, sq = (sum(((i + .5) * 60 / n) ** r * (60 - (i + .5) * 60 / n) / 1800 * 60 / n for i in range(n)) for r in (1, 2))
    assert abs(m - 20) < 1e-3 and abs(sq - 600) < 1e-2 and round(sqrt(200), 1) == 14.1
    assert ferry(50) == F(1, 36) and round(1 / 36, 3) == .028 and markov(20, 50) == F(2, 5) and F(200, 900) == F(2, 9)
    # think about it
    assert markov(10, 30) == F(1, 3) and chebyshev(2) == F(1, 4) and round(exp(-3), 3) == .05
    assert 1 - chebyshev(3) == F(8, 9) and 100 - 60 == 40 == 2 * 20 and chebyshev(2) == F(1, 4)
    print('ok')
