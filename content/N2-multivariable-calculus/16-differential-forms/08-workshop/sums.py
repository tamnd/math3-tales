"""The numbers of the workshop of N2 Chapter 16: the walked tea box, the spoon at the mug, the lamp and its shadows, and the puzzles."""
from itertools import combinations
from math import acos, atan2, cos, hypot, isclose, pi, radians, sin

# The six sides of the box: (direction, 0 or 1) -> (corner, right, up), chosen so that right x up points outward
NET = {
    (0, 1): ((1, 0, 0), (0, 1, 0), (0, 0, 1)), (0, 0): ((0, 1, 0), (0, -1, 0), (0, 0, 1)), (1, 0): ((0, 0, 0), (1, 0, 0), (0, 0, 1)),
    (1, 1): ((1, 1, 0), (-1, 0, 0), (0, 0, 1)), (2, 1): ((1, 0, 1), (0, 1, 0), (-1, 0, 0)), (2, 0): ((0, 0, 0), (0, 1, 0), (1, 0, 0)),
}
FRONT, BACK, LEFT, RIGHT, TOP, BOTTOM = NET
CASES = {'one': (FRONT,), 'neighbours': (FRONT, RIGHT), 'opposite': (FRONT, BACK), 'corner': (FRONT, RIGHT, TOP),
         'bow': (FRONT, TOP, BACK), 'open': (FRONT, BACK, LEFT, RIGHT, BOTTOM)}


def add(a, b):
    return tuple(p + q for p, q in zip(a, b, strict=True))


def corners(side):
    a, u, v = NET[side]
    return [a, add(a, u), add(add(a, u), v), add(a, v)]


def walk(side):
    """The four rods of a side as (from, to), counterclockwise seen from outside."""
    c = corners(side)
    return [(c[k], c[(k + 1) % 4]) for k in range(4)]


def kept(sides):
    """The arrows that are left over when the walks round the given sides are added."""
    arrows = [a for s in sides for a in walk(s)]
    return [(p, q) for p, q in arrows if (q, p) not in arrows]


RODS = sorted({(min(p, q), max(p, q)) for s in NET for p, q in walk(s)})

# The ways of the spoon, seen from above, with the mug at (0, 0) and its radius 0.42. Each is a function of w from 0 to 1
MUG = .42
TWIN = (-2.3, 0)  # the second mug of the last question stands in the other bow of way C
WAYS = {
    'A': lambda w: (1.2 * cos(2 * pi * w), 1.0 * sin(2 * pi * w)),
    'B': lambda w: (1.75 + .8 * cos(2 * pi * w + pi), 1.0 * sin(2 * pi * w + pi)),
    'C': lambda w: (-1.15 + 1.95 * sin(2 * pi * w), -.95 * sin(4 * pi * w)),
    'D': lambda w: ((1.3 + .5 * cos(2 * pi * w)) * cos(4 * pi * w), (1.3 + .5 * cos(2 * pi * w)) * .85 * sin(4 * pi * w)),
}


def turns(way, mug=(0, 0), n=2000):
    """How many whole turns the spoon makes that points at the mug all the time."""
    total, last = 0, None
    for k in range(n + 1):
        x, y = way(k / n)
        a = atan2(mug[1] - y, mug[0] - x)
        if last is not None:
            total += (a - last + pi) % (2 * pi) - pi
        last = a
    return total / (2 * pi)


def dark(x, y, lamps, r=1.0):
    """True if no lamp lights the place (x, y): each straight way meets the mug of radius r round (0, 0)."""
    def blocked(a, b):
        dx, dy = x - a, y - b
        w = max(0, min(1, -(a * dx + b * dy) / (dx * dx + dy * dy)))
        return hypot(a + w * dx, b + w * dy) < r
    return all(blocked(*p) for p in lamps)


def round_lamps(n, d):
    return [(d * cos(2 * pi * k / n), d * sin(2 * pi * k / n)) for k in range(n)]


def strip(word, gone=''):
    """The string after the fingers in `gone` are pulled out: a small letter is one round, a capital the same round backwards."""
    out = []
    for c in word:
        if c.lower() in gone:
            continue
        if out and out[-1] == c.swapcase():
            out.pop()
        else:
            out.append(c)
    return ''.join(out)


FINGER = 1.15  # the two fingers stand at (-1.15, 0) and (1.15, 0)


