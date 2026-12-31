"""The numbers of P1 3.6: the salt boat, whose fee in sacks is the square of its delay in hours."""
from fractions import Fraction
from math import exp, log, sqrt
from random import Random

BAGS = [100, 41, 32, 27]  # fees of 200 salt boats in Oliver's four boxes
NOON = [Fraction(n, 8) for n in (1, 3, 3, 1)]


def F(y):
    """The chance that the fee is at most y sacks."""
    return 0.0 if y <= 0 else min(sqrt(y), 1.0)


def f(y):
    """The density of the fee, for y between 0 and 1."""
    return 1 / (2 * sqrt(y))


def moved(bars, g):
    """The bars of g(X), if X has the bars at 0, 1, 2, ..."""
    out = {}
    for k, p in enumerate(bars):
        out[g(k)] = out.get(g(k), 0) + p
    return dict(sorted(out.items()))


EDGES = [60 * sqrt(k / 4) for k in range(5)]  # delays in minutes with the fees 0, 1/4, 1/2, 3/4, 1


if __name__ == '__main__':
    assert [round(e, 1) for e in EDGES] == [0, 30, 42.4, 52, 60]
    both_sides = [2 * (b - a) for a, b in zip(EDGES, EDGES[1:], strict=False)]
    assert [round(x, 1) for x in both_sides] == [60, 24.9, 19.1, 16.1] and abs(sum(both_sides) - 120) < 1e-9
    share = [x / 120 for x in both_sides]
    assert [round(x, 3) for x in share] == [.5, .207, .159, .134]
    assert all(abs(s - (F((k + 1) / 4) - F(k / 4))) < 1e-12 for k, s in enumerate(share))
    assert sum(BAGS) == 200 and [round(200 * s) for s in share] == BAGS and [200 * s for s in share][0] == 100
    # the thickness of the fee
    assert f(.25) == 1 and f(1) == .5 and f(1 / 16) == 2 and round(f(.01), 9) == 5
    n = 200000
    assert abs(sum(f((i + .5) / n) for i in range(n)) / n - 1) < 2e-3  # the area is 1, although f has no bound near 0
    assert all(abs((F(y + 1e-6) - F(y - 1e-6)) / 2e-6 - f(y)) < 1e-4 for y in (.05, .25, .7))
    # the short piece of fees from 0.25 to 0.26
    assert round(sqrt(.26) - .5, 4) == .0099 and round(F(.26) - F(.25), 4) == .0099
    # the skipper's watch: 2x + 1
    assert Fraction(1, 2) / 2 == Fraction(1, 4) and [2 * x + 1 for x in (-1, 1)] == [-1, 3] and 4 * Fraction(1, 4) == 1
    # the second way: 40000 salt boats from a fixed start
    rng = Random(36)
    delays = [rng.uniform(-1, 1) for _ in range(40000)]
    for y in (.01, .25, .5, .75):
        assert abs(sum(x * x <= y for x in delays) / 40000 - sqrt(y)) < .01
    # the ferryman's mistake at noon: (x - 1)^2
    assert moved(NOON, lambda x: (x - 1) ** 2) == {0: Fraction(3, 8), 1: Fraction(4, 8), 4: Fraction(1, 8)}
    # minus the logarithm of a fair number
    fair = [1 - rng.random() for _ in range(40000)]
    for y in (.5, 1, 2):
        assert abs(sum(-log(u) <= y for u in fair) / 40000 - (1 - exp(-y))) < .01
    assert round(1 - exp(-1), 2) == .63
    # Think about it
    assert [Fraction(k, 4) ** 2 for k in (1, 2, 3)] == [Fraction(1, 16), Fraction(1, 4), Fraction(9, 16)]
    assert all(abs(F(float(Fraction(k, 4) ** 2)) - k / 4) < 1e-12 for k in (1, 2, 3))
    assert abs(sum(abs(x) <= .3 for x in delays) / 40000 - .3) < .01
    print('ok')
