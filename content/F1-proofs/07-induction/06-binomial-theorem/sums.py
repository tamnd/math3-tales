"""The numbers of tale 7.6. The names are for figs.py; run this file to test all of them."""
from itertools import combinations, permutations, product
from math import comb, factorial


def next_row(row):
    """Each stone gets the sum of its two neighbours in the row above; outside the triangle there are 0 ways."""
    return [a + b for a, b in zip([0] + row, row + [0], strict=True)]


ROWS = [[1]]
while len(ROWS) < 11:
    ROWS.append(next_row(ROWS[-1]))
WAYS = [''.join(w) for w in product('LR', repeat=4)]


def power(n, a, b):
    """(a + b) to the n, one word of a and b after the other."""
    total = 0
    for word in product((a, b), repeat=n):
        part = 1
        for x in word:
            part *= x
        total += part
    return total


if __name__ == '__main__':
    assert ROWS[4] == [1, 4, 6, 4, 1] == [sum(w.count('R') == k for w in WAYS) for k in range(5)]
    assert ROWS[5] == [1, 5, 10, 10, 5, 1] and ROWS[3] == [1, 3, 3, 1] and len(WAYS) == 16
    assert ROWS[7] == [1, 7, 21, 35, 35, 21, 7, 1] and ROWS[8] == [1, 8, 28, 56, 70, 56, 28, 8, 1]
    middle = [w for w in WAYS if w.count('R') == 2]
    assert middle == ['LLRR', 'LRLR', 'LRRL', 'RLLR', 'RLRL', 'RRLL']
    for n, row in enumerate(ROWS):
        assert sum(row) == 2 ** n and row == row[::-1] and row == [comb(n, k) for k in range(n + 1)]
        assert row == [len(list(combinations(range(n), k))) for k in range(n + 1)]
        assert row == [factorial(n) // (factorial(k) * factorial(n - k)) for k in range(n + 1)]
        assert n == 0 or sum(row[::2]) == sum(row[1::2])
        for a, b in ((2, 1), (5, 3), (-4, 7), (0, 3)):
            assert (a + b) ** n == sum(c * a ** (n - k) * b ** k for k, c in enumerate(row)) == power(n, a, b)
    # the carpets
    assert 8 * 8 == 64 and 25 + 9 == 34 and 64 - 34 == 30 == 2 * 5 * 3
    assert 16 + 4 * 8 + 6 * 4 + 4 * 2 + 1 == 81 == 3 ** 4
    # jumps
    assert 5 * 4 // 2 == 10 and 10 * 9 * 8 == 720 and 720 // 6 == 120 == comb(10, 3)
    assert len(set(permutations((2, 4, 9)))) == 6 and 5 * 4 * 3 * 2 // (3 * 2) == 5 * 4
    assert 6 * 5 * 4 // 6 == 20 and 2 ** 6 == 64
    assert (1 + 1) ** 3 == 8
    for x in range(-5, 9):
        assert (x + 2) ** 3 == x ** 3 + 6 * x ** 2 + 12 * x + 8
    print('ok')
