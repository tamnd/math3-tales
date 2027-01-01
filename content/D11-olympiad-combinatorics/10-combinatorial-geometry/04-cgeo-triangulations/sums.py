"""The sums of D11 10.4: the crooked store room, its strings, its three colours and its lamps. Whole numbers only, except in light()."""
import os
import sys
from collections import Counter
from functools import lru_cache
from itertools import combinations
from math import atan2, cos, pi, sin

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from wall import turn

ROOM = [(6, 1), (3, 5), (10, 4), (11, 8), (6, 6), (0, 7), (3, 3), (0, 0), (11, 0), (14, 2), (14, 8), (11, 3)]   # corners 1 to 12, against the clock
COMB = [(0, 0), (14, 0), (13, 5), (12, 1), (10, 1), (9, 5), (8, 1), (6, 1), (5, 5), (4, 1), (2, 1), (1, 5)]
ROUND = [(4, 0), (6, 0), (8, 1), (9, 3), (9, 5), (8, 7), (6, 8), (4, 8), (2, 7), (1, 5), (1, 3), (2, 1)]
COMB_LAMPS = (1, 4, 7, 10)
THIRDS = [(1, 4, 7, 10), (2, 5, 8, 11), (3, 6, 9, 12)]
FIRST = 4            # the corner with Hadrisk's only lamp
FINE = 8             # test points for each square and direction


def walls(room):
    """Each corner with the next one."""
    return [(p, room[(k + 1) % len(room)]) for k, p in enumerate(room)]


def within(room, q):
    c = False
    for a, b in walls(room):
        if (a[1] > q[1]) != (b[1] > q[1]) and (turn(a, b, q) > 0) == (b[1] > a[1]):
            c = not c
    return c


def scaled(room):
    return [(x * 1000, y * 1000) for x, y in room]


def floor(room):
    """Test points on a fine grid inside the room, none of them in line with two corners by accident of the grid."""
    big, step = scaled(room), 1000 // FINE
    xs, ys = [p[0] for p in big], [p[1] for p in big]
    field = [(x + 37, y + 61) for x in range(min(xs), max(xs), step) for y in range(min(ys), max(ys), step)]
    return [q for q in field if within(big, q)]


def sees(room, k, q):
    """Does a lamp in corner k (from 0) light the point q? The way from the corner to q starts into the room and crosses no wall."""
    big, n = scaled(room), len(room)
    v, after, before = big[k], big[(k + 1) % n], big[k - 1]
    if turn(before, v, after) > 0:
        if not (turn(v, after, q) > 0 and turn(v, q, before) > 0):
            return False
    elif turn(v, before, q) > 0 and turn(v, q, after) > 0:
        return False
    for i in range(n):
        a, b = big[i], big[(i + 1) % n]
        if k not in (i, (i + 1) % n) and turn(v, q, a) * turn(v, q, b) < 0 and turn(a, b, v) * turn(a, b, q) < 0:
            return False
    return True


def lit(room):
    points = floor(room)
    return len(points), [frozenset(i for i, q in enumerate(points) if sees(room, k, q)) for k in range(len(room))]


def dark(table, lamps):
    """How many test points stay dark. The corners are numbered from 1."""
    return table[0] - len(frozenset().union(*(table[1][k - 1] for k in lamps)))


def diagonal(room, i, j):
    """Is the string from corner i to corner j (from 0) inside the room, touching no other corner?"""
    n = len(room)
    if (i - j) % n in (1, n - 1):
        return False
    a, b = room[i], room[j]
    for k in range(n):
        p, q = room[k], room[(k + 1) % n]
        if k not in (i, j) and turn(a, b, p) == 0 and min(a, b) < p < max(a, b):
            return False
        if turn(a, b, p) == turn(a, b, q) == 0:
            continue
        if not {i, j} & {k, (k + 1) % n} and turn(a, b, p) * turn(a, b, q) <= 0 and turn(p, q, a) * turn(p, q, b) <= 0:
            return False
    return within([(2 * x, 2 * y) for x, y in room], (a[0] + b[0], a[1] + b[1]))


def triangulations(room):
    """All ways to cut the room into triangles, as lists of triples of corners from 0."""
    n = len(room)

    @lru_cache(None)
    def part(i, j):
        if j - i < 2:
            return [()]
        ways = []
        for k in range(i + 1, j):
            if (k - i == 1 or diagonal(room, i, k)) and (j - k == 1 or diagonal(room, k, j)) and turn(room[i], room[k], room[j]) > 0:
                ways += [a + ((i, k, j),) + b for a in part(i, k) for b in part(k, j)]
        return ways
    return part(0, n - 1)


def strings(way, n=12):
    return sorted({e for t in way for e in combinations(sorted(t), 2) if (e[1] - e[0]) % n not in (1, n - 1)})


def colours(way, start=0):
    """Three colours, from one triangle to the next across a string: each new corner is forced."""
    c = {k: i for i, k in enumerate(way[start])}
    order, left = [way[start]], [t for t in way if t != way[start]]
    while left:
        t = next(t for t in left if sum(k in c for k in t) == 2)
        new = next(k for k in t if k not in c)
        c[new] = 3 - sum(c[k] for k in t if k != new)
        order.append(t)
        left.remove(t)
    assert all({c[k] for k in t} == {0, 1, 2} for t in way)
    return c, order


