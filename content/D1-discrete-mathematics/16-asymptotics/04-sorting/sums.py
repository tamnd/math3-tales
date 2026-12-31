"""The numbers of D1 16.4: slips that are put in their places one by one, and slips that are merged."""
from fractions import Fraction as F
from itertools import permutations
from math import ceil, log2
from random import Random

SLIPS = [37, 80, 14, 58, 3, 94, 25, 42]
EAST, WEST = [12, 33, 61, 75], [7, 29, 48, 90]
SPEED = 4  # looks of the pilot in one second


def insertion(row):
    """The states before each new slip, and for each new slip (looks, moves)."""
    row, states, counts = list(row), [], []
    for i in range(1, len(row)):
        states.append(list(row))
        x, j, looks = row[i], i, 0
        while j > 0:
            looks += 1
            if row[j - 1] <= x:
                break
            row[j] = row[j - 1]
            j -= 1
        row[j] = x
        counts.append((looks, i - j))
    return states + [list(row)], counts


def inversions(row):
    return sum(row[i] > row[j] for i in range(len(row)) for j in range(i + 1, len(row)))


def merge(a, b):
    """The merged pile, and for each look the two tops and the smaller one."""
    a, b, out, looks = list(a), list(b), [], []
    while a and b:
        looks.append((a[0], b[0], min(a[0], b[0])))
        out.append((a if a[0] < b[0] else b).pop(0))
    return out + a + b, looks


def merge_sort(row):
    """The sorted row and the number of looks."""
    if len(row) < 2:
        return list(row), 0
    m = len(row) // 2
    (a, s), (b, t) = merge_sort(row[:m]), merge_sort(row[m:])
    out, looks = merge(a, b)
    return out, s + t + len(looks)


def worst(n):
    """The largest number of looks that merge sort can need."""
    return 0 if n < 2 else worst(n // 2) + worst(n - n // 2) + n - 1


def levels(row):
    """The piles after each round of merging, from single slips to one pile, for a number of slips that is a power of 2."""
    piles, out, looks = [[v] for v in row], [], []
    while len(piles) > 1:
        out.append(piles)
        pairs = [merge(piles[i], piles[i + 1]) for i in range(0, len(piles), 2)]
        piles = [p for p, _ in pairs]
        looks.append(sum(len(q) for _, q in pairs))
    return out + [piles], looks


if __name__ == '__main__':
    states, counts = insertion(SLIPS)
    assert states[-1] == sorted(SLIPS)
    n = 8
    I = inversions(SLIPS)
    assert sum(m for _, m in counts) == I == 14 and sum(c for c, _ in counts) == 19 and I <= 19 <= I + 7
    assert inversions(SLIPS[::-1]) == 28 - I == 14
    assert [c for c, _ in counts] == [1, 2, 2, 4, 1, 5, 4] and [m for _, m in counts] == [0, 2, 1, 4, 0, 4, 3]
    for k in range(1, 7):
        orders = list(permutations(range(k)))
        assert F(sum(inversions(p) for p in orders), len(orders)) == F(k * (k - 1), 4)
        assert max(sum(c for c, _ in insertion(p)[1]) for p in orders) == k * (k - 1) // 2
        assert max(merge_sort(p)[1] for p in orders) == worst(k) and all(merge_sort(p)[0] == sorted(p) for p in orders)
        assert all(inversions(p) <= sum(c for c, _ in insertion(p)[1]) <= inversions(p) + max(k - 1, 0) for p in orders)
    assert 1000 * 999 // 2 == 499500 and 499500 // 2 == 249750 and 249750 + 999 == 250749
    # on average: one look for each inversion, and one more for each slip that is not the smallest so far
    assert round(249750 + 1000 - sum(1 / k for k in range(1, 1001))) == 250743
    for k in range(1, 7):
        orders = list(permutations(range(k)))
        assert F(sum(sum(c for c, _ in insertion(p)[1]) for p in orders), len(orders)) == F(k * (k - 1), 4) + k - sum(F(1, j) for j in range(1, k + 1))
    out, looks = merge(EAST, WEST)
    assert out == sorted(EAST + WEST) and looks == [(12, 7, 7), (12, 29, 12), (33, 29, 29), (33, 48, 33), (61, 48, 48), (61, 90, 61), (75, 90, 75)]
    assert not set(EAST + WEST) & set(SLIPS)
    assert int(20e6 / SPEED / 86400 + .5) == 58 and 1900 < 250e9 / SPEED / 86400 / 365 < 2000
    assert levels(SLIPS)[1] == [4, 6, 7] and merge_sort(SLIPS) == (sorted(SLIPS), 17)
    assert [worst(k) for k in range(1, 9)] == [0, 1, 3, 5, 8, 11, 14, 17]
    assert worst(1000) == 8977 and 2**9 < 1000 <= 2**10
    assert all(worst(k) <= k * ceil(log2(k)) and worst(k) == k * ceil(log2(k)) - 2**ceil(log2(k)) + 1 for k in range(1, 3000))
    assert ceil(log2(10**6)) == 20 and 10**6 * (10**6 - 1) // 2 == 499999500000
    assert sum(1 for _ in range(999)) == 999 and 1000 - 1 == 999
    lot = Random(16).sample(range(5000), 1000)
    assert merge_sort(lot)[0] == sorted(lot) and merge_sort(lot)[1] <= 8977
    assert 499500 / SPEED / 3600 > 34.6 and round(249750 / SPEED / 3600, 1) == 17.3 and 10000 / SPEED == 2500 and round(2500 / 60) == 42
    assert merge([1, 4, 9], [2, 3, 10, 12]) == ([1, 2, 3, 4, 9, 10, 12], [(1, 2, 1), (4, 2, 2), (4, 3, 3), (4, 10, 4), (9, 10, 9)])
    assert inversions([3, 1, 2, 5, 4]) == 3 and sum(c for c, _ in insertion([3, 1, 2, 5, 4])[1]) == 6
    print('16.4: all sums agree')
