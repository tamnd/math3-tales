"""The numbers of the workshop of N2 13: a paper field, the twelve tiles of the first play, a saucer on squared paper, two books and a lid, and the puzzles."""
import sys
from fractions import Fraction as F
from itertools import product
from math import atan2, cos, gcd, pi, sin
from pathlib import Path

sys.path.append(str(Path(__file__).parents[1]))
from fields import across, along, shoelace, side, sides

# What the wind does along each hedge: EAST[row][column] for a walker to the east, NORTH[row][column] for a walker to the north. Row 0 is in the south.
EAST = [[2, -1, 3], [4, 0, -2], [1, 5, -3]]
NORTH = [[1, 3, -2, 4], [-1, 2, 5, 0]]


def tile(j, i, east=EAST, north=NORTH):
    """The round of one tile: south side, east side, then the north side and the west side against the arrows."""
    return east[j][i] + north[j][i + 1] - east[j + 1][i] - north[j][i]


def outer(east=EAST, north=NORTH):
    return sum(east[0]) + sum(row[-1] for row in north) - sum(east[-1]) - sum(row[0] for row in north)


TILES = [[tile(j, i) for i in range(3)] for j in range(2)]

# The first play: the curl of each tile, 4 columns and 3 rows, row 0 in the south.
CURLS = [[3, -5, 2, 1], [-2, 5, -3, 4], [4, -1, 2, -5]]


def neighbours(c):
    i, j = c
    return [(i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)]


def fence(field):
    return sum(n not in field for c in field for n in neighbours(c))


def one_piece(field):
    seen, todo = set(), [next(iter(field))]
    while todo:
        c = todo.pop()
        if c in field and c not in seen:
            seen.add(c)
            todo += neighbours(c)
    return len(seen) == len(field)


def fields():
    places = list(product(range(4), range(3)))
    for choice in range(1, 4096):
        field = frozenset(c for k, c in enumerate(places) if choice >> k & 1)
        if one_piece(field):
            yield sum(CURLS[j][i] for i, j in field), fence(field), field


# The saucer: the twelve crossings on the circle with the radius 5.
def ring():
    return sorted(((x, y) for x in range(-5, 6) for y in range(-5, 6) if x * x + y * y == 25), key=lambda p: atan2(p[1], p[0]) % (2 * pi))


RIM = ring()
FOUR = [(1, 0), (5, 1), (4, 4), (0, 3)]
MIXED = [(1, 0), (4, 4), (5, 1), (0, 3)]


def inside(corners):
    """The crossings strictly inside a field whose corners go counterclockwise round it and that has no dent."""
    sides_ = list(zip(corners, corners[1:] + corners[:1], strict=True))
    return sum(all((b[0] - a[0]) * (y - a[1]) - (b[1] - a[1]) * (x - a[0]) > 0 for a, b in sides_) for x in range(-9, 10) for y in range(-9, 10))


def on_fence(corners):
    return sum(gcd(b[0] - a[0], b[1] - a[1]) for a, b in zip(corners, corners[1:] + corners[:1], strict=True))


def lid(upper, lower, d=7):
    """Two books slide by the ways upper and lower past a lid of the width d that does not slip: the way of its middle, and its turns (clockwise is plus)."""
    return (upper + lower) / 2, (upper - lower) / d / (2 * pi)


def main():
    assert TILES == [[0, -6, 11], [6, -2, -4]] and sum(map(sum, TILES)) == 5 == outer()
    east = [list(row) for row in EAST]
    east[1][1] = 100
    assert [tile(j, 1, east) for j in (0, 1)] == [-106, 98] and outer(east) == 5
    all_fields = list(fields())
    best = [c for r, f, c in all_fields if (r, f) == (8, 8)]
    assert best == [frozenset({(0, 2), (1, 1), (1, 2)})] and CURLS[0][0] + CURLS[1][1] == 8 == fence({(0, 0), (1, 1)})
    top = max(r for r, _, _ in all_fields)
    assert top == 16 and [set(product(range(4), range(3))) - c for r, _, c in all_fields if r == 16] == [{(1, 0), (1, 2), (3, 2)}]
    assert sum(v for row in CURLS for v in row if v > 0) == 21
    print('largest round', top, 'fence', [f for r, f, _ in all_fields if r == 16])
    assert len(RIM) == 12 and shoelace(RIM) == [15, 7, 15] * 4 and sum(shoelace(RIM)) == 148
    assert inside(RIM) == 69 and on_fence(RIM) == 12 and 69 + F(12, 2) - 1 == 74 and round(25 * pi, 1) == 78.5
    assert lid(22, 0)[0] == 11 and lid(11, -11)[0] == 0 and lid(11, 11) == (11, 0)
    assert abs(lid(22, 0)[1] - .5) < .001 and abs(lid(11, -11)[1] - .5) < .001
    still = [w for w in product((-1, 0, 1), repeat=4) if w[1] == w[2] and w[0] == -w[3] and any(w)]
    unit = [(0, 0), (1, 0), (1, 1), (0, 1)]
    for a, b, c, d in product((-1, 0, 1), repeat=4):
        def wind(x, y, a=a, b=b, c=c, d=d):
            return a * x + b * y, c * x + d * y
        assert sum(sides(wind, unit)) == c - b and sum(sides(across(wind), unit)) == a + d
    print('still winds', still)
    assert len(still) == 8
    assert sum(sides(lambda x, y: (x + y, 2 * x - y), [(0, 0), (1, 0), (0, 1)])) == F(1, 2)
    assert shoelace(FOUR) == [1, 16, 12, -3] and shoelace(MIXED) == [4, -16, 15, -3] and sum(shoelace(MIXED)) == 0
    assert on_fence(FOUR) == 4 and inside(FOUR) == 12 and 12 + F(4, 2) - 1 == 13 == F(sum(shoelace(FOUR)), 2)

    def pole(x, y):
        return -y / (x * x + y * y), x / (x * x + y * y)
    small = [(1, -1), (2, -1), (2, 1), (1, 1)]
    total = 0
    for a, b in zip(small, small[1:] + small[:1], strict=True):
        total += along(pole, lambda t, a=a, b=b: (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])), 0, 1)
    assert abs(total) < 1e-5
    star = along(lambda x, y: (-y / 2, x / 2), lambda t: (cos(t) ** 3, sin(t) ** 3), 0, 2 * pi)
    assert abs(star - 3 * pi / 8) < 1e-4 and round(3 * pi / 8, 2) == 1.18
    assert side(lambda x, y: (y, 0), (0, 1), (1, 1)) == 1
    print('ok')


if __name__ == '__main__':
    main()
