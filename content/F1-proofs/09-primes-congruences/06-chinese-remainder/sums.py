"""The numbers of tale 9.6: rows of 3, 5 and 7, the tables with 15 and with 24 boxes, and the three numbers 70, 21 and 15."""
from itertools import product
from math import gcd, lcm

BEDS, TROOP = 105, 23


def fits(rest, limit):
    """All numbers below the limit with the remainders of `rest`, a list of pairs (n, remainder)."""
    return [x for x in range(limit) if all(x % n == r for n, r in rest)]


if __name__ == '__main__':
    assert BEDS == 3 * 5 * 7 and [TROOP % n for n in (3, 5, 7)] == [2, 3, 2]
    assert fits([(3, 2)], 20) == [2, 5, 8, 11, 14, 17] and fits([(5, 3)], 20) == [3, 8, 13, 18]
    assert all(len(fits([(3, a), (5, b)], 15)) == 1 for a in range(3) for b in range(5))
    assert fits([(3, 2), (5, 3)], 105) == [8, 23, 38, 53, 68, 83, 98] and [x % 7 for x in (8, 23, 38, 53, 68, 83, 98)] == [1, 2, 3, 4, 5, 6, 0]
    assert fits([(3, 2), (5, 3), (7, 2)], 300) == [23, 128, 233]
    assert all(len(fits([(3, a), (5, b), (7, c)], 105)) == 1 for a, b, c in product(range(3), range(5), range(7)))
    assert [[x % n for n in (3, 5, 7)] for x in (70, 21, 15)] == [[1, 0, 0], [0, 1, 0], [0, 0, 1]] and 35 % 3 == 2 and 21 == 3 * 7 and 15 == 3 * 5
    assert 2 * 70 == 140 and 3 * 21 == 63 and 2 * 15 == 30 and 140 + 63 + 30 == 233 == 2 * 105 + 23
    # four and six
    assert fits([(4, 1), (6, 2)], 1000) == [] and fits([(4, 1), (6, 1)], 24) == [1, 13] and lcm(4, 6) == 12
    assert sum(1 for a in range(4) for b in range(6) if fits([(4, a), (6, b)], 24)) == 12
    # the secret and think about it
    assert fits([(4, 1), (5, 2)], 20) == [17] and fits([(2, 1), (3, 1), (4, 1), (5, 1), (6, 1), (7, 0)], 420) == [301]
    assert lcm(2, 3, 4, 5, 6) == 60 and 301 == 43 * 7 and 301 == 5 * 60 + 1
    units = [a for a in range(15) if gcd(a, 15) == 1]
    assert units == [1, 2, 4, 7, 8, 11, 13, 14] and len(units) == 2 * 4
    assert 5 * 2 - 3 * 3 == 1 and (2 * 10 + 3 * 6) == 38 and 38 % 15 == 8 and [10 % 3, 10 % 5, 6 % 3, 6 % 5] == [1, 0, 0, 1]
    print('ok')
