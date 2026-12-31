"""The numbers of P1 6.6: a thousand visits, four curves beside them, and evenings that a computer made up. Time is counted in minutes."""
from math import comb, erf, exp, factorial, log, pi, prod, sqrt, tan
from random import Random

MEAN, SD, LATE = 45, 15, 90
RATE, R = 1 / 5, 9
EDGES = (0, 15, 30, 45, 60, 75, 90)
SEED, EVENINGS = 5, 1


def gamma(t):
    """The density of nine waits of five minutes."""
    return RATE * exp(-RATE * t) * (RATE * t) ** (R - 1) / factorial(R - 1)


def nine(t):
    """The chance that nine waits are over by the time t."""
    return 1 - sum(exp(-RATE * t) * (RATE * t) ** k / factorial(k) for k in range(R))


def hill(t):
    return exp(-((t - MEAN) / SD) ** 2 / 2) / (SD * sqrt(2 * pi))


def below(t):
    """The area under the hill to the left of t."""
    return (1 + erf((t - MEAN) / SD / sqrt(2))) / 2


def lamp(t):
    return 1 - exp(-t / MEAN)


HALF = SD * sqrt(3)


def flat(t):
    return min(max((t - MEAN + HALF) / (2 * HALF), 0), 1)


def classes(f):
    """The chances of the seven classes, times 1000. What lies below 0 is put into the first class."""
    at = [0] + [f(e) for e in EDGES[1:]] + [1]
    return [1000 * (b - a) for a, b in zip(at, at[1:], strict=False)]


def back(f, u, a=0., b=1000.):
    """The time t with f(t) = u, by halving."""
    for _ in range(60):
        m = (a + b) / 2
        a, b = (m, b) if f(m) < u else (a, m)
    return a


def visit(r):
    """A made-up visit: nine lamps in a row."""
    return -log(prod(1 - r.random() for _ in range(R))) / RATE


def visits(seed=SEED, n=1000):
    r = Random(seed)
    return [visit(r) for _ in range(n)]


def counts(v):
    return [sum(a <= x < b for x in v) for a, b in zip(EDGES, (*EDGES[1:], 1e9), strict=True)]


def evenings(make, seed=EVENINGS, n=1000, guests=30):
    """How many late guests each of n evenings has."""
    r = Random(seed)
    return [sum(make(r) > LATE for _ in range(guests)) for _ in range(n)]


def from_hill(r):
    return r.gauss(MEAN, SD)


if __name__ == '__main__':
    v = visits()
    assert counts(v) == [6, 137, 393, 306, 121, 30, 7]
    m = sum(v) / 1000
    assert round(m) == 45 and round(sqrt(sum((x - m) ** 2 for x in v) / 1000)) == 15
    assert R / RATE == MEAN and abs(R / RATE ** 2 - SD ** 2) < 1e-9 and 45 / 225 == RATE and 45 * RATE == R
    got = [[round(x) for x in classes(f)] for f in (flat, lamp, below, nine)]
    assert got == [[0, 211, 289, 289, 211, 0, 0], [283, 203, 146, 104, 75, 54, 135], [23, 136, 341, 341, 136, 21, 1], [4, 149, 392, 301, 118, 30, 7]]
    # the flat law with the same mean and the same standard deviation: 45 plus or minus 26
    assert round(HALF) == 26 and round(MEAN - HALF) == 19 and round(MEAN + HALF) == 71
    # the late guests
    p, q = 1 - nine(LATE), 1 - below(LATE)
    assert round(p / q) == 5 and round(100 * (1 - (1 - p) ** 30)) == 19 and round(100 * (1 - (1 - q) ** 30)) == 4
    assert round(1 - .9929 ** 30, 2) == .19 and round(1 - .99865 ** 30, 2) == .04
    assert round(1000 * p, 1) == 7.1 and round(1000 * q, 2) == 1.35 == round(1000 * below(0), 2)
    assert round(10000 * (1 - sum(comb(1000, k) * q ** k * (1 - q) ** (1000 - k) for k in range(7)))) == 5
    # areas by thin boards
    assert abs(sum(gamma(90 + (k + .5) / 10) for k in range(4000)) / 10 - p) < 1e-6
    assert abs(sum(hill(90 + (k + .5) / 10) for k in range(4000)) / 10 - q) < 1e-6
    # reading backwards
    assert [round(-10 * log(1 - u), 1) for u in (.12, .65, .97)] == [1.3, 10.5, 35.1]
    # ten heights at equal distances and the visits that belong to them
    tens = [round(back(nine, u)) for u in (.05, .15, .25, .35, .45, .55, .65, .75, .85, .95)]
    assert tens == [23, 30, 34, 38, 42, 45, 49, 54, 60, 72] and sum(30 <= t <= 60 for t in tens) == 8
    assert abs(back(below, .8413) - 60) < .01 and round(tan(pi * .25), 9) == 1
    # a thousand evenings with 30 guests, from both curves
    a, b = evenings(visit), evenings(from_hill)
    assert [a.count(k) for k in range(4)] == [802, 176, 22, 0] and [b.count(k) for k in range(3)] == [963, 37, 0]
    assert round(sqrt(1000 * .19 * .81)) == 12
    # the inspector: from 8:34 to 21:00
    late = 21 * 60 - (8 * 60 + 34)
    assert late == 746 > 12 * 60 and exp(-late / 5) * sum((late / 5) ** k / factorial(k) for k in range(9)) < 1e-51
    assert late == 12 * 60 + 26 and f'{exp(-late / 5) * sum((late / 5) ** k / factorial(k) for k in range(9)):.52f}' == '0.' + 51 * '0' + '1'
    # think about it
    assert round(-45 * log(1 - .5), 1) == 31.2 and round(1000 * lamp(15)) == 283 and round(1000 * exp(-2)) == 135
