"""The numbers of D11 6.4: ropes between posts, rings of four, and elbows."""
from collections import Counter
from itertools import combinations
from math import comb, isqrt

POSTS = 'ABCDE'
PAIRS = list(combinations(range(5), 2))
SIX = [(0, 1), (0, 2), (1, 2), (0, 3), (0, 4), (3, 4)]  # two rings of three with the common post A
SEVEN = [(0, 1), (1, 2), (2, 3), (3, 4), (0, 4), (0, 2), (1, 3)]  # all five round the outside, and two across


def ends(ropes, n=5):
    """The number of ropes at each post."""
    return [sum(p in r for r in ropes) for p in range(n)]


def sheet(ropes, n=5):
    """A row for each middle post, a column for each pair of outer posts."""
    tied = {frozenset(r) for r in ropes}
    return [[int(frozenset((m, p)) in tied and frozenset((m, q)) in tied) for p, q in combinations(range(n), 2)] for m in range(n)]


def columns(ropes, n=5):
    return [sum(c) for c in zip(*sheet(ropes, n), strict=True)]


def rings(ropes, n=5):
    """The rings of four, found by going along the ropes and not by the sheet."""
    tied = {frozenset(r) for r in ropes}
    found = set()
    for a, b, c, d in combinations(range(n), 4):
        for ring in ((a, b, c, d), (a, b, d, c), (a, c, b, d)):
            if all(frozenset((ring[i], ring[(i + 1) % 4])) in tied for i in range(4)):
                found.add(ring)
    return sorted(found)


def most(n):
    """The largest number of ropes on n posts without a ring of four."""
    every = list(combinations(range(n), 2))
    return max(k for k in range(len(every) + 1) if any(not rings(r, n) for r in combinations(every, k)))


def bound(n):
    """The largest whole number that is at most n(1 + root(4n - 3)) / 4."""
    return (n + isqrt(n * n * (4 * n - 3))) // 4


if __name__ == '__main__':
    assert ends(SIX) == [4, 2, 2, 2, 2] and columns(SIX) == [1] * 10 and not rings(SIX)
    missing = [p for p in PAIRS if p not in SIX]
    assert missing == [(1, 3), (1, 4), (2, 3), (2, 4)] and all(rings([*SIX, p]) for p in missing)
    print({p: rings([*SIX, p]) for p in missing})
    assert ends(SEVEN) == [3, 3, 3, 3, 2] and sum(columns(SEVEN)) == 13
    print('seven', columns(SEVEN), rings(SEVEN))
    assert sum(comb(c, 2) for c in columns(SEVEN)) == 2 * len(rings(SEVEN))

    elbows = [comb(d, 2) for d in range(5)]
    assert elbows == [0, 0, 1, 3, 6] and [2 * d - 3 for d in range(5)] == [-3, -1, 1, 3, 5] and all(e >= 2 * d - 3 for d, e in enumerate(elbows))
    ways = list(combinations(PAIRS, 7))
    kinds = Counter((sum(columns(w)), tuple(sorted(ends(w)))) for w in ways)
    assert len(ways) == 120 and all(rings(w) for w in ways)
    assert kinds == {(13, (2, 3, 3, 3, 3)): 30, (14, (2, 2, 3, 3, 4)): 60, (15, (1, 3, 3, 3, 4)): 20, (15, (2, 2, 2, 4, 4)): 10}
    good = [w for w in combinations(PAIRS, 6) if not rings(w)]
    assert comb(10, 6) == 210 and len(good) == 15 and all(sorted(ends(w)) == [2, 2, 2, 2, 4] for w in good)
    for k in range(11):
        for w in combinations(PAIRS, k):
            assert bool(rings(w)) == (max(columns(w)) > 1)

    assert [most(n) for n in (4, 5, 6)] == [4, 6, 7] and [bound(n) for n in (4, 5, 6)] == [4, 6, 8]
    assert comb(6, 2) == 15 and 4 * 3 + 2 * 1 == 14  # eight ropes on six posts: 3, 3, 3, 3, 2, 2
    assert min(sum(columns(w, 4)) for w in combinations(list(combinations(range(4), 2)), 5)) == 8 > comb(4, 2)
    print('all sums agree')
