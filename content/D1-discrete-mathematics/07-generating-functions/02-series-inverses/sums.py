"""The numbers of D1 7.2: the line of ones, inverses peg by peg, running totals and shirts of k colours."""
from fractions import Fraction
from itertools import combinations, product
from math import comb

SIZE = 12
ONES = [1] * SIZE
PAVER = [1, -1, -1]
WATER = [3, 1, 4, 1, 5]


def times(a, b, size=SIZE):
    a, b = a + [0] * size, b + [0] * size
    return [sum(a[k] * b[n - k] for k in range(n + 1)) for n in range(size)]


def inverse(a, size=SIZE):
    """Peg by peg: a_0 b_n = -(a_1 b_(n-1) + ... + a_n b_0)."""
    if not a[0]:
        raise ZeroDivisionError('the card on peg 0 is 0')
    a, b = a + [0] * size, [Fraction(1) / a[0]]
    for n in range(1, size):
        b.append(-sum(a[k] * b[n - k] for k in range(1, n + 1)) / a[0])
    return b


UNIT = [1] + [0] * (SIZE - 1)
FIB = [int(b) for b in inverse(PAVER)]
DOUBLE = [int(b) for b in inverse([1, -2])]
CHANGE = [int(b) for b in inverse([1, 1])]
SECOND = [int(b) for b in inverse([1, 0, -1])]
TOTALS = times(WATER, [1] * 5, 5)
TWO, THREE = times(ONES, ONES), times(times(ONES, ONES), ONES)
PATTERNS = list(combinations(range(5), 2))        # the places of the two sticks among five places


if __name__ == '__main__':
    assert times([1, -1], ONES) == UNIT and inverse([1, -1]) == ONES
    assert FIB[:8] == [1, 1, 2, 3, 5, 8, 13, 21] and times(PAVER, FIB) == UNIT
    assert DOUBLE[:5] == [1, 2, 4, 8, 16] and CHANGE[:4] == [1, -1, 1, -1] and SECOND[:5] == [1, 0, 1, 0, 1]
    assert inverse([2, -1])[:3] == [Fraction(1, 2), Fraction(1, 4), Fraction(1, 8)]
    # each b on peg 0 of x times B gives 0
    assert all(times([0, 1], [b, 5, 7])[0] == 0 for b in range(-5, 6))
    assert TOTALS == [3, 4, 8, 9, 14] and times([1, -1], TOTALS, 5) == WATER
    assert TWO[:4] == [1, 2, 3, 4] and THREE[:4] == [1, 3, 6, 10]
    for k in range(1, 5):
        line = UNIT
        for _ in range(k):
            line = times(line, ONES)
        for n in range(6):
            assert line[n] == comb(n + k - 1, k - 1) == sum(sum(c) == n for c in product(range(n + 1), repeat=k))
    assert len(PATTERNS) == 10 == THREE[3]
    # Think about it
    assert inverse([1, -3])[:4] == [1, 3, 9, 27]
    assert times([1, 1], inverse([1, -1]))[:4] == [1, 2, 2, 2]
    print('ok')
