"""The numbers of the workshop of N1 Chapter 1: pennies in squares, a sheet of paper, the passenger book, and the puzzles."""
from fractions import Fraction as F
from math import isqrt

LIST = [F('0.2'), F('0.5'), F('0.35'), F('0.39')]
HALF = [F('0.2'), F('0.4'), F('0.45'), F('0.49')]


def pennies(rows):
    """The large side, the small side and what is left over, from 3 and 2 on."""
    a, b, out = 3, 2, []
    for _ in range(rows):
        out.append((a, b, a * a - 2 * b * b))
        a, b = a + 2 * b, a + b
    return out


def thirds(places):
    """The boxes that avoid the places, one after the other: always the leftmost third that does."""
    a, b, rows = F(0), F(1), []
    for x in places:
        h = (b - a) / 3
        k = next(i for i in range(3) if not a + i * h <= x <= a + (i + 1) * h)
        a, b = a + k * h, a + (k + 1) * h
        rows.append((k, a, b))
    return rows


def named(places):
    """The passenger in the middle of the last box."""
    _, a, b = thirds(places)[-1]
    return (a + b) / 2


if __name__ == '__main__':
    rows = pennies(5)
    table = [(a, a * a, b, 2 * b * b, d) for a, b, d in rows]
    assert table == [(3, 9, 2, 8, 1), (7, 49, 5, 50, -1), (17, 289, 12, 288, 1), (41, 1681, 29, 1682, -1), (99, 9801, 70, 9800, 1)]
    assert all(isqrt(2 * b * b) ** 2 != 2 * b * b for b in range(1, 5000))
    assert all((a + 2 * b) ** 2 - 2 * (a + b) ** 2 == 2 * b * b - a * a for a in range(1, 60) for b in range(1, 60))
    # the sheet of paper
    assert F(297, 210) == F(99, 70) and round(210 * 2 ** .5, 2) == 296.98 and 0 < 297 - 210 * 2 ** .5 < 1 / 50
    # the book: the pages of the table, with the thirds, the last box and the passenger who is named
    first = [named(LIST), *LIST]
    second = [named(first), *first]
    table = [(LIST, (1, 0, 1, 0), (.370, .383, .377)), (first, (0,) * 5, (0, .004, .002)), (second, (1, 1, 0, 0, 0, 0), (.444, .446, .445)),
             (HALF, (1,) * 4, (.494, .506, .5)), ([F(1, 2), *HALF], (0,) * 5, (0, .004, .002))]
    for page, keep, ends in table:
        r = thirds(page)
        assert tuple(k for k, _, _ in r) == keep and tuple(round(float(v), 3) for v in (r[-1][1], r[-1][2], named(page))) == ends
        assert named(page) not in page and all(not a <= x <= b for x, (_, a, b) in zip(page, r, strict=True))

    def holds(page, places):
        return [x for x in places if named([*page, x]) == F(1, 2)]
    grid, ruler = [F(k, 100) for k in range(101)], [F(k, 81) for k in range(82)]
    assert holds([F('0.2')], grid) == grid[34:45] and holds(HALF[:2], grid) == grid[45:49] and holds(HALF[:3], grid) == [F('0.49')] and holds(HALF, grid) == []
    assert all(holds([F(20, 81), x], ruler) == ruler[36:39] for x in ruler[27:36]) and holds([F(20, 81)], ruler) == ruler[27:36]
    assert holds([F(20, 81), F(30, 81), F(37, 81)], ruler) == [F(39, 81)]
    # hundredths never give the right third, but 1/3 does
    assert all(k < 2 for x in grid for y in grid for k, _, _ in thirds([x, y, x])) and thirds([F(1, 3)])[0][0] == 2
    # the puzzles
    assert [p for p in range(-9, 15) if abs(p - 1) + abs(4 - p) == 5] == [0, 5] and all(abs(p - 1) + abs(4 - p) == 3 for p in range(1, 5))
    assert 2 < F(17, 12) ** 2 == F(289, 144) and F(17, 12) < F(142, 100) and round(2 ** .5 + .001, 4) == 1.4152 and round(17 / 12, 4) == 1.4167
    assert 2 ** .5 + 3 ** .5 < 10 ** .5 and 4 * 6 < 25
    assert all((q <= 1) == all(q < 1 + F(1, n) for n in range(1, 400)) for q in (F(k, 100) for k in range(-50, 250)))
    print('ok')
