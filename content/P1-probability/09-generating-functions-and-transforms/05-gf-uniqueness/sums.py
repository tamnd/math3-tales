"""The numbers of P1 9.5: two odd dice, their factor cards, two hills, and two laws with equal means of all powers."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import cos, exp, log, pi, sin, sqrt

USUAL = (1, 2, 3, 4, 5, 6)
SMALL = (1, 2, 2, 3, 3, 4)
LARGE = (1, 3, 4, 5, 6, 8)
CARDS = {'s': [0, 1], '1+s': [1, 1], '1+s+s²': [1, 1, 1], '1-s+s²': [1, -1, 1]}


def times(*polys):
    out = [1]
    for p in polys:
        new = [0] * (len(out) + len(p) - 1)
        for i, a in enumerate(out):
            for j, b in enumerate(p):
                new[i + j] += a * b
        out = new
    return out


def poly(die):
    return [die.count(k) for k in range(max(die) + 1)]


def ways(a, b):
    return Counter(x + y for x, y in product(a, b))


def lognormal(x):
    return exp(-log(x) ** 2 / 2) / (x * sqrt(2 * pi))


def wavy(x):
    return lognormal(x) * (1 + sin(2 * pi * log(x)))


if __name__ == '__main__':
    usual = ways(USUAL, USUAL)
    assert [usual[k] for k in range(2, 13)] == [1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1] and ways(SMALL, LARGE) == usual
    a, b, c, d = CARDS.values()
    assert times(a, b, c, d) == poly(USUAL) and times(a, b, c) == poly(SMALL) and times(a, b, c, d, d) == poly(LARGE)
    assert times(b, d) == [1, 0, 0, 1] and times(c, d) == [1, 0, 1, 0, 1]
    # the numbers at s = 10, and the values at s = 1
    assert 1221 * 10111101 == 111111 ** 2 == 12345654321 and 11 * 111 * 91 == 111111 and 11 * 111 == 1221 and 1221 * 91 * 91 == 10111101
    assert 1221 * 91 == 111111 and [sum(p) for p in CARDS.values()] == [1, 2, 3, 1] and 91 == 100 - 10 + 1
    # all shares of the eight cards by trying: only two pairs of dice
    found = set()
    for share in product(range(3), repeat=4):
        one, two = (times(*(p for p, n in zip(CARDS.values(), s, strict=True) for _ in range(n))) for s in (share, [2 - n for n in share]))
        if all(sum(p) == 6 and min(p) >= 0 and p[0] == 0 for p in (one, two)):
            found.add(tuple(sorted((tuple(one), tuple(two)))))
    assert found == {tuple(sorted((tuple(poly(x)), tuple(poly(y))))) for x, y in ((USUAL, USUAL), (SMALL, LARGE))}
    # a second way that needs no factors: try all dice with faces from 1 to 11
    good = []
    for x in combinations_with_replacement(range(1, 12), 6):
        if x[0] == 1 and x[1] > 1:  # the sum 2 has one way, so each die has the face 1 exactly once; the partner comes by division
            rest, p, partner = times(poly(USUAL), poly(USUAL)) + [0] * 12, poly(x), []
            for k in range(1, 12):
                q = rest[k + 1]
                if q < 0:
                    break
                partner += [k] * q
                for i, v in enumerate(p):
                    if v and k + i < len(rest):
                        rest[k + i] -= q * v
            if len(partner) == 6 and ways(x, partner) == usual:
                good.append(tuple(sorted((x, tuple(partner)))))
    assert set(good) == {(USUAL, USUAL), (SMALL, LARGE)}
    # doubles, means
    assert sum(x == y for x, y in product(USUAL, USUAL)) == 6 and sum(x == y for x, y in product(SMALL, LARGE)) == 4
    assert F(sum(SMALL), 6) == F(5, 2) and F(sum(LARGE), 6) == F(9, 2) and F(6 - 4, 36) * 3600 == 200
    # the larger number wins: usual dice against the odd ones
    assert sum(x > y for x, y in product(LARGE, SMALL)) == 26 and sum(x < y for x, y in product(LARGE, SMALL)) == 6
    # with a face 0 there are more pairs
    assert ways([k - 1 for k in SMALL], [k + 1 for k in LARGE]) == usual
    # small riddle: four faces 1 to 4 have the partner dice 1, 2, 2, 3 and 1, 3, 3, 5
    assert ways((1, 2, 3, 4), (1, 2, 3, 4)) == ways((1, 2, 2, 3), (1, 3, 3, 5)) and times([1, 1], [1, 0, 1]) == [1] * 4
    # two hills: the sum by an area, against the hill with variance 2
    for z in (0, 1, 2.5):
        got = sum(exp(-x * x / 2 - (z - x) ** 2 / 2) / (2 * pi) * .01 for x in (i * .01 - 10 for i in range(2001)))
        assert abs(got - exp(-z * z / 4) / sqrt(4 * pi)) < 1e-9
    # equal means of the powers 0 to 4, by thin strips in y = log x
    for j in range(5):
        f, g = (sum(exp((j + 1) * y) * law(exp(y)) * .001 for y in (i * .001 - 12 for i in range(30001))) for law in (lognormal, wavy))
        assert abs(f / exp(j * j / 2) - 1) < 1e-6 and abs(g / f - 1) < 1e-6
    assert round(exp(.5), 2) == 1.65 and round(exp(2), 2) == 7.39 and round(exp(4.5)) == 90 and cos(0) == 1
