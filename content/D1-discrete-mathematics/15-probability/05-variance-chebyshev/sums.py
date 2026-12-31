"""The sums of D1 15.5: two islands with one mean, bounds, and the mean of many days."""
from fractions import Fraction as F
from itertools import product
from math import comb, sqrt

PELL = {1: F(1, 2), 3: F(1, 2)}
DRAY = {0: F(9, 10), 20: F(1, 10)}
KEYS = (2, 3, 10)
DAYS = (1, 4, 16, 64)


def mean(d):
    return sum(x * p for x, p in d.items())


def variance(d):
    m = mean(d)
    return sum((x - m) ** 2 * p for x, p in d.items())


def total(d, n):
    """The distribution of the sum of n independent days, from all rows of days."""
    out = {}
    for row in product(d.items(), repeat=n):
        s, p = sum(x for x, _ in row), F(1)
        for _, q in row:
            p *= q
        out[s] = out.get(s, 0) + p
    return out


def far(d, k):
    """The chance of k standard deviations or more from the mean."""
    m, v = mean(d), variance(d)
    return sum(p for x, p in d.items() if (x - m) ** 2 >= k * k * v)


TWO = total(PELL, 2)
COPY = {2 * x: p for x, p in PELL.items()}
SPREAD = [6 / sqrt(n) for n in DAYS]

if __name__ == '__main__':
    assert mean(PELL) == mean(DRAY) == 2
    for d in (PELL, DRAY):
        assert sum((x - 2) * p for x, p in d.items()) == 0
        assert variance(d) == mean({x * x: p for x, p in d.items()}) - 4
    assert (variance(PELL), variance(DRAY)) == (1, 36)
    # Markov: all days of 20 or more, and Dray reaches the bound
    assert sum(p for x, p in DRAY.items() if x >= 20) == mean(DRAY) / 20 == F(1, 10)
    # any distribution on 0..30 with two values and mean 2 obeys it
    for lo in range(0, 3):
        for hi in range(3, 41):
            p = F(2 - lo, hi - lo)
            d = {lo: 1 - p, hi: p}
            assert mean(d) == 2 and all(sum(q for x, q in d.items() if x >= t) <= F(2, t) for t in range(1, 41))
            assert variance(d) == 0 or all(far(d, k) <= F(1, k * k) for k in range(1, 12))
    assert far(DRAY, 3) == F(1, 10) <= F(36, 18 ** 2) == F(1, 9)
    assert far(PELL, 2) == 0 and far(PELL, 1) == 1
    # two days
    assert TWO == {2: F(1, 4), 4: F(1, 2), 6: F(1, 4)} and variance(TWO) == 2 and variance(COPY) == 4
    assert round(sqrt(2), 2) == 1.41

    def distance(d):
        return sum(abs(x - mean(d)) * p for x, p in d.items())
    assert distance(PELL) == 1 == distance(TWO) and distance(DRAY) == F(18, 5)
    for n in range(1, 9):
        assert variance(total(DRAY, n)) == 36 * n
        assert variance({F(s, n): p for s, p in total(DRAY, n).items()}) == F(36, n)
    assert SPREAD == [6, 3, 1.5, .75]
    # a hundred days on Dray: from 0.2 to 3.8 means from 1 to 19 wet days
    inside = sum(comb(100, k) * F(1, 10) ** k * F(9, 10) ** (100 - k) for k in range(101) if abs(F(20 * k, 100) - 2) < F(18, 10))
    assert inside >= F(8, 9) and round(float(inside), 3) == .995, float(inside)
    # the keeper
    rain = {1: F(1, 10), 0: F(9, 10)}
    assert variance(rain) == F(9, 100) and round(.3 / sqrt(1000), 4) == .0095 and round(3 * .3 / sqrt(1000), 3) == .028
    # questions
    third = {0: F(3, 4), 8: F(1, 4)}
    assert mean(third) == 2 and variance(third) == 12 and round(sqrt(12), 2) == 3.46
    fifth = {0: F(4, 5), 10: F(1, 5)}
    assert mean(fifth) == 2
    assert .5 / sqrt(100) == .05 and .5 / sqrt(400) == .025
    print('ok')
