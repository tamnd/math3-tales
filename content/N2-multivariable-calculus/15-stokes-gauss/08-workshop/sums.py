"""The numbers of the workshop of N2 Chapter 15: a stirred bowl, a belt, a torch, hidden springs, and the puzzles."""
from fractions import Fraction
from itertools import combinations
from math import isclose, pi

LAND = {'B2': 3, 'B3': -3, 'D4': 2}                        # columns A to D from west to east, rows 1 to 4 from south to north
SKINS = [('A1', 'D4'), ('A1', 'B4'), ('A1', 'D2'), ('C1', 'D2'), ('A4', 'D4')]


def out(land, first, last):
    """What flows out through the skin round the rectangle with these two corner squares."""
    west, east = sorted((first[0], last[0]))
    south, north = sorted((first[1], last[1]))
    return sum(v for k, v in land.items() if west <= k[0] <= east and south <= k[1] <= north)


def speed(r):
    """A model of the stirred bowl with radius 1: like a plate in the middle, at rest at the wall."""
    return r - r**3


def curl(r):
    return 2 - 4 * r * r


def turns(r):
    """Turns of a small cap for each trip: half the curl, divided by the angle that the trip makes in the same time."""
    return (curl(r) / 2) / (speed(r) / r)


def rank(rows):
    rows, r = [[Fraction(x) for x in row] for row in rows], 0
    for c in range(len(rows[0])):
        k = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if k is None:
            continue
        rows[r], rows[k] = rows[k], rows[r]
        for i in range(r + 1, len(rows)):
            q = rows[i][c] / rows[r][c]
            rows[i] = [a - q * b for a, b in zip(rows[i], rows[r], strict=True)]
        r += 1
    return r


def along(field, points, n=100):
    total = 0
    for p, q in zip(points, points[1:], strict=False):
        d = [(b - a) / n for a, b in zip(p, q, strict=True)]
        total += sum(sum(f * s for f, s in zip(field(*[a + (k + .5) * s for a, s in zip(p, d, strict=True)]), d, strict=True)) for k in range(n))
    return total


if __name__ == '__main__':
    # the bowl: curl of a ring field is the slope of r times speed, divided by r
    h = 1e-5
    for r in (.1, .5, .9):
        assert isclose(turns(r), (1 - 2 * r * r) / (1 - r * r))
        assert isclose(((r + h) * speed(r + h) - (r - h) * speed(r - h)) / (2 * h) / r, curl(r), abs_tol=1e-8)
    n = 20000
    assert abs(sum(curl((k + .5) / n) * 2 * pi * (k + .5) / n / n for k in range(n))) < 1e-8 and speed(1) == 0
    print([round(turns(r), 2) for r in (.1, .5, .9)], round(.5**.5, 2))
    assert [round(turns(r), 2) for r in (.1, .5, .9)] == [.99, .67, -3.26]
    # the torch
    assert [(5 * d / 20)**2 / 25 for d in (40, 60)] == [4, 9]
    print('cards round the lamp', round(4 * pi * 20**2 / 25))
    assert round(4 * pi * 20**2 / 25) == 201
    # the hidden springs
    assert [out(LAND, *s) for s in SKINS] == [2, 0, 3, 0, 2]
    squares = [a + b for a in 'ABCD' for b in '1234']
    everything = [[int(out({k: 1}, a, b)) for k in squares] for a in squares for b in squares]
    assert rank(everything) == 16 and rank(everything[:15]) < 16
    found = []                                             # all lands with at most three squares, numbers from -3 to 3, that fit the five skins
    for many in (1, 2, 3):
        for where in combinations(squares, many):
            for code in range(6**many):
                values = [(-3, -2, -1, 1, 2, 3)[code // 6**i % 6] for i in range(many)]
                land = dict(zip(where, values, strict=True))
                if [out(land, *s) for s in SKINS] == [2, 0, 3, 0, 2]:
                    found.append(land)
    print('lands with at most three places', len(found))
    assert LAND in found
    for land in found:                                     # the quarters are fixed by the skins
        assert [out(land, *s) for s in (('A1', 'B2'), ('A3', 'B4'), ('C1', 'D2'), ('C3', 'D4'))] == [3, -3, 0, 2]
    # the puzzles
    assert 12 - 9 == 3 and 3 * pi * 1 * 2 == 6 * pi
    roof = [(0, 0, 0), (1, 0, 0), (1, 1, 1), (0, 1, 1), (0, 0, 0)]
    sides = [along(lambda x, y, z: (z, x, y), [p, q]) for p, q in zip(roof, roof[1:], strict=False)]
    assert all(isclose(a, b, abs_tol=1e-9) for a, b in zip(sides, (0, 1.5, -1, -.5), strict=True)) and abs(sum(sides)) < 1e-9
    assert (-1) + 1 == 0                                   # (1, 1, 1) times the roof's arrow (0, -1, 1)
    # the candle in a corner: through the far wall x = 1 of the cube from 0 to 1 goes pi/6
    m = 400
    wall = sum((1 + ((i + .5) / m)**2 + ((j + .5) / m)**2)**-1.5 for i in range(m) for j in range(m)) / m**2
    assert isclose(wall, pi / 6, rel_tol=1e-5)
    print('workshop ok')
