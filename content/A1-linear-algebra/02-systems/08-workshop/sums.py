"""The numbers of the workshop of chapter 2: bags, a paper city, the puzzles and the box with four dials."""
from fractions import Fraction as F
from itertools import combinations

BAGS = [([1, 1, 1], 12), ([2, 1, 1], 16), ([1, 2, 1], 17)]
USELESS = [([1, 1, 0], 9), ([0, 1, 1], 8), ([1, 2, 1], 17)]
STREETS = {'a': 'AB', 'b': 'AC', 'c': 'BC', 'd': 'BD', 'e': 'CE', 'f': 'DE'}
FLOW = dict(a=12, b=8, c=5, d=7, e=13, f=7)
DIALS, FLAT = ((1, 1), (2, 1)), ((1, 1), (2, 2))


def reduced(rows):
    """Reduced echelon form. Returns the rows and the pivot columns."""
    rows, pivots, r = [[F(v) for v in row] for row in rows], [], 0
    for c in range(len(rows[0])):
        p = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        rows[r] = [v / rows[r][c] for v in rows[r]]
        for i in range(len(rows)):
            if i != r:
                rows[i] = [v - rows[i][c] * w for v, w in zip(rows[i], rows[r], strict=True)]
        pivots.append(c)
        r += 1
    return rows, pivots


def solve(system):
    """The only solution, or a word."""
    n = len(system[0][0])
    rows, pivots = reduced([[*left, right] for left, right in system])
    if n in pivots:
        return 'none'
    return [rows[i][n] for i in range(n)] if len(pivots) == n else 'endless'


def after(dials, point):
    return tuple(sum(d * p for d, p in zip(row, point, strict=True)) for row in dials)


def city():
    """One equation for each square: what runs in is what runs out."""
    out = {'A': 20, 'E': -20}
    return [([(ends[0] == k) - (ends[1] == k) for ends in STREETS.values()], out.get(k, 0)) for k in 'ABCDE']


def enough(asked):
    names = list(STREETS)
    return len(reduced([left for left, _ in city()] + [[int(n == a) for n in names] for a in asked])[1]) == len(names)


if __name__ == '__main__':
    assert solve(BAGS) == [4, 5, 3]
    assert solve(USELESS) == 'endless'
    assert all(sum(k * FLOW[s] for k, s in zip(left, STREETS, strict=True)) == right for left, right in city())
    assert len(reduced([left for left, _ in city()])[1]) == 4
    bad = {pair for pair in combinations('abcdef', 2) if not enough(pair)}
    print('useless pairs of streets', sorted(bad), 'of 15')
    assert ('d', 'f') in bad and ('a', 'b') in bad and ('a', 'c') not in bad and not any(enough(s) for s in 'abcdef')
    assert solve([([1, 1], 10), ([2, 4], 28)]) == [6, 4]
    assert solve([([1, 1], 15), ([1, -1], 3)]) == [9, 6]
    assert solve([([1, 2], 12), ([2, 2], 20)]) == [8, 2]
    assert [solve([([1, 1], 7), ([3, 3], 21)]), solve([([1, 1], 4), ([1, 1], 6)]), solve([([1, 1], 4), ([1, -1], 6)])] == ['endless', 'none', [5, -1]]
    assert solve([([1, 3], 9), ([2, 1], 8)]) == [3, 2]
    assert solve([([1, 2], 3), ([2, 4], 7)]) == 'none' and solve([([1, 2], 3), ([2, 5], 7)]) == [1, 1]
    propane = reduced([[3, 0, -1, 0], [8, 0, 0, -2], [0, 2, -2, -1]])
    assert propane[1] == [0, 1, 2] and [-row[3] * 4 for row in propane[0]] == [1, 5, 3]
    assert after(DIALS, (6, 4)) == (10, 16)
    ways = {'ace': 5, 'adf': 7, 'be': 8}
    assert all(sum(n for way, n in ways.items() if s in way) == FLOW[s] for s in STREETS)
    assert [solve([([1, 1], 10), ([2, 2], 20)]), solve([([1, 1], 10), ([2, 2], 21)]), solve([([1, 1], 10), ([1, 2], 13)])] == ['endless', 'none', [7, 3]]
    assert after(DIALS, (1, 1)) == (2, 3)
    print('square', [after(DIALS, p) for p in ((0, 0), (1, 0), (1, 1), (0, 1))], 'flat', [after(FLAT, p) for p in ((0, 0), (1, 0), (1, 1), (0, 1))])
    print('ok')
