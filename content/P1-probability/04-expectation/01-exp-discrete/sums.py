"""The numbers of P1 4.1: eight windy days on a rod, and the point where it balances."""
from fractions import Fraction as F
from math import isclose

DAYS = [0, 0, 0, 0, 2, 2, 4, 16]                        # coins for umbrellas on the eight windy days of Edmund's book
PRICE = 2                                               # what Edmund took on Monday


def mean(values):
    """By days: each value once, all alike."""
    return F(sum(values), len(values))


def weights(values):
    """The probability mass function that belongs to the list."""
    return {v: F(values.count(v), len(values)) for v in sorted(set(values))}


def expectation(p):
    """By values: the value times its weight."""
    return sum(v * w for v, w in p.items())


def pull(values, m):
    """Pull to the left and pull to the right of the point m, in ring steps."""
    return sum(m - v for v in values if v < m), sum(v - m for v in values if v > m)


# the rounds of the play: three rods, and then a ring that is missing
RODS = [[2, 2, 8], DAYS, [1, 2, 3, 4, 5, 6]]

if __name__ == '__main__':
    p = weights(DAYS)
    assert p == {0: F(1, 2), 2: F(1, 4), 4: F(1, 8), 16: F(1, 8)} and sum(p.values()) == 1
    assert mean(DAYS) == expectation(p) == 3 and 3 not in DAYS
    # Oliver's middle, and the pulls that the tale names
    assert (min(DAYS) + max(DAYS)) / 2 == 8
    assert pull(DAYS, 3) == (14, 14) and pull(DAYS, 8) == (48, 8) and pull(DAYS, 2) == (8, 16)
    # eight days cost 24 coins; at two coins he takes 16
    assert sum(DAYS) == 24 and 8 * PRICE == 16 and 8 * 3 == 24
    # without the day of sixteen the rod balances at 8/7
    assert mean(DAYS[:-1]) == F(8, 7)
    # puzzles: a die; a lottery ticket; one more windy day
    assert mean([1, 2, 3, 4, 5, 6]) == F(7, 2)
    assert expectation({100: F(1, 200), 0: F(199, 200)}) == F(1, 2)
    assert mean(DAYS + [12]) == 4
    # a row of values without a mean: the weights sum to one, the products do not stop
    n = 10 ** 5
    assert sum(F(1, k * (k + 1)) for k in range(1, 200)) == 1 - F(1, 200)
    assert isclose(sum(1 / (k + 1) for k in range(1, n)), 11.09, abs_tol=.01)
    # the play
    assert [mean(r) for r in RODS] == [4, 3, F(7, 2)] and mean([1, 1, 1, 1, 16]) == 4
    print('P1 4.1: all numbers agree')
