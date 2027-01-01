"""The numbers of D11 6.1: strokes on a sheet, added across and down, and the seating plans."""
from itertools import combinations
from math import comb

BILL = [(1, 1, 0, 1), (0, 1, 0, 1), (1, 1, 1, 1), (0, 0, 1, 0)]  # four people, and soup, fish, cake, tea

# Ten guests at five tables. Each table is a line of a star with five lines, and each guest is a crossing of two lines.
CROSSINGS = list(combinations(range(5), 2))
STAR = [[g + 1 for g, lines in enumerate(CROSSINGS) if t in lines] for t in range(5)]

SEVEN = [sorted((i + d) % 7 for d in (0, 1, 3)) for i in range(7)]
THIRTEEN = [sorted((i + d) % 13 for d in (0, 1, 3, 9)) for i in range(13)]
GRID = [[3 * r + c for c in range(3)] for r in range(3)] + [[3 * r + c for r in range(3)] for c in range(3)] \
    + [[3 * r + (c + s * r) % 3 for r in range(3)] for s in (1, 2) for c in range(3)]


def met(plan):
    """How often each two guests sit together."""
    times = {}
    for table in plan:
        for pair in combinations(sorted(table), 2):
            times[pair] = times.get(pair, 0) + 1
    return times


def perfect(plan, guests):
    """Each two of the guests sit together at exactly one table."""
    times = met(plan)
    return len(times) == comb(len(guests), 2) and set(times.values()) == {1}


def demand(n, k):
    """Guests n, seats k: the pairs, the pairs of one table, and the others that a guest must meet and meets at one table."""
    return comb(n, 2), comb(k, 2), n - 1, k - 1


def search(n, k, plan=()):
    """Look for a perfect plan by trying everything, table after table. The next table always holds the first two who have not met."""
    times = met(plan)
    missing = [p for p in combinations(range(n), 2) if p not in times]
    if not missing:
        return list(plan)
    a, b = missing[0]
    free = [g for g in range(n) if g not in (a, b) and (min(a, g), max(a, g)) not in times and (min(b, g), max(b, g)) not in times]
    for rest in combinations(free, k - 2):
        if all(p not in times for p in combinations(rest, 2)):
            found = search(n, k, (*plan, tuple(sorted((a, b, *rest)))))
            if found:
                return found
    return None


if __name__ == '__main__':
    assert [sum(row) for row in BILL] == [3, 2, 4, 1] and [sum(c) for c in zip(*BILL, strict=True)] == [2, 3, 2, 3] and sum(map(sum, BILL)) == 10

    assert STAR == [[1, 2, 3, 4], [1, 5, 6, 7], [2, 5, 8, 9], [3, 6, 8, 10], [4, 7, 9, 10]]
    assert set(met(STAR).values()) == {1} and len(met(STAR)) == 30 and all(sum(g in t for t in STAR) == 2 for g in range(1, 11))
    left = [p for p in combinations(range(1, 11), 2) if p not in met(STAR)]
    assert len(left) == 15 and [p for p in left if 1 in p] == [(1, 8), (1, 9), (1, 10)]
    assert all(p in met(STAR) for p in ((8, 9), (8, 10), (9, 10)))
    for g in range(1, 11):  # each guest still has to meet three people, and these three have met each other
        others = [q for p in left if g in p for q in p if q != g]
        assert len(others) == 3 and all(p in met(STAR) for p in combinations(others, 2))

    assert demand(10, 4) == (45, 6, 9, 3) and 45 % 6 and 10 * 3 % 4
    assert [6 * m for m in (5, 6, 7, 8)] == [30, 36, 42, 48]
    assert search(10, 4) is None  # the same answer, by trying everything

    assert demand(7, 3) == (21, 3, 6, 2) and perfect(SEVEN, range(7)) and len(SEVEN) == 7 and SEVEN[:3] == [[0, 1, 3], [1, 2, 4], [2, 3, 5]]
    ways = sorted(min((a - b) % 7, (b - a) % 7) for a, b in combinations((0, 1, 3), 2))
    assert ways == [1, 2, 3]
    assert demand(13, 4) == (78, 6, 12, 3) and perfect(THIRTEEN, range(13)) and len(THIRTEEN) == 13
    assert sorted(min((a - b) % 13, (b - a) % 13) for a, b in combinations((0, 1, 3, 9), 2)) == [1, 2, 3, 4, 5, 6]
    assert demand(9, 3) == (36, 3, 8, 2) and perfect(GRID, range(9)) and len(GRID) == 12 and all(sum(g in t for t in GRID) == 4 for g in range(9))

    assert demand(16, 6) == (120, 15, 15, 5) and 120 // 15 == 8 and 15 // 5 == 3 and 16 * 3 == 48 == 8 * 6
    assert search(16, 6) is None  # all the numbers are whole, and still there is no plan
    print('6.1: all numbers agree')
