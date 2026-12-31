"""The numbers of P1 6.2: lamps that go out by accident only. Time is counted in months, the mean is 10 months."""
from fractions import Fraction as F
from math import exp, log, sqrt
from random import Random

MEAN, STAIRS = 10, 5


def lit(t, rate=1 / MEAN):
    """The share of the lamps that still burn after the time t."""
    return exp(-rate * t)


def asked(per_month, months=12):
    """The share that is left after some months if one asks so many times in a month, each time with the chance 1/10 divided by this number."""
    return (1 - F(1, 10 * per_month)) ** (per_month * months)


def candle(age, more, a=8, b=12):
    """The chance that a candle of this age burns for some hours more. Its whole life is uniform from a to b hours."""
    left = lambda t: min(F(1), max(F(0), F(b - t, b - a)))
    return left(age + more) / left(age)


QUESTIONS = [(1, asked(1)), (2, asked(2)), (30, asked(30))]
TABLE = [(t, round(1000 * lit(t))) for t in (0, 3, 10, 12, 20, 30)]
HALF = MEAN * log(2)

if __name__ == '__main__':
    assert [round(1000 * float(s)) for _, s in QUESTIONS] == [282, 292, 301] and round(1000 * lit(12)) == 301
    assert [round(1000 * .9 ** k) for k in (1, 2, 3)] == [900, 810, 729]
    assert TABLE == [(0, 1000), (3, 741), (10, 368), (12, 301), (20, 135), (30, 50)]
    assert round(HALF, 1) == 6.9 and round(log(2), 2) == .69
    assert round(1000 * lit(7)) == 497
    assert round(1000 * (1 - lit(1))) == 95
    # the memory: a year old lamps and new lamps after six months
    assert round(1000 * lit(6)) == 549 and round(1000 * lit(18)) == 165 and round(165 / 301, 2) == .55 == round(lit(6), 2)
    for s in (1, 6, 12, 40):
        assert abs(lit(s + 6) / lit(s) - lit(6)) < 1e-12
    # the mean is the area under the curve of the lamps that still burn, with thin boards
    area = sum(lit((k + .5) / 100) for k in range(40000)) / 100
    assert abs(area - 10) < .001
    second = sum(2 * (k + .5) / 100 * lit((k + .5) / 100) for k in range(40000)) / 100
    assert abs(sqrt(second - area ** 2) - 10) < .01
    # those that reach a year live 22 months on average, a second way: a simulation with a fixed start
    r = Random(1)
    lives = [r.expovariate(.1) for _ in range(200000)]
    old = [x for x in lives if x > 12]
    assert abs(sum(old) / len(old) - 22) < .1 and abs(sum(lives) / len(lives) - 10) < .1
    # only the exponential law: half a month, three months and a half
    q = lit(1)
    assert abs(lit(.5) ** 2 - q) < 1e-12 and abs(lit(3.5) - sqrt(q) ** 7) < 1e-12
    # the candle
    assert [candle(a, 2) for a in (0, 6, 8, 9)] == [1, 1, F(1, 2), F(1, 3)] and round(1000 * lit(2)) == 819
    # two lamps
    assert abs(1 / (.1 + .2) - 10 / 3) < 1e-12 and round(1000 * lit(3) * lit(3, .2)) == 407 and round(lit(3, .2), 3) == .549
    first = [min(r.expovariate(.1), r.expovariate(.2)) for _ in range(100000)]
    assert abs(sum(first) / len(first) - 10 / 3) < .05
    # think about it
    assert round(5700 * 2) == 11400 and round(1000 * lit(24)) == 91 and round(1000 * .301 * .301) == 91