def string(n=24):
    """The string of puzzle 9 in four parts: left, right, left backwards, right backwards. A smooth line through a few places."""
    def spot(side, a, r):
        return side * FINGER + r * cos(radians(a)), r * sin(radians(a))
    parts = [
        [(-.25, -1.5), (-.38, -.95), (-.48, -.3), *(spot(-1, a, .5) for a in (45, 90, 135, 180, 225, 270)), (0, -.5)],
        [*(spot(1, a, .5) for a in (270, 315, 360, 405, 450, 495)), (.45, .1), (0, -.5), (-.5, -.78)],
        [*(spot(-1, a, .86) for a in (270, 225, 180, 135, 90)), (0, .86)],
        [*(spot(1, a, .86) for a in (90, 45, 0, -45, -90)), (.3, -1.05), (0, -1.5)]]
    knots = [p for part in parts for p in part]
    line, out, k = [knots[0], *knots, knots[-1]], [], 0
    for part in parts:
        pts = []
        for _ in part:
            k += 1
            if k + 2 < len(line):
                a, b, c, d = line[k - 1:k + 3]
                for w in (j / n for j in range(n + 1)):
                    pts.append(tuple(
                        .5 * (2 * q + (r - p) * w + (2 * p - 5 * q + 4 * r - s) * w**2 + (3 * q - p - 3 * r + s) * w**3)
                        for p, q, r, s in zip(a, b, c, d, strict=True)))
        out.append(pts)
    return out


def mid(f, a=0., b=1., n=400):
    return (b - a) * sum(f(a + (b - a) * (k + .5) / n) for k in range(n)) / n


if __name__ == '__main__':
    assert len(RODS) == 12 and not kept(NET)
    assert {k: len(kept(v)) for k, v in CASES.items()} == {'one': 4, 'neighbours': 6, 'opposite': 8, 'corner': 6, 'bow': 8, 'open': 4}
    found = {n: {len(kept(c)) for c in combinations(NET, n)} for n in range(7)}
    assert found == {0: {0}, 1: {4}, 2: {6, 8}, 3: {6, 8}, 4: {6, 8}, 5: {4}, 6: {0}}
    for n in range(7):  # a choice and the rest keep the same rods, with the arrows against each other
        for c in combinations(NET, n):
            rest = [s for s in NET if s not in c]
            assert {(q, p) for p, q in kept(c)} == set(kept(rest))
    assert set(kept(CASES['open'])) == {(q, p) for p, q in walk(TOP)}
    # the spoon
    assert [round(turns(WAYS[k]), 6) for k in 'ABCD'] == [1, 0, 1, 2] and round(turns(WAYS['C'], TWIN), 6) == -1
    assert all(hypot(*w(k / 500)) > MUG + .2 for w in WAYS.values() for k in range(501))
    assert all(hypot(WAYS['C'](k / 500)[0] - TWIN[0], WAYS['C'](k / 500)[1]) > MUG + .2 for k in range(501))
    # the lamp: two leave a dark corner at the mug, three at 2.5 radii do not
    ring = [(s * cos(radians(a)), s * sin(radians(a))) for s in (1.001, 1.02, 1.1, 1.3, 2, 4, 8) for a in range(0, 360, 2)]
    for d in (1.5, 2, 5, 20):
        assert dark(0, 1.0001, round_lamps(2, d)) and any(dark(*p, round_lamps(1, d)) for p in ring)
    assert not any(dark(*p, round_lamps(3, 2.5)) for p in ring) and isclose(acos(1 / 2), pi / 3)
    assert any(dark(*p, round_lamps(3, 1.8)) for p in ring)
    # puzzle 1: x y dx + x^2 dy round the bed of 2 by 1
    assert isclose(0 + 4 - mid(lambda x: x, 0, 2), 2) and isclose(mid(lambda x: x, 0, 2), 2)
    # puzzle 2: (dx + 2 dy) ^ (3 dx + dy)
    assert 1 * 1 - 2 * 3 == -5
    # puzzle 4: x dx + y dy on the tray, with the steps dr and dtheta
    for r, a in ((1, .3), (2.5, 2)):
        x, y = r * cos(a), r * sin(a)
        assert isclose(x * cos(a) + y * sin(a), r) and isclose(-x * r * sin(a) + y * r * cos(a), 0, abs_tol=1e-12)
    # puzzle 6: a third of the stream (x, y, z) through the globe, and through the skin of the box a b c
    assert isclose(4 * pi * 2**2 * 2 / 3, 4 / 3 * pi * 2**3) and isclose(2 * 3 * 5 / 3 * 3, 30)
    # puzzle 7: the stream (x, y, z) through the half globe is its area, and 3 times the space under it
    assert isclose(2 * pi, 3 * (2 * pi / 3))
    # puzzle 9: left, right, left back, right back
    assert strip('lrLR') == 'lrLR' and strip('lrLR', 'l') == strip('lrLR', 'r') == '' and strip('lr', 'l') == 'r'
    line = [p for part in string() for p in part]
    word = ''
    for (x, y), (z, w) in zip(line, line[1:], strict=False):  # each crossing of the line straight up from a finger
        for name, c in (('l', -FINGER), ('r', FINGER)):
            if (x - c) * (z - c) < 0 or (x - c != 0 and z == c):
                if y > 0 and w > 0:
                    word += name if z < x else name.upper()
    assert word == 'lrLR' and all(hypot(x - c, y) > .3 for x, y in line for c in (-FINGER, FINGER))
    print('ok')
