"""The sets of G1 3.1: four houses, a string with two ends, an extra bead, and a string that is laid round a ring."""
from fractions import Fraction as F
from itertools import combinations
from math import cos, pi, sin

HOUSES = frozenset({1, 2, 3, 4})
HAMLET = [frozenset(s) for s in ((), (1,), (1, 2), (3, 4), (1, 3, 4), (1, 2, 3, 4))]
FENCE = frozenset({2, 3, 4})
HALF, QUARTER = F(1, 2), F(1, 4)


def is_topology(space, family):
    """The axioms, checked on all families of a finite list of sets. For a finite list two sets at a time are sufficient."""
    family = set(family)
    return frozenset() in family and frozenset(space) in family and all(a | b in family and a & b in family for a in family for b in family)


def traces(family, piece):
    return {u & piece for u in family}


def closure(space, family, points):
    """The smallest closed set that contains the points: a closed set is what an open set leaves."""
    closed = [space - u for u in family]
    return frozenset.intersection(*[c for c in closed if points <= c])


def subsets(space):
    return [frozenset(c) for k in range(len(space) + 1) for c in combinations(sorted(space), k)]


def ring(t):
    """The place on the ring of the point t of the string [0, 1). One full turn is 1."""
    return cos(2 * pi * t), sin(2 * pi * t)


def open_in(piece, points, grid):
    """A test on a grid of numbers: each point of the set has some room, that is, its next residents of the piece are in the set too."""
    residents = [x for x in grid if piece(x)]
    return all(all(points(y) for y in residents if abs(y - x) <= F(1, 1000)) for x in residents if points(x) and x in COARSE)


COARSE = {F(k, 20) for k in range(-20, 61)}

if __name__ == '__main__':
    # the hamlet
    assert is_topology(HOUSES, HAMLET) and len(set(HAMLET)) == 6
    left = traces(HAMLET, FENCE)
    assert left == {frozenset(), frozenset({2}), frozenset({3, 4}), FENCE} and is_topology(FENCE, left)
    assert frozenset({2}) not in HAMLET and FENCE not in HAMLET
    # union and crossing go through the scissors, for each topology that is made of these sets and for each piece
    for piece in subsets(HOUSES):
        assert is_topology(piece, traces(HAMLET, piece))
        for u in HAMLET:
            for v in HAMLET:
                assert (u & piece) | (v & piece) == (u | v) & piece and (u & piece) & (v & piece) == (u & v) & piece
        # closed sets of the piece are the traces of closed sets, and closures leave traces
        assert {piece - t for t in traces(HAMLET, piece)} == {(HOUSES - u) & piece for u in HAMLET}
        for b in subsets(piece):
            assert closure(piece, traces(HAMLET, piece), b) == closure(HOUSES, HAMLET, b) & piece
        # a piece that is open in the hamlet: its open sets are the open sets of the hamlet that lie in it
        same = traces(HAMLET, piece) == {u for u in HAMLET if u <= piece}
        assert same == (piece in HAMLET)
        # the pond in the garden: cut twice or cut once
        for pond in subsets(piece):
            assert traces(traces(HAMLET, piece), pond) == traces(HAMLET, pond)
    assert traces(HAMLET, frozenset({1, 3})) == set(subsets({1, 3}))   # question 1

    # the string with two ends, on a fine grid with the room 1/1000
    fine = sorted({x + d for x in COARSE for d in (F(-1, 1000), F(0), F(1, 1000))})
    line, string = (lambda x: True), (lambda x: 0 <= x <= 1)
    cases = {  # set: open in the line, open in the string
        'start': (lambda x: 0 <= x < HALF, False, True), 'middle': (lambda x: QUARTER < x < 3 * QUARTER, True, True),
        'to half': (lambda x: 0 <= x <= HALF, False, False), 'whole': (lambda x: 0 <= x <= 1, False, True)}
    for test, in_line, in_string in cases.values():
        assert open_in(line, test, fine) == in_line and open_in(string, test, fine) == in_string
    assert all((-HALF < x < HALF and string(x)) == (0 <= x < HALF) for x in fine)          # (-1/2, 1/2) crossed with [0, 1]
    # [0, 1] and the bead 2
    bead = lambda x: 0 <= x <= 1 or x == 2                                                 # noqa: E731
    assert open_in(bead, lambda x: x == 2, fine) and open_in(bead, string, fine)
    # the points 1/n and 0: round 1/n there is room without a neighbour, and round 0 there is none
    for n in range(1, 200):
        assert F(1, n) - F(1, n + 1) == F(1, n * (n + 1))
        assert F(1, n * (n + 1)) > 0 and F(1, 1000 + n) < F(1, 1000)
    # the ring: the end of the string comes next to its start, so [0, 1/4) is not what an open set of the plane leaves
    x, y = ring(0.95)
    assert (x - 1) ** 2 + y ** 2 < 0.32 ** 2 < 1.4 ** 2 < (ring(0.25)[0] - 1) ** 2 + ring(0.25)[1] ** 2 and ring(0) == (1, 0)
    assert abs(ring(0.25)[0]) < 1e-12 and abs(ring(0.25)[1] - 1) < 1e-12
    print('ok')
