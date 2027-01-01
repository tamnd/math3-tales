"""The numbers of D11 3.5: a row of coins, 1 for heads and 0 for tails. With k heads the coin at place k is turned."""
from fractions import Fraction
from itertools import combinations, product


def step(row):
    k = sum(row)
    assert k
    return tuple(c ^ (i == k) for i, c in enumerate(row, 1))


def run(row):
    rows = [row]
    while any(rows[-1]):
        rows.append(step(rows[-1]))
    return rows


def places(row):
    return [i for i, c in enumerate(row, 1) if c]


def clock(row):
    """Twice the sum of the places with heads, minus the square of the number of heads."""
    return 2 * sum(places(row)) - sum(row) ** 2


def rows(n):
    return sorted(product((0, 1), repeat=n), key=lambda r: (clock(r), r))


THREE, FOUR = rows(3), rows(4)
RUN = run((0, 1, 1))
HEADS = [sum(r) for r in RUN]
SUMS = [sum(places(r)) for r in RUN]


if __name__ == '__main__':
    assert RUN == [(0, 1, 1), (0, 0, 1), (1, 0, 1), (1, 1, 1), (1, 1, 0), (1, 0, 0), (0, 0, 0)]
    assert HEADS == [2, 1, 2, 3, 2, 1, 0] and SUMS == [5, 3, 4, 6, 3, 1, 0]
    assert [2 * s for s in SUMS] == [10, 6, 8, 12, 6, 2, 0] and [k * k for k in HEADS] == [4, 1, 4, 9, 4, 1, 0]
    minutes = {r: len(run(r)) - 1 for r in THREE}
    assert minutes == {(0, 0, 0): 0, (1, 0, 0): 1, (1, 1, 0): 2, (0, 1, 0): 3, (1, 1, 1): 3, (1, 0, 1): 4, (0, 0, 1): 5, (0, 1, 1): 6}
    for n in range(1, 11):
        total = longest = 0
        for r in product((0, 1), repeat=n):
            m, k = len(run(r)) - 1, sum(r)
            assert m == clock(r) >= k and (m == 0) == (k == 0)
            assert m == sum(2 * p - 1 for p in places(r)) - 2 * len(list(combinations(places(r), 2)))
            if k:
                assert clock(step(r)) == clock(r) - 1
            total, longest = total + m, max(longest, m)
        assert Fraction(total, 2 ** n) == Fraction(n * (n + 1), 4) and longest == n * (n + 1) // 2
        assert [r for r in product((0, 1), repeat=n) if clock(r) == longest]
    assert sum(minutes.values()) == 24 == 4 * (1 + 3 + 5) - 3 * 2 * 2
    assert sum(map(clock, FOUR)) == 80 and clock((0, 0, 1, 1)) == 10 and [r for r in FOUR if clock(r) == 10] == [(0, 0, 1, 1)]
    assert clock((1, 0, 1, 0)) == 4 and clock((1, 1, 1, 1)) == 4 and [r for r in FOUR if clock(r) == 8] == [(0, 1, 0, 1)]
    # k heads at places 1 to k give the smallest sum, and twice this sum is k(k + 1)
    assert all(2 * sum(range(1, k + 1)) == k * (k + 1) for k in range(20))
    # the longest run of question 3: with k heads at the right end of n places the clock shows k(2n + 1 - 2k)
    assert max(k * (21 - 2 * k) for k in range(11)) == 55
    # a rule with a choice: from one 2 in the bag of 3.4 come runs of different lengths, so no clock is possible
