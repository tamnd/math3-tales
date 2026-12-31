"""The numbers of D1 2.2: crews of four out of ten, the courses on the grid of buoys, and the crews with a captain."""
from itertools import combinations, permutations
from math import comb, factorial, perm

CAPS = tuple(range(1, 11))
CREW = (2, 5, 7, 9)  # the baker, the pilot, Edmund, Oliver
MORNING = list(permutations(CREW))  # the trials of the morning, in dictionary order, six in each hour
PAIRS = {c: [p for p in permutations((1, 2, 3, 4), 2) if set(p) == set(c)] for c in combinations((1, 2, 3, 4), 2)}
SIZES = [comb(10, k) for k in range(11)]
EAST, NORTH = 6, 4


def course(crew):
    """The buoys on the course of a crew: on the stretches with the numbers of its caps the boat goes north, on the others east."""
    x = y = 0
    points = [(0, 0)]
    for stretch in CAPS:
        x, y = (x, y + 1) if stretch in crew else (x + 1, y)
        points.append((x, y))
    return points


def buoys():
    """Courses to each buoy: one along the two edges, and the number on the left plus the number below everywhere else."""
    n = {}
    for x in range(EAST + 1):
        for y in range(NORTH + 1):
            n[x, y] = 1 if x == 0 or y == 0 else n[x - 1, y] + n[x, y - 1]
    return n


if __name__ == '__main__':
    lists, crews = list(permutations(CAPS, 4)), list(combinations(CAPS, 4))
    assert len(lists) == 10 * 9 * 8 * 7 == 5040 == perm(10, 4)
    piles = {}
    for a in lists:
        piles.setdefault(frozenset(a), []).append(a)
    assert {len(p) for p in piles.values()} == {24} and len(piles) == len(crews) == 5040 // 24 == 210
    assert len(MORNING) == 24 == 4 * 3 * 2 * 1 and MORNING[:2] == [(2, 5, 7, 9), (2, 5, 9, 7)] and MORNING[-1] == (9, 7, 5, 2)
    assert [m[0] for m in MORNING] == [2] * 6 + [5] * 6 + [7] * 6 + [9] * 6 and 24 * 10 == 4 * 60
    assert 5040 * 10 / 60 / 24 == 35 and 210 * 10 / 60 == 35
    assert len(PAIRS) == 6 == 12 // 2 and {len(p) for p in PAIRS.values()} == {2}
    assert SIZES == [1, 10, 45, 120, 210, 252, 210, 120, 45, 10, 1] and SIZES == SIZES[::-1]
    for n in range(9):
        for k in range(n + 1):
            assert comb(n, k) == perm(n, k) // factorial(k) == factorial(n) // factorial(k) // factorial(n - k)
            assert comb(n, k) == len(list(combinations(range(n), k)))
    assert comb(3, 5) == 0 == len(list(combinations(range(3), 5)))
    captains = [(c, crew) for crew in crews for c in crew]
    assert len(captains) == 210 * 4 == 840 == 10 * 84 and comb(9, 3) == 9 * 8 * 7 // 6 == 84
    assert all(k * comb(n, k) == n * comb(n - 1, k - 1) for n in range(1, 12) for k in range(1, n + 1))
    courses = {tuple(course(c)) for c in crews}
    assert len(courses) == 210 and all(c[-1] == (EAST, NORTH) for c in courses)
    n = buoys()
    assert all(n[x, y] == comb(x + y, y) for x, y in n) and n[EAST, NORTH] == 210 == n[5, 4] + n[6, 3] and (n[5, 4], n[6, 3]) == (126, 84)
    assert sum((3, 2) in c for c in courses) == 100 == n[3, 2] * comb(5, 2) and n[3, 2] == 10
    assert comb(10, 2) == 45 and sum(2 in c for c in crews) == 84 and sum(2 not in c for c in crews) == 126 == comb(9, 4) == 9 * 8 * 7 * 6 // 24
    print('ok')
