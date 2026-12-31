"""The numbers of D1 4.5: a queue of ten, the two numbers on each card, the wall of nine cards, and the longest stair that is promised."""
from itertools import combinations, permutations
from math import ceil, comb, factorial, isqrt

QUEUE = (4, 7, 2, 9, 5, 1, 8, 3, 10, 6)
NINE = (3, 2, 1, 6, 5, 4, 9, 8, 7)
TRIES = {(10, 1, 9, 2, 8, 3, 7, 4, 6, 5): (10, 9, 8, 7), (5, 6, 4, 7, 3, 8, 2, 9, 1, 10): (5, 6, 7, 8), (4, 2, 8, 5, 7, 1, 9, 3, 10, 6): (2, 5, 7, 9)}


def cards(row):
    """For each person the longest stair up and the longest stair down that end there."""
    out = []
    for k, x in enumerate(row):
        up = 1 + max((out[j][0] for j in range(k) if row[j] < x), default=0)
        down = 1 + max((out[j][1] for j in range(k) if row[j] > x), default=0)
        out.append((up, down))
    return out


def stairs(row, k):
    """All stairs of k people, by trying each group."""
    return [g for g in combinations(row, k) if list(g) in (sorted(g), sorted(g, reverse=True))]


def longest(row):
    return max(max(c) for c in cards(row))


if __name__ == '__main__':
    assert cards(QUEUE) == [(1, 1), (2, 1), (1, 2), (3, 1), (2, 2), (1, 3), (3, 2), (2, 3), (4, 1), (3, 3)]
    assert (4, 7, 9, 10) in stairs(QUEUE, 4) and (7, 5, 3) in stairs(QUEUE, 3)
    assert all(g[0] < g[1] for g in stairs(QUEUE, 4)) and stairs(QUEUE, 5) == []
    for row, stair in TRIES.items():
        assert sorted(row) == list(range(1, 11)) and stair in stairs(row, 4)
    assert cards(NINE) == [(a, b) for a in (1, 2, 3) for b in (1, 2, 3)] and stairs(NINE, 4) == []
    for tenth in range(10):       # a tenth person of each possible height
        row = (*NINE, tenth + .5)
        assert ((3, 6, 7, tenth + .5) if tenth >= 7 else (9, 8, 7, tenth + .5)) in stairs(row, 4)
    assert factorial(10) == 3628800 and comb(10, 4) == 210
    assert all(longest(p) >= 3 for p in permutations(range(5))) and any(longest(p) == 2 for p in permutations(range(4)))
    for people, stair in ((5, 3), (10, 4), (17, 5), (26, 6), (101, 11)):
        assert (stair - 1) ** 2 + 1 == people and ceil(people ** .5) == stair == isqrt(people - 1) + 1
    assert cards((3, 1, 4, 5, 9, 2, 6)) == [(1, 1), (1, 2), (2, 1), (3, 1), (4, 1), (2, 2), (4, 2)]
    assert {x for g in stairs((3, 1, 4, 5, 9, 2, 6), 4) for x in g} == {1, 3, 4, 5, 6, 9}      # answer 1: all except 2
    assert all(max(u for u, _ in cards(p)) >= 3 or max(d for _, d in cards(p)) >= 4 for p in permutations(range(7)))
    hundred = cards([10 * g + 9 - k for g in range(10) for k in range(10)])
    assert max(max(c) for c in hundred) == 10
    twelve = cards((4, 3, 2, 1, 8, 7, 6, 5, 12, 11, 10, 9))
    assert max(u for u, _ in twelve) == 3 and max(d for _, d in twelve) == 4
    print('ok')
