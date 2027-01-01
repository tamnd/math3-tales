"""Numbers of the workshop of N2 Chapter 8: the folded strip, the walk round 0, the mirror, and the puzzles."""
from fractions import Fraction as Q
from math import cos, hypot, isclose, pi, sin, sqrt

LONG, FOLDS = 24, (10, 14)
PINS = (4, 6, 8, 10, 13)


def ruler(s, folds=FOLDS):
    """Where the place s of the strip lies on the ruler."""
    place, way, last = 0, 1, 0
    for f in folds:
        if s <= f:
            break
        place, way, last = place + way * (f - last), -way, f
    return place + way * (s - last)


def holes(p, folds=FOLDS, long=LONG):
    """All places of the strip that lie at p, piece by piece."""
    ends, out = (0, *folds, long), set()
    for a, b in zip(ends, ends[1:], strict=False):
        u, v = ruler(a, folds), ruler(b, folds)
        if min(u, v) <= p <= max(u, v):
            out.add(a + Q(p - u) * (b - a) / (v - u))
    return sorted(out)


def chalk(x, y):
    return x * x - y * y, 2 * x * y


def home(u, v, near):
    """The place with the numbers u, v that is nearer to the last place, or None if both are equally far."""
    r = hypot(u, v)
    x, y = sqrt((r + u) / 2), sqrt(max(r - u, 0) / 2)
    y = -y if v < 0 else y
    a, b = hypot(x - near[0], y - near[1]), hypot(x + near[0], y + near[1])
    return None if abs(a - b) < 1e-9 else (x, y) if a < b else (-x, -y)


def follow(path, start=(1, .5)):
    out = [start]
    for q in path:
        out.append(home(*q, out[-1]))
        if out[-1] is None:
            break
    return out


def walk(words, start=(.75, 1)):
    """The numbers on a walk in steps of a quarter, for example 'W3 S4'."""
    out = [start]
    for word in words.split():
        a, b = {'E': (1, 0), 'W': (-1, 0), 'N': (0, 1), 'S': (0, -1)}[word[0]]
        for _ in range(int(word[1:])):
            out.append((out[-1][0] + a / 4, out[-1][1] + b / 4))
    return out[1:]


def solve(t, r):
    (a, b), (c, d) = t
    det = a * d - b * c
    return Q(r[0] * d - b * r[1], 1) / det, Q(a * r[1] - r[0] * c, 1) / det


def height(x, y):
    return 1200 + 100 * (3 * x - x ** 3 + 3 * y - y ** 3)


if __name__ == '__main__':
    assert [holes(p) for p in PINS] == [[4], [6, 14], [8, 12, 16], [10, 18], [21]]
    assert ruler(LONG) == 16 and [ruler(s) for s in (8, 12, 16)] == [8, 8, 8]
    # an odd number of holes for any folds, if the pin misses the creases and stands between the two ends
    for folds in ((10, 14), (7, 9, 15, 20), (5, 8, 9, 13, 20), (12, 16, 18)):
        creases = {ruler(f, folds) for f in folds}
        lo, hi = sorted((ruler(0, folds), ruler(LONG, folds)))
        for k in range(10 * lo + 1, 10 * hi):
            p = Q(2 * k + 1, 20)
            if p not in creases and lo < p < hi:
                assert len(holes(p, folds)) % 2 == 1
    # once round 0 leads to the other rock, twice round leads home, and a round beside 0 leads home
    r = Q(5, 4)
    a0 = 2 * pi * .147583617650433  # the direction of (0.75, 1)
    assert isclose(r * cos(a0), .75) and isclose(float(r) * sin(a0), 1)
    ring = [(1.25 * cos(a0 + k * pi / 4), 1.25 * sin(a0 + k * pi / 4)) for k in range(1, 17)]
    w = follow(ring)
    assert isclose(w[8][0], -1) and isclose(w[8][1], -.5) and isclose(w[16][0], 1) and isclose(w[16][1], .5)
    assert all(isclose(hypot(*p), sqrt(1.25)) for p in w)
    side = walk('E5 S12 W5 N12')
    e = follow(side)
    assert side[-1] == (.75, 1) and isclose(e[-1][0], 1) and isclose(e[-1][1], .5)
    square = walk('W7 S8 E7 N8')
    e = follow(square)
    assert len(square) == 30 and square[-1] == (.75, 1) and isclose(e[-1][0], -1) and isclose(e[-1][1], -.5)
    e = follow(walk('W3 S4'))
    assert e[-1] is None
    # the mirror: the line along the arrow (2x, 4y) cuts the long axis at half of x
    for x in (.5, 1, 1.5):
        y = sqrt((3 - x * x) / 2)
        assert isclose(x - y * 2 * x / (4 * y), x / 2)
    assert [round(5 * sqrt((3 - x * x) / 2), 1) for x in (0, .5, 1, 1.5)] == [6.1, 5.9, 5, 3.1] and round(5 * sqrt(3), 1) == 8.7
    # puzzles
    assert chalk(2, 1) == chalk(-2, -1) == (3, 4)
    assert 600 * .75 ** 22 > 1 > 600 * .75 ** 23
    assert solve(((3, 1), (2, 1)), (Q(1, 10), Q(1, 10))) == (0, Q(1, 10))
    assert 1 + 2 + 4 == 7 and Q(-(2 * 1 + 2), 1 + 2 * 2) == Q(-4, 5)
    assert isclose(3 * (7 / 3), 7) and round(sqrt(7 / 3), 2) == 1.53 and round(2 * sqrt(7 / 3), 2) == 3.06
    s = solve(((1, 1), (6, 3)), (-1, -2))
    assert s == (Q(1, 3), Q(-4, 3)) and sum(s) + 1 == 0 and 6 * s[0] + 3 * s[1] + 2 == 0
    assert [(x ** 3 - 3 * x, 6 * x) for x in (1, -1)] == [(-2, 6), (2, -6)]
    a = Q(2)
    way = [a]
    for _ in range(3):
        h = solve(((2 * a, -1), (-1, 2 * a)), (a - a * a, a - a * a))
        assert h[0] == h[1]
        a += h[0]
        way.append(a)
    assert way[:3] == [2, Q(4, 3), Q(16, 15)] and float(way[3]) - 1 < .004
    assert height(1, 0) == 1400 and height(.5, .5) == 1475 and height(1, 1) == 1600
    print('sums of the workshop of N2 8 are right')
