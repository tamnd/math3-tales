"""The numbers of P1 8.7: the weight of a random number of baskets, and three rules for stopping."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, isclose, sqrt

BOOK = (1, 1, 2, 2, 2, 2, 2, 2, 2, 4, 4, 4, 5, 6, 6, 5, 6, 7, 8, 9)      # the baskets of the twenty trees, sand, clay, loam
LIGHT, HEAVY = 17, 23                                                   # a wicker basket and one with iron hoops, both full. A fair coin decides
COUNT = {n: F(k, 20) for n, k in sorted(Counter(BOOK).items())}


def weight(n):
    """The chances of the weight of exactly n baskets."""
    return {LIGHT * n + (HEAVY - LIGHT) * k: F(comb(n, k), 2**n) for k in range(n + 1)}


def mean(chances):
    return sum(x * p for x, p in chances.items())


def var(chances):
    return sum((x - mean(chances)) ** 2 * p for x, p in chances.items())


def mixed():
    """The chances of the weight for a drawn tree."""
    out = Counter()
    for n, p in COUNT.items():
        for s, q in weight(n).items():
            out[s] += p * q
    return dict(sorted(out.items()))


def rule(stop, most=3):
    """All rows of at most `most` baskets, with the chance of each. stop(row, next) tells whether to end before the next basket."""
    out = Counter()
    for coins in product((LIGHT, HEAVY), repeat=most):
        row = ()
        for w in coins:
            if stop(row, w):
                break
            row += (w,)
        out[row] += F(1, 2**most)
    return dict(out)


HONEST = rule(lambda row, _: HEAVY in row)                               # ends after the first heavy basket
PEEK = rule(lambda row, w: w == HEAVY)                                   # ends before the first heavy basket


def of(rows, f):
    return sum(p * f(row) for row, p in rows.items())


if __name__ == '__main__':
    assert len(BOOK) == 20 and sum(BOOK) == 80 and mean(COUNT) == 4 and var(COUNT) == F(11, 2)
    assert [int(20 * p) for p in COUNT.values()] == [2, 7, 3, 2, 3, 1, 1, 1] and list(COUNT) == [1, 2, 4, 5, 6, 7, 8, 9]
    one = weight(1)
    assert mean(one) == 20 and var(one) == 9
    assert mean(weight(4)) == 80 and var(weight(4)) == 36 and max(weight(4)) == 92
    every = mixed()
    assert sum(every.values()) == 1 and mean(every) == 80 and var(every) == 4 * 9 + 400 * F(11, 2) == 2236
    assert isclose(sqrt(2236), 47.29, abs_tol=.01) and isclose(sqrt(2200), 46.90, abs_tol=.01) and max(every) == 207
    # the rule that ends with the first heavy basket
    assert HONEST == {(23,): F(1, 2), (17, 23): F(1, 4), (17, 17, 23): F(1, 8), (17, 17, 17): F(1, 8)}
    assert [sum(r) for r in HONEST] == [51, 57, 40, 23] or sorted(sum(r) for r in HONEST) == [23, 40, 51, 57]
    assert of(HONEST, len) == F(7, 4) and of(HONEST, sum) == 35 == 20 * F(7, 4)
    assert [of(HONEST, lambda r, i=i: int(len(r) >= i)) for i in (1, 2, 3)] == [1, F(1, 2), F(1, 4)]
    assert of(HONEST, lambda r: sum(r) ** 2) - 35**2 == F(683, 4) and 9 * F(7, 4) + 400 * (of(HONEST, lambda r: len(r) ** 2) - F(49, 16)) == F(1163, 4)
    # the rule that looks at the coin first
    assert sorted(PEEK.items()) == [((), F(1, 2)), ((17,), F(1, 4)), ((17, 17), F(1, 8)), ((17, 17, 17), F(1, 8))]
    assert of(PEEK, len) == F(7, 8) and of(PEEK, sum) == F(119, 8) and 20 * F(7, 8) == F(35, 2) and float(F(119, 8)) == 14.875
    # stop when the total is 20 N + 3: the first basket iron, or wicker and then two iron ones
    assert HEAVY == 20 + 3 and LIGHT + 2 * HEAVY == 63 == 3 * 20 + 3 and LIGHT + HEAVY != 2 * 20 + 3
    # an insurer: 100 claims in the mean with the variance 100, each 500 in the mean with the standard deviation 500
    assert isclose(sqrt(100 * 500**2 + 500**2 * 100), 7071, abs_tol=.2)
    # Think about it: a die, then so many dice
    assert F(7, 2) * F(7, 2) == F(49, 4) and F(7, 2) * F(35, 12) + F(49, 4) * F(35, 12) == F(735, 16) and isclose(sqrt(735 / 16), 6.78, abs_tol=.01)
    print('all right', len(every))
