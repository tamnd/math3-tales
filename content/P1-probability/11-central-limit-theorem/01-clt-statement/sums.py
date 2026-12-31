"""Check of the numbers of the tale "Sand over a Board with Pins"."""
from fractions import Fraction
from itertools import product
from math import comb, erfc, exp, pi, sqrt
from random import Random

ROWS = 12
WAYS = [comb(ROWS, k) for k in range(ROWS + 1)]
FIELDS = (0, 0, 0, 1, 4)                       # the market wheel, five equal fields
WHEEL = [Fraction(FIELDS.count(k), 5) for k in range(5)]
COIN = [Fraction(1, 2), Fraction(1, 2)]
DIE = [Fraction(0)] + [Fraction(1, 6)] * 6
CUSTOMERS, BUNS = 100, 131


def hill(x):
    """The normal curve."""
    return exp(-x * x / 2) / sqrt(2 * pi)


def below(x):
    """The area under the normal curve to the left of x."""
    return erfc(-x / sqrt(2)) / 2


def mean(law):
    return sum(k * p for k, p in enumerate(law))


def spread(law):
    m = mean(law)
    return sqrt(sum((k - m) ** 2 * p for k, p in enumerate(law)))


def total(law, n):
    """The law of the sum of n independent numbers with this law."""
    out, law = [1.0], [float(p) for p in law]
    for _ in range(n):
        new = [0.0] * (len(out) + len(law) - 1)
        for i, a in enumerate(out):
            for j, b in enumerate(law):
                if b:
                    new[i + j] += a * b
        out = new
    return out


def inside(law, n, c):
    """The chance that the sum of n terms is at most c spreads from its middle."""
    m, s = n * mean(law), spread(law) * sqrt(n)
    return sum(p for k, p in enumerate(total(law, n)) if abs(k - m) <= c * s)


if __name__ == '__main__':
    # the small board: 4 rows, all 16 ways
    small = [0] * 5
    for way in product((0, 1), repeat=4):
        small[sum(way)] += 1
    assert small == [1, 4, 6, 4, 1]
    # the large board
    assert WAYS == [1, 12, 66, 220, 495, 792, 924, 792, 495, 220, 66, 12, 1]
    assert sum(WAYS) == 2 ** 12 == 4096
    assert round(4096 / 13) == 315
    assert round(924 / 4096, 3) == .226
    # the wheel
    assert mean(WHEEL) == 1
    assert sum((x - 1) ** 2 for x in FIELDS) == 12 and Fraction(12, 5) == Fraction(24, 10)
    assert round(spread(WHEEL), 2) == 1.55
    assert [round(sqrt(2.4 * n), 2) for n in (1, 25, 100, 400)] == [1.55, 7.75, 15.49, 30.98]
    assert abs(total(WHEEL, 2)[1] - 6 / 25) < 1e-12
    # five turns by all 3125 cases
    five = [0] * 21
    for way in product(FIELDS, repeat=5):
        five[sum(way)] += 1
    assert sum(five) == 3125 and all(abs(a / 3125 - b) < 1e-12 for a, b in zip(five, total(WHEEL, 5), strict=True))
    # 131 buns are two spreads above the middle
    assert abs((BUNS - 100) / sqrt(240) - 2.0) < .002
    exact = sum(total(WHEEL, CUSTOMERS)[BUNS + 1:])
    assert round(1 - below(2), 4) == .0228 and round(1 / (1 - below(2))) == 44
    assert round(exact, 4) == .0242 and round(1 / exact) == 41, exact
    # the shares inside 1, 2 and 3 spreads
    assert [round(below(c) - below(-c), 3) for c in (1, 2, 3)] == [.683, .954, .997]
    assert [round(inside(WHEEL, 100, c), 3) for c in (1, 2, 3)] == [.682, .952, .997]
    assert [round(inside(DIE, 20, c), 3) for c in (1, 2, 3)] == [.672, .958, .997]
    # a second way: turn the wheel with a fixed start
    rng = Random(11)
    trials = 20000
    more = sum(sum(rng.choice(FIELDS) for _ in range(CUSTOMERS)) > BUNS for _ in range(trials)) / trials
    assert abs(more - exact) < 4 * sqrt(exact / trials)
    print('ok')
