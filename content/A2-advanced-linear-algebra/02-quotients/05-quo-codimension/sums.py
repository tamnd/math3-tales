"""The sums of A2 2.5: a recipe for four hours, the rule of noon, and what the rule is worth."""
from fractions import Fraction
from itertools import product


def valve(r, x):
    """The opening x hours after nine, for the three wheels r."""
    return r[0]+r[1]*x+r[2]*x*x


def rank(rows):
    rows, r = [[Fraction(v) for v in q] for q in rows], 0
    for c in range(3):
        p = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        for i in range(r+1, len(rows)):
            f = rows[i][c]/rows[r][c]
            rows[i] = [a-f*b for a, b in zip(rows[i], rows[r], strict=True)]
        r += 1
    return r


if __name__ == '__main__':
    hours = range(4)
    assert [valve((6, 1, -1), x) for x in hours] == [6, 6, 4, 0]
    # the third wheel follows from the rule of noon
    assert [c for c in range(-9, 10) if valve((6, 1, c), 3) == 0] == [-1]
    # with the third wheel on nought there would be seven knocks at ten and nine at noon
    assert [valve((6, 1, 0), x) for x in hours] == [6, 7, 8, 9]
    # the heap of nought at noon, figure 2, and the two lines of figure 3
    heaps = {0: ((6, 1, -1), (3, -1, 0), (0, -3, 1), (0, 0, 0)), 2: ((5, -1, 0), (-1, 1, 0), (2, 0, 0), (2, 3, -1))}
    heaps[4] = ((1, 1, 0), (4, 0, 0), (4, -3, 1), (7, -1, 0))
    for n, heap in heaps.items():
        assert all(valve(r, 3) == n for r in heap)
    assert [valve((5, -1, 0), x)-valve((-1, 1, 0), x) for x in hours] == [6, 4, 2, 0]
    # one rule, two rules, three rules
    rule = lambda x: (1, x, x*x)
    assert [3-rank([rule(x) for x in xs]) for xs in ((3,), (1, 3), (1, 2, 3))] == [2, 1, 0]
    small = list(product(range(-6, 7), repeat=3))
    both = [r for r in small if valve(r, 1) == valve(r, 3) == 0]
    assert both == [(-3, 4, -1), (0, 0, 0), (3, -4, 1)]
    assert [r for r in small if all(valve(r, x) == 0 for x in (1, 2, 3))] == [(0, 0, 0)]
    # puzzles: the second wheel is lost; the rule on a second plate, written twice as large
    assert [b for b in range(-9, 10) if valve((3, b, 1), 3) == 0] == [-4]
    assert 3-rank([rule(3), tuple(2*v for v in rule(3))]) == 2
    print('sums of 2.5: ok')
