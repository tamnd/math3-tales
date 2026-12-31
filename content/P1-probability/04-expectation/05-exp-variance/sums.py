"""The numbers of P1 4.5: toast and piano, two papers with the mean 10, and fifty umbrellas in two winds."""
from fractions import Fraction as F
from math import comb, log, sqrt
from random import Random

TOAST = {8: F(1, 2), 12: F(1, 2)}
PIANO = {0: F(19, 20), 200: F(1, 20)}
ONE_GUST = {0: F(9, 10), 50: F(1, 10)}
PUFFS = {k: F(comb(50, k) * 9 ** (50 - k), 10 ** 50) for k in range(51)}


def mean(table, g=lambda x: x):
    return sum(g(x) * p for x, p in table.items())


def var(table):
    m = mean(table)
    return mean(table, lambda x: (x - m) ** 2)


def spread(table):
    return sqrt(var(table))


if __name__ == '__main__':
    for t in (TOAST, PIANO, ONE_GUST, PUFFS):
        assert sum(t.values()) == 1
        assert mean(t, lambda x, t=t: x - mean(t)) == 0                          # the plain distances cancel
        assert var(t) == mean(t, lambda x: x * x) - mean(t) ** 2                 # the short way
    assert mean(TOAST) == mean(PIANO) == 10
    coin, two = {1: F(1, 2), -1: F(1, 2)}, {2: F(1, 4), 0: F(1, 2), -2: F(1, 4)}
    assert var(coin) == 1 and var(two) == 2 and mean(coin, abs) == 1 == mean(two, abs)      # variances add, mean distances do not
    assert mean(TOAST, lambda x: (x - 10) ** 3) == 0 < mean(PIANO, lambda x: (x - 10) ** 3)
    assert 50 * (F(1, 10) - F(1, 100)) == F(45, 10)
    assert F(19, 20) * 10 == F(95, 10) == F(1, 20) * 190
    assert mean(TOAST, lambda x: abs(x - 10)) == 2 and mean(PIANO, lambda x: abs(x - 10)) == 19
    assert var(TOAST) == 4 and var(PIANO) == 1900 == F(19, 20) * 100 + F(1, 20) * 36100 and 95 + 1805 == 1900
    assert mean(TOAST, lambda x: x * x) == 104 and mean(PIANO, lambda x: x * x) == 2000
    assert spread(TOAST) == 2 and round(spread(PIANO), 1) == 43.6
    # shift, double, the cousin
    assert var({x + 3: p for x, p in TOAST.items()}) == 4 and var({2 * x: p for x, p in TOAST.items()}) == 16
    assert var({-x: p for x, p in TOAST.items()}) == 4 and mean({x - x: p for x, p in TOAST.items()}) == 0
    # steps of the spread
    assert round(190 / spread(PIANO), 2) == 4.36 and round(-10 / spread(PIANO), 2) == -.23 and (12 - 10) / spread(TOAST) == 1
    assert round(.95 * -.23 + .05 * 4.36, 2) == 0 and abs(.95 * (10 / spread(PIANO)) ** 2 + .05 * (190 / spread(PIANO)) ** 2 - 1) < 1e-12
    # the umbrellas
    assert mean(ONE_GUST) == 5 == mean(PUFFS) and var(ONE_GUST) == 225 and spread(ONE_GUST) == 15
    assert var(PUFFS) == F(45, 10) and round(spread(PUFFS), 1) == 2.1
    assert mean(ONE_GUST, lambda x: x * x) == 250 and mean(PUFFS, lambda x: x * x) == F(295, 10)
    print('3 to 7 broken', round(float(sum(PUFFS[k] for k in range(3, 8))), 3), 'more than 12', float(sum(PUFFS[k] for k in range(13, 51))))
    # the second way for the umbrellas: 20,000 windy evenings with puffs, start number 5
    rng, s, q = Random(5), 0, 0
    for _ in range(20_000):
        k = sum(rng.random() < .1 for _ in range(50))
        s, q = s + k, q + k * k
    assert abs(s / 20_000 - 5) < .06 and abs(q / 20_000 - 29.5) < .6
    # the thickness 2/x^3 from 1 on: mean 2, and each tenfold stretch adds 2 log 10 to the mean of the square
    n = 200_000
    a, b = 0., 0.
    for i in range(n):                           # x = 1/u, u even in 0 to 1, has the chance u^2 to be longer; midpoint sum over u of 2u du
        u = (i + .5) / n
        a += 1 / u * 2 * u / n
        b += (1 / u ** 2 * 2 * u / n) if u >= .001 else 0
    assert abs(a - 2) < 1e-9 and abs(b - 2 * log(1000)) < .01 and round(2 * log(10), 1) == 4.6
    # a flat board and a yes-or-no number
    assert F(60 ** 2, 12) == 300 and F(1, 2) * F(1, 2) == F(1, 4) and F(1, 10) * F(9, 10) == F(9, 100)
    # think about it
    die = {k: F(1, 6) for k in range(1, 7)}
    assert mean(die, lambda x: x * x) == F(91, 6) and var(die) == F(35, 12) and round(spread(die), 2) == 1.71
    assert F(9, 5) * 20 + 32 == 68 and F(9, 5) * 5 == 9
    print('ok')
