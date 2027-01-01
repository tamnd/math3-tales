"""The numbers of A2 4.1: addresses with two and three corridors. All sums are exact."""
from fractions import Fraction
from itertools import product

PLANE = ((1, 0), (0, 1), (1, 1))                  # the corridors A, B, C on the floor
RAMPS = ((1, 0, 0), (1, 1, 0), (1, 1, 1))         # the three ramps in space
SLIPS = ((3, 2, 0), (2, 1, 1), (1, 0, 2), (0, -1, 3))  # four addresses of the place (3, 2)
HOME = (1, 1, -1)                                 # the walk that ends at the lamp


def walk(slip, lines):
    """The place that a slip leads to: slip[0] times the first line and so on."""
    return tuple(sum(a * v[i] for a, v in zip(slip, lines, strict=True)) for i in range(len(lines[0])))


def rank(rows):
    rows, r = [[Fraction(x) for x in row] for row in rows], 0
    for c in range(len(rows[0])):
        k = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if k is None:
            continue
        rows[r], rows[k] = rows[k], rows[r]
        for i in range(r + 1, len(rows)):
            q = rows[i][c] / rows[r][c]
            rows[i] = [x - q * y for x, y in zip(rows[i], rows[r], strict=True)]
        r += 1
    return r


def climb(place):
    """The address on the three ramps, from the last number up."""
    x, y, z = place
    return x - y, y - z, z


if __name__ == '__main__':
    A, B, C = PLANE
    assert walk((3, 2), (A, B)) == walk((1, 2), (A, C)) == (3, 2)
    assert walk((1, 1), (A, B)) == walk((0, 1), (A, C)) == (1, 1)
    assert walk((0, 1), (A, B)) == walk((-1, 1), (A, C)) == (0, 1)
    assert walk((1, 1, 0), PLANE) == walk((0, 0, 1), PLANE) == (1, 1)
    assert all(walk(s, PLANE) == (3, 2) for s in SLIPS)
    assert walk(HOME, PLANE) == (0, 0) and tuple(a - b for a, b in zip((1, 1, 0), (0, 0, 1), strict=True)) == HOME
    small = range(-4, 5)
    # each two corridors share only the lamp, and all walks home are multiples of (1, 1, -1)
    assert all(rank((u, v)) == 2 for u, v in ((A, B), (A, C), (B, C)))
    assert all((t[0], t[0], -t[0]) == t for t in product(small, repeat=3) if walk(t, PLANE) == (0, 0))
    # with A and C, and with the ramps, two different slips never lead to one place
    assert len({walk(t, (A, C)) for t in product(small, repeat=2)}) == 9 ** 2
    assert len({walk(t, RAMPS) for t in product(small, repeat=3)}) == 9 ** 3
    assert climb((2, 3, 5)) == (-1, -2, 5) and walk((-1, -2, 5), RAMPS) == (2, 3, 5)
    assert climb((3, 2, 1)) == (1, 1, 1) and walk((1, 1, 1), RAMPS) == (3, 2, 1)
    # the table of sizes
    floor = ((1, 0, 0), (0, 1, 0))
    assert [rank(x) for x in ((A, B), PLANE, RAMPS, floor + ((1, 1, 1),), floor + ((1, 1, 0),))] == [2, 2, 3, 3, 2]
    # eigenvalues 1, 2, 3: u + v + w = 0, then u + 2v + 3w = 0, then u + 4v + 9w = 0 leave only u = v = w = 0
    assert rank(((1, 1, 1), (1, 2, 3), (1, 4, 9))) == 3
    print('ok')