def light(room, k):
    """The part of the room that a lamp in corner k (from 0) lights, as a polygon for the pictures."""
    n, v = len(room), room[k]
    a0 = atan2(room[(k + 1) % n][1] - v[1], room[(k + 1) % n][0] - v[0])
    wide = (atan2(room[k - 1][1] - v[1], room[k - 1][0] - v[0]) - a0) % (2 * pi)
    at = {0, wide}
    for j, p in enumerate(room):
        if j != k:
            a = (atan2(p[1] - v[1], p[0] - v[0]) - a0) % (2 * pi)
            at |= {b for b in (a - 1e-6, a, a + 1e-6) if 0 <= b <= wide}
    shape = [v]
    for a in sorted(at):
        dx, dy = cos(a0 + a), sin(a0 + a)
        best = None
        for i in range(n):
            p, q = room[i], room[(i + 1) % n]
            if k in (i, (i + 1) % n):
                if a in (0, wide) and (i == k) == (a == 0):
                    other = q if i == k else p
                    far = ((other[0] - v[0]) ** 2 + (other[1] - v[1]) ** 2) ** .5
                    best = far if best is None else min(best, far)
                continue
            ex, ey = q[0] - p[0], q[1] - p[1]
            d = dx * ey - dy * ex
            if abs(d) > 1e-12:
                t = ((p[0] - v[0]) * ey - (p[1] - v[1]) * ex) / d
                s = ((p[0] - v[0]) * dy - (p[1] - v[1]) * dx) / d
                if t > 1e-9 and -1e-12 <= s <= 1 + 1e-12 and (best is None or t < best):
                    best = t
        shape.append((v[0] + best * dx, v[1] + best * dy))
    return shape


WAYS = triangulations(ROOM)
SIZES = Counter(tuple(sorted(Counter(colours(w)[0].values()).values())) for w in WAYS)
assert len(WAYS) == 16 and SIZES == {(3, 4, 5): 10, (4, 4, 4): 6}
assert all(len(w) == 10 and len(strings(w)) == 9 for w in WAYS)


def long(a, b):
    return ((ROOM[a][0] - ROOM[b][0]) ** 2 + (ROOM[a][1] - ROOM[b][1]) ** 2) ** .5


def thin(way):
    """The smallest height of a triangle: the pictures take the way whose thinnest triangle is thickest."""
    return min(turn(*(ROOM[k] for k in t)) / max(long(a, b) for a, b in combinations(t, 2)) for t in way)


WAY = max((w for w in WAYS if 3 in Counter(colours(w)[0].values()).values()), key=thin)
START = next(i for i, t in enumerate(WAY) if 3 in t)          # the triangle at corner 4 is painted first
PAINT, ORDER = colours(WAY, START)
CLASSES = [sorted(k + 1 for k in PAINT if PAINT[k] == c) for c in range(3)]
LAMPS = min(CLASSES, key=len)

if __name__ == '__main__':
    print('strings', [(a + 1, b + 1) for a, b in strings(WAY)], 'classes', CLASSES, 'order', [tuple(k + 1 for k in t) for t in ORDER])
    table = lit(ROOM)
    print(table[0], 'points; dark for every third corner', [dark(table, t) for t in THIRDS], 'first lamp', dark(table, (FIRST,)))
    assert all(dark(table, t) for t in THIRDS) and dark(table, LAMPS) == 0
    pairs = list(combinations(range(1, 13), 2))
    assert len(pairs) == 66 and all(dark(table, p) for p in pairs)
    print('pairs, fewest dark', sorted((dark(table, p), p) for p in pairs)[:3])
    # the two cases of the proof
    assert diagonal(ROOM, 2, 4) and not diagonal(ROOM, 6, 8) and diagonal(ROOM, 7, 0)
    assert [k + 1 for k in range(12) if k not in (6, 7, 8) and all(turn(ROOM[a], ROOM[b], ROOM[k]) > 0 for a, b in ((7, 8), (8, 6), (6, 7)))] == [1]
    comb = lit(COMB)
    print(Counter(tuple(sorted(Counter(colours(w)[0].values()).values())) for w in triangulations(COMB)))
    assert {tuple(sorted(Counter(colours(w)[0].values()).values())) for w in triangulations(COMB)} == {(4, 4, 4)}
    assert all(dark(comb, t) for t in combinations(range(1, 13), 3)) and dark(comb, COMB_LAMPS) == 0
    tips = {3: (12997, 4980), 6: (8997, 4980), 9: (5003, 4980), 12: (1003, 4980)}
    assert {t: [k + 1 for k in range(12) if sees(COMB, k, q)] for t, q in tips.items()} == {3: [2, 3, 4], 6: [5, 6, 7], 9: [8, 9, 10], 12: [1, 11, 12]}
    # one or two corners more in the long wall, out of sight of every tip: four lamps are still needed
    for more in ([(7, -1)], [(6.5, -.5), (7.5, -.5)]):
        bent = COMB[:1] + more + COMB[1:]
        eyes = [{k for k in range(len(bent)) if sees(bent, k, q)} for q in tips.values()]
        assert all(len(e) == 3 for e in eyes) and len(set().union(*eyes)) == 12
    assert dark(lit(ROUND), (1,)) == 0
    print('ok')
