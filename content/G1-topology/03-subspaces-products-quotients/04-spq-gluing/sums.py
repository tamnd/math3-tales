"""The sums of G1 3.4: two small worlds side by side, two bowls, patterns for a needle, a hat, and a road with two inns at milestone 0."""
from itertools import combinations, product
from math import cos, isclose, pi, sin, sqrt

SMALL = ('', 'a', 'ab')                 # the open sets of the small world
PLACE = 0.6                             # a place on a flat bowl, on the line y = 0
REACH = ((1, 1), (0.1, 1), (0.1, 0.01))  # how far the pieces of road of Alice and Oliver reach


def subsets(points):
    points = sorted(points)
    return [frozenset(c) for k in range(len(points) + 1) for c in combinations(points, k)]


def is_topology(points, opens):
    return frozenset() in opens and frozenset(points) in opens and all(u | v in opens and u & v in opens for u in opens for v in opens)


def side_by_side(left, right):
    """The open sets of the disjoint union: an open set of each part. A point is (0, x) or (1, y)."""
    return {frozenset((0, x) for x in u) | frozenset((1, y) for y in v) for u in left for v in right}


def quotient(opens, q):
    return {v for v in subsets(set(q.values())) if frozenset(x for x in q if q[x] in v) in opens}


def glued(points, pairs):
    name = {p: p for p in points}
    for a, b in pairs:
        old, new = name[a], name[b]
        name = {p: new if c == old else c for p, c in name.items()}
    return name


def height(x, y=0.0):
    """The height of the upper bowl over the place (x, y) of its flat pattern. The lower bowl has minus this height."""
    return sqrt(max(0.0, 1 - x * x - y * y))


def two_strips(n=6):
    """Cut the sheet of the Klein bottle at one quarter and at three quarters of its height. Give back for each piece the sides and the edges."""
    cells = [(x, y, s) for x in range(n) for y in range(4) for s in (0, 1)]      # rows 0 to 3, two faces
    pairs = [((x, y, s), (x + 1, y, s)) for x, y, s in cells if x + 1 < n]
    pairs += [((x, 1, s), (x, 2, s)) for x in range(n) for s in (0, 1)]          # the middle band is one piece
    pairs += [((x, 3, s), (x, 0, s)) for x in range(n) for s in (0, 1)]          # top on bottom, arrows alike
    pairs += [((n - 1, y, s), (0, 3 - y, 1 - s)) for y in range(4) for s in (0, 1)]  # right on left, one arrow turned
    name = glued(cells, pairs)
    sides = [len({name[c] for c in cells if c[1] in rows}) for rows in ((1, 2), (0, 3))]
    cuts = [(x, line, rows) for x in range(n) for line in (1, 3) for rows in ('middle', 'outer')]
    pairs = [((x, k, r), (x + 1, k, r)) for x, k, r in cuts if x + 1 < n] + [((n - 1, k, r), (0, 4 - k, r)) for k in (1, 3) for r in ('middle', 'outer')]
    name = glued(cuts, pairs)
    edges = [len({name[c] for c in cuts if c[2] == r}) for r in ('middle', 'outer')]
    return sides, edges


if __name__ == '__main__':
    small = {frozenset(u) for u in SMALL}
    both = side_by_side(small, small)
    points = {(k, x) for k in (0, 1) for x in 'ab'}
    assert len(small) == 3 and len(both) == 9 and len(points) == 4 and is_topology(points, both)
    left = frozenset(p for p in points if p[0] == 0)
    assert left in both and points - left in both            # each copy is open and closed
    # the two bowls: the place 0.6 has the heights 0.8 and -0.8, and only the rim has one height
    assert isclose(height(PLACE), 0.8) and height(1) == 0 and height(0) == 1
    grid = [(x / 20, y / 20) for x in range(-20, 21) for y in range(-20, 21) if x * x + y * y <= 400]
    for x, y in grid:
        assert (height(x, y) == -height(x, y)) == (round(400 * (x * x + y * y)) == 400)
        assert isclose(x * x + y * y + height(x, y)**2, 1)
    # two rings that touch: circles of radius 1 about (-1, 0) and (1, 0) have only (0, 0) in common
    assert [(x, y) for x, y in product(range(-20, 21), repeat=2) if (x + 10)**2 + y * y == 100 == (x - 10)**2 + y * y] == [(0, 0)]
    # a rim that goes twice round a ring: two points of the rim meet when they are opposite
    rim = [(round(cos(4 * pi * k / 24), 9) + 0.0, round(sin(4 * pi * k / 24), 9) + 0.0) for k in range(24)]
    assert all((rim[i] == rim[j]) == (j - i == 12) for i, j in combinations(range(24), 2))
    # the hat pressed flat: (p, t) goes to (1 - t) p, and only the points of the top rim meet
    flat = {}
    for k, t in product(range(12), range(9)):
        p = tuple(round((1 - t / 8) * w(2 * pi * k / 12), 9) + 0.0 for w in (cos, sin))
        flat.setdefault(p, set()).add((k, t))
    assert [len(v) for v in flat.values() if len(v) > 1] == [12] and flat[(0.0, 0.0)] == {(k, 8) for k in range(12)}
    # the Klein bottle is two strips with one side and one edge each, sewn along that edge
    assert two_strips() == ([1, 1], [1, 1])
    # the road with two inns, as a small world: West and east of 0 are open points, twice, and only 0 is not glued
    line = {u for u in subsets('w0e') if '0' not in u or u == frozenset('w0e')}
    q = {(k, x): x if x != '0' else f'inn{k}' for k in (0, 1) for x in 'w0e'}
    inns = quotient(side_by_side(line, line), q)
    assert is_topology(set(q.values()), inns)
    assert all(u & v for u in inns for v in inns if 'inn0' in u and 'inn1' in v)
    assert frozenset(q.values()) - {'inn0'} in inns                        # one inn alone is a closed set
    assert frozenset({'inn0', 'w', 'e'}) in inns and frozenset({'inn0'}) not in inns
    # the pieces of road: what both have reaches as far as the shorter one
    assert [min(r) for r in REACH] == [1, 0.1, 0.01]
    assert all(any(1 / n < r for n in range(1, 200)) for r in (1, 0.1, 0.01)) and 1 / 101 < 0.01
    # that Y is a closed part of the sewn space and X without A an open part, if A is closed: 3.4 of the handbook, stated there and not proved
    print('ok')
