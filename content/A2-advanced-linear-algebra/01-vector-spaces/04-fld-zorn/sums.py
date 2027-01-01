"""The numbers of the tale "The Label on a White Card": what may join a family, chains, and the prices of the ribbon seller."""
from fractions import Fraction
from itertools import combinations
from math import isqrt, sqrt

SPECIAL = ((1, 0), (0, 2), (3, -2), (3, 2))   # a + b√2 as (a, b)


def rank(rows):
    rows, r = [[Fraction(a) for a in row] for row in rows], 0
    for c in range(len(rows[0]) if rows else 0):
        p = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        for i in range(len(rows)):
            if i != r and rows[i][c]:
                q = rows[i][c] / rows[r][c]
                rows[i] = [a - q * b for a, b in zip(rows[i], rows[r], strict=True)]
        r += 1
    return r


def length(v):
    return v[0] + v[1] * sqrt(2)


def price(v):
    return v[0]


def prices(n=4):
    """(length, price) for all whole a and b from -n to n."""
    return [(length((a, b)), a) for a in range(-n, n + 1) for b in range(-n, n + 1)]


if __name__ == '__main__':
    # a vector outside the span may join, and a vector in the span may not
    plane = [(1, 1, 0), (0, 1, 1)]
    assert rank(plane) == 2 and rank([*plane, (1, 0, 0)]) == 3 and rank([*plane, (2, 5, 3)]) == 2
    assert rank([(1, 0), (1, 1)]) == rank([(1, 0), (0, 1)]) == 2
    # maximal independent sets in the space of 8 lists over the clock with two hours are the bases: Zorn without Zorn
    lists = [(a, b, c) for a in (0, 1) for b in (0, 1) for c in (0, 1)]
    free = [set(s) for k in range(4) for s in combinations(lists, k)
            if all(any(sum(v[i] for v in t) % 2 for i in range(3)) for j in range(1, k + 1) for t in combinations(s, j))]
    assert all(len(s) == 3 for s in free if not any(s < t for t in free))
    # proper subsets of 1..n: the maximal ones leave out one number
    n = 5
    proper = [set(s) for k in range(n) for s in combinations(range(n), k)]
    assert sorted(len(s) for s in proper if not any(s < t for t in proper)) == [n - 1] * n
    # the square root of 2 is no fraction: p² = 2q² has no answer (tried up to 2000)
    assert all(isqrt(2 * q * q) ** 2 != 2 * q * q for q in range(1, 2000))
    assert [round(length(v), 2) for v in SPECIAL] == [1.0, 2.83, 0.17, 5.83] and [price(v) for v in SPECIAL] == [1, 0, 3, 3]
    assert price((5, -1)) == 5 and price((-1, 1)) == -1 and length((-1, 1)) > 0
    for s in SPECIAL:
        for t in SPECIAL:
            assert price((s[0] + t[0], s[1] + t[1])) == price(s) + price(t)
    print('ok')
