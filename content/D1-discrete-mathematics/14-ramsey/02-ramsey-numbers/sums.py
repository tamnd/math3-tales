"""D1 14.2: how many guests force four of a kind. Each number of the tale is tested here."""
from itertools import combinations, product
from math import comb

RED17 = {1, 2, 4, 8, 9, 13, 15, 16}  # the differences of the chairs that get a red line
RED8 = {1, 4, 7}
RING = [1, 2, 4, 8, 9, 13, 15, 16]  # the friends of chair 0, in the order of their ring


def bounds(most):
    """The table of the split: the first rows are 2, 3, 4 and so on, and each other cell is the sum of its upper and left neighbour."""
    b = {}
    for s in range(2, most + 1):
        for t in range(2, most + 1):
            b[s, t] = t if s == 2 else s if t == 2 else b[s - 1, t] + b[s, t - 1]
    return b


def groups(n, red, size, colour):
    """All groups of this size among n chairs in a circle whose lines have one colour."""
    return [g for g in combinations(range(n), size) if all((((b - a) % n) in red) == colour for a, b in combinations(g, 2))]


def forced(n, s, t):
    """True if every plan for n guests has a red group of s or a blue group of t. All plans are tried."""
    lines = list(combinations(range(n), 2))
    place = {e: i for i, e in enumerate(lines)}
    masks = [[sum(1 << place[e] for e in combinations(g, 2)) for g in combinations(range(n), k)] for k in (s, t)]
    return all(any(p & m == m for m in masks[0]) or any(p & m == 0 for m in masks[1]) for p in range(1 << len(lines)))


if __name__ == '__main__':
    b = bounds(5)
    assert [b[3, t] for t in range(2, 6)] == [3, 6, 10, 15] and [b[4, t] for t in range(2, 6)] == [4, 10, 20, 35] and b[5, 5] == 70
    assert all(b[s, t] == comb(s + t - 2, s - 1) for s, t in b)
    assert forced(6, 3, 3) and not forced(5, 3, 3)
    assert all(forced(t, 2, t) and not forced(t - 1, 2, t) for t in (2, 3, 4, 5))
    # nine guests: 3 red and 5 blue lines at each guest would give 27 line ends
    assert 3 + 5 == 8 and 9 * 3 % 2 == 1
    assert not groups(8, RED8, 3, True) and not groups(8, RED8, 4, False)
    # why the plan for eight is good: the friends of chair 0 are 2 or 3 chairs apart, and four gaps of 2 chairs put two guests opposite
    assert sorted(min(d, 8 - d) for d in (4 - 1, 7 - 4, 7 - 1)) == [2, 3, 3] and {min(d, 8 - d) for d in set(range(1, 8)) - RED8} == {2, 3}
    assert [g for g in product((2, 3), repeat=4) if sum(g) == 8] == [(2, 2, 2, 2)] and 4 in RED8
    # seventeen chairs
    assert [min(3 * d % 17, 17 - 3 * d % 17) for d in (1, 2, 4, 8, 3, 5, 6, 7)] == [3, 6, 5, 7, 8, 2, 1, 4]
    assert min(13 - 4, 17 - 9) == 8 and 3 * 6 % 17 == 1
    assert RED17 == {d % 17 for x in (1, 2, 4, 8) for d in (x, -x)}
    assert not groups(17, RED17, 4, True) and not groups(17, RED17, 4, False)
    inner = [(p, q) for p, q in combinations(RING, 2) if (q - p) % 17 in RED17]
    ring = [tuple(sorted((RING[i], RING[(i + 1) % 8]))) for i in range(8)]
    assert sorted(set(inner) - set(ring)) == [(1, 9), (2, 15), (4, 13), (8, 16)] and set(ring) <= set(inner)
    assert {3 * d % 17 for d in RED17} == set(range(1, 17)) - RED17 and {9 * d % 17 for d in RED17} == RED17 and 6 * 3 % 17 == 1
    assert 17 * 16 // 2 == 136
    # five of a kind
    assert comb(43, 2) == 903 and len(str(2**903)) == 272 and len(str(10**9 * 86400 * 365 * 10**9)) == 26
    assert sum(1 for _ in product((0, 1), repeat=3)) == 8
    print('ok')
