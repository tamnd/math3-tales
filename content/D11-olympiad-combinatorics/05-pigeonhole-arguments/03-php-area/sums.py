"""The numbers of D11 5.3. Each number in the text and in the pictures comes from here. One tile has the side 1, and y goes down."""
from math import cos, pi, sin

CENTRE, LONG, WIDE, TURN = (.985, .925), 1.21, .335, .80
PARTS = 20  # the side of a tile is 20 cm


def edge(k, n=180):
    """A point on the edge of the stain: a long oval with small waves."""
    a = 2 * pi * k / n
    r = 1 + .03 * sin(3 * a + 1) + .03 * cos(5 * a) + .02 * sin(7 * a)
    x, y = LONG * r * cos(a), WIDE * r * sin(a)
    return CENTRE[0] + x * cos(TURN) - y * sin(TURN), CENTRE[1] + x * sin(TURN) + y * cos(TURN)


STAIN = [edge(k) for k in range(180)]


def area(points):
    return abs(sum(a * d - c * b for (a, b), (c, d) in zip(points, points[1:] + points[:1], strict=True))) / 2


def cut(points, side, value, keep):
    """The part of a shape on one side of a line x = value (side 0) or y = value (side 1)."""
    out = []
    for p, q in zip(points, points[1:] + points[:1], strict=True):
        a, b = keep * (p[side] - value) >= 0, keep * (q[side] - value) >= 0
        if a:
            out.append(p)
        if a != b:
            t = (value - p[side]) / (q[side] - p[side])
            out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
    return out


def piece(c, r):
    """The part of the stain on the tile in column c and row r."""
    shape = STAIN
    for side, value, keep in ((0, c, 1), (0, c + 1, -1), (1, r, 1), (1, r + 1, -1)):
        shape = cut(shape, side, value, keep) if shape else shape
    return shape


PIECES = {(c, r): piece(c, r) for r in range(4) for c in range(4) if piece(c, r)}


def inside(p, shape=None):
    shape, yes = shape or STAIN, False
    for (a, b), (c, d) in zip(shape, shape[1:] + shape[:1], strict=True):
        if (b > p[1]) != (d > p[1]) and p[0] < a + (p[1] - b) * (c - a) / (d - b):
            yes = not yes
    return yes


def whole_squares(c, r):
    """The small squares on a tile that lie wholly in the stain, tested at nine points of each edge."""
    return [(i, j) for i in range(PARTS) for j in range(PARTS)
            if all(inside((c + (i + u) / PARTS, r + (j + v) / PARTS)) for k in range(9) for u, v in ((k / 8, 0), (k / 8, 1), (0, k / 8), (1, k / 8)))]


def layers(x, y):
    """The tiles whose piece covers the place (x, y) of a tile."""
    return [(c, r) for c, r in PIECES if inside((c + x, r + y))]


NEEDLE = (11, 7)  # cm from the left side and from the upper side of a tile
TILES = {(0, 0): 199, (1, 0): 46, (0, 1): 25, (1, 1): 166}  # whole squares of 1 cm in each piece


def widest(side):
    """The longest cut through the stain along a level line (side 1) or an upright line (side 0)."""
    best = (0, None, None)
    for v in (k / 500 for k in range(1100)):
        hits = [p[1 - side] for p in cut(STAIN, side, v, 1) if abs(p[side] - v) < 1e-9]
        if hits and max(hits) - min(hits) > best[0]:
            best = (max(hits) - min(hits), v, min(hits))
    return best


if __name__ == '__main__':
    assert {t: len(whole_squares(*t)) for t in PIECES} == TILES and sum(TILES.values()) == 436 > PARTS**2 == 400
    assert abs(sum(area(s) for s in PIECES.values()) - area(STAIN)) < 1e-9 and 1.27 < area(STAIN) < 1.28
    # the widest places are shorter than a tile: 18 cm and 19 cm, rounded
    assert [round(20 * widest(s)[0]) for s in (1, 0)] == [18, 19]
    # the needle goes through two pieces, and the two holes are one tile to the side and one tile down
    x, y = (k / PARTS for k in NEEDLE)
    assert layers(x, y) == [(0, 0), (1, 1)] and (11 + 20, 7 + 20) == (31, 27)
    # the layers on one tile: the mean number of layers is the area
    n = 120
    count = [len(layers((i + .5) / n, (j + .5) / n)) for i in range(n) for j in range(n)]
    assert set(count) == {0, 1, 2} and abs(sum(count) / n**2 - area(STAIN)) < .01
    print(f'area {area(STAIN):.3f}, double {count.count(2) / n**2:.2f}, bare {count.count(0) / n**2:.2f}')
    # the tile without two sides: two of its points are never a whole number of tiles apart
    points = [(i, j) for i in range(20) for j in range(20)]
    assert all((a - c) % 20 or (b - d) % 20 for a, b in points for c, d in points if (a, b) != (c, d))
    print('ok')
