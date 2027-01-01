"""The numbers of D11 5.1. Each number in the text and in the pictures comes from here."""
from itertools import combinations, combinations_with_replacement, product

SEVEN = [18, 45, 61, 73, 134, 156, 207]  # the tickets from the bowl
SIX = [10, 11, 12, 13, 14, 15]  # six tickets without a good pair, one from each hook
EIGHT = [40, 60, 71, 77, 80, 82, 83, 84]  # eight tickets, and all groups have different sums
HOOKS = [(1, 9), (2, 8), (3, 7), (4, 6), (5,), (0,)]
TEN = [12, 23, 31, 38, 45, 57, 64, 71, 86, 99]  # ten tickets of two digits


def good(a, b):
    """The sum or the difference of two numbers ends in 0."""
    return (a + b) % 10 == 0 or (a - b) % 10 == 0


def hook(number):
    return next(k for k, digits in enumerate(HOOKS) if number % 10 in digits)


def pairs(tickets):
    return [(a, b) for a, b in combinations(tickets, 2) if good(a, b)]


if __name__ == '__main__':
    assert pairs(SEVEN) == [(73, 207), (134, 156)]
    assert 73 + 207 == 280 and 134 + 156 == 290
    assert len({n % 10 for n in SEVEN}) == 7  # seven different last digits
    assert len(list(combinations(SEVEN, 2))) == 21
    assert pairs(SIX) == []
    # two tickets on one hook are always a good pair, and two on different hooks never
    for a, b in product(range(10), repeat=2):
        assert good(a, b) == (hook(a) == hook(b))
    # all choices of last digits: seven tickets always have a good pair, six need not
    for k in range(2, 8):
        bad = [t for t in combinations_with_replacement(range(10), k) if not any(good(a, b) for a, b in combinations(t, 2))]
        assert bool(bad) == (k <= 6)
    # the six tickets: one on each hook, sums 21 to 29, differences 1 to 5
    assert len({hook(n) for n in SIX}) == 6
    assert {a + b for a, b in combinations(SIX, 2)} == set(range(21, 30))
    assert {b - a for a, b in combinations(SIX, 2)} == set(range(1, 6))
    # the table of the hooks
    assert 61 - 21 == 40 and 61 + 39 == 100 and 52 - 12 == 40 and 52 + 18 == 70 and 73 - 13 == 60 and 73 + 207 == 280
    assert 84 - 24 == 60 and 134 + 156 == 290 and 75 - 45 == 30 and 80 - 30 == 50
    # groups of ten tickets
    assert 2**10 - 1 == 1023 and sum(range(90, 100)) == 945 and 945 - 10 + 1 == 936 and 1023 - 936 == 87
    assert 2**9 - 1 == 511 and sum(range(91, 100)) == 855 and 855 - 10 + 1 == 846
    assert 12 + 45 == 57
    # eight tickets can be too few: 255 groups with 255 sums
    assert len({sum(g) for k in range(1, 9) for g in combinations(EIGHT, k)}) == 255 == 2**8 - 1
    # nine are enough: if all sums differ, the squares have a sum of at least (4^9 - 1) / 3, and nine tickets do not reach it
    assert sum(n * n for n in range(91, 100)) == 81285 < (4**9 - 1) // 3 == 87381
    sums = {}
    for k in range(1, 11):
        for g in combinations(TEN, k):
            sums.setdefault(sum(g), []).append(g)
    assert (12, 45) in sums[57] and (57,) in sums[57]
    # two groups that share tickets: take the shared ones out
    assert 12 + 45 + 23 == 57 + 23 == 80
    assert -(-41 // 40) == 2 and -(-13 // 6) == 3
    print('ok')
