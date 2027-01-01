"""The numbers of the workshop of D11 Chapter 4: the star of coins, the walk on the floor, the eight hooks and the puzzles."""
import random
from itertools import combinations, permutations, product
from math import cos, dist, pi, sin

# the first experiment: five coins round one, at different distances from it, in centimetres
RAYS = [5.0, 5.2, 5.4, 5.6, 5.8]
STAR = [(0, 0)] + [(d * cos(pi / 2 - 2 * pi * k / 5), d * sin(pi / 2 - 2 * pi * k / 5)) for k, d in enumerate(RAYS)]

# the second experiment: ten places, three lines at each
PLACES = {'K': (1, 0), 'L': (5, 1), 'M': (11, 5), 'N': (9, 0), 'O': (9, 5), 'P': (2, 3), 'Q': (10, 3), 'R': (8, 2), 'S': (5, 3), 'T': (12, 2)}
LINES = ['KL', 'KN', 'KP', 'LN', 'LP', 'MO', 'MQ', 'MT', 'NT', 'OR', 'OS', 'PS', 'QR', 'QT', 'RS']
WALKS = {'N, L, P, K': 4, 'K, N, T, M, O, R, Q': 5, 'K, L, N, T, M, Q, R, O, S, P': 10}         # a walk and the largest ring that its last place closes

# the third experiment: four red and four blue hooks. All sums are made with the rounded lengths of the table.
RED = {1: (1, 5), 2: (1, 3), 3: (9, 4), 4: (11, 6)}
BLUE = {'A': (10, 0), 'B': (2, 1), 'C': (13, 5), 'D': (6, 4)}
LONG = {(r, b): round(dist(p, q), 1) for r, p in RED.items() for b, q in BLUE.items()}
START = 'CDBA'

# the heights for puzzle 2, three rows of four
HEIGHTS = [[150, 168, 163, 155], [144, 159, 154, 147], [149, 146, 152, 170]]


def hats(rows):
    """The places (row, column) of the red hat and of the blue hat."""
    cols = list(zip(*rows, strict=True))
    red, blue = min(max(r) for r in rows), max(min(c) for c in cols)
    return [next((i, j) for i, r in enumerate(rows) for j, v in enumerate(r) if v == w) for w in (red, blue)]


def side(p, q, r):
    return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])


def cross(p, q, r, s):
    return side(p, q, r) * side(p, q, s) < 0 and side(r, s, p) * side(r, s, q) < 0


def crossings(way):
    return [(r, s) for r, s in combinations(RED, 2) if cross(RED[r], BLUE[way[r - 1]], RED[s], BLUE[way[s - 1]])]


def length(way):
    return round(sum(LONG[r, b] for r, b in zip(RED, way, strict=True)), 1)


def exchange(way, r, s):
    new = list(way)
    new[r - 1], new[s - 1] = new[s - 1], new[r - 1]
    return ''.join(new)


WAYS = [''.join(w) for w in permutations('ABCD')]


def net():
    around = {p: set() for p in PLACES}
    for a, b in LINES:
        around[a].add(b)
        around[b].add(a)
    return around


def stuck(around):
    """All walks that use no place twice and cannot go on."""
    def go(way):
        free = around[way[-1]] - set(way)
        if not free:
            yield way
        for m in sorted(free):
            yield from go(way + m)
    for start in around:
        yield from go(start)


def ring(around, way):
    return len(way) - min(way.index(m) for m in around[way[-1]])


def nearest(points, k):
    return min((j for j in range(len(points)) if j != k), key=lambda j: dist(points[k], points[j]))


if __name__ == '__main__':
    # the star: each of the five has the middle as its nearest, and all distances are different
    assert all(nearest(STAR, k) == 0 for k in range(1, 6))
    d = sorted(dist(p, q) for p, q in combinations(STAR, 2))
    assert all(b - a > .05 for a, b in zip(d, d[1:], strict=False)) and min(dist(p, q) for p, q in combinations(STAR[1:], 2)) > 5.9
    rng = random.Random(4)
    for _ in range(3000):
        pts = [(rng.random(), rng.random()) for _ in range(rng.randint(3, 14))]
        hit = [nearest(pts, k) for k in range(len(pts))]
        assert max(hit.count(k) for k in range(len(pts))) <= 5
    # the walks
    around = net()
    assert all(len(v) == 3 for v in around.values()) and len(LINES) == 15
    assert not [1 for a, b in combinations(LINES, 2) if not set(a) & set(b) and cross(*(PLACES[c] for c in a + b))]
    walks = list(stuck(around))
    assert min(map(len, walks)) == 4 and max(map(len, walks)) == 10
    assert min(ring(around, w) for w in walks) == 4
    for words, size in WALKS.items():
        w = words.replace(', ', '')
        assert w in walks and ring(around, w) == size
    # the eight hooks
    assert not any(side(p, q, r) == 0 for p, q, r in combinations([*RED.values(), *BLUE.values()], 3))
    table = {w: (length(w), len(crossings(w))) for w in WAYS}
    assert len(table) == 24 and table['CDBA'] == (30.8, 1) and crossings('CDBA') == [(1, 4)]
    assert exchange('CDBA', 1, 4) == 'ADBC' and table['ADBC'] == (25.2, 2) and crossings('ADBC') == [(1, 2), (1, 3)]
    assert exchange('ADBC', 1, 3) == 'BDAC' and table['BDAC'] == (15.5, 1) and crossings('BDAC') == [(1, 2)]
    assert exchange('BDAC', 1, 2) == 'DBAC' and table['DBAC'] == (13.6, 0)
    assert exchange('ADBC', 1, 2) == 'DABC' and crossings('DABC') == [(2, 3)] and exchange('DABC', 2, 3) == 'DBAC'
    assert {w for w in WAYS if not crossings(w)} == {'DBAC', 'ABDC', 'ABCD'} and table['ABDC'][0] == 17.7 and table['ABCD'][0] == 22.0
    assert sorted(WAYS, key=length)[:2] == ['DBAC', 'BDAC']
    for w in WAYS:
        assert all(length(exchange(w, *p)) < length(w) for p in crossings(w))
    # puzzle 2: the example of the picture, and that blue is never the taller one
    (a, b), (c, d) = hats(HEIGHTS)
    assert (HEIGHTS[a][b], HEIGHTS[c][d], HEIGHTS[a][d]) == (159, 152, 154) and len({v for r in HEIGHTS for v in r}) == 12
    for _ in range(2000):
        v = rng.sample(range(100), 12)
        rows = [v[:4], v[4:8], v[8:]]
        (a, b), (c, d) = hats(rows)
        assert rows[c][d] <= rows[a][d] <= rows[a][b]
    # puzzle 7: no whole numbers but 0
    assert [t for t in product(range(40), range(40), range(40)) if t[0] ** 2 + t[1] ** 2 == 3 * t[2] ** 2] == [(0, 0, 0)]
    assert {x * x % 3 for x in range(9)} == {0, 1}
    # puzzle 8: in each net with three lines or more at each place there is an even ring (the net of the second experiment)
    for w in walks:
        back = sorted(len(w) - 1 - w.index(m) for m in around[w[-1]])
        assert any(k % 2 == 0 for k in (back[1] + 1, back[2] + 1, back[2] - back[1] + 2))
