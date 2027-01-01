"""Sums for A2 11.5: a gauge tied to an arrow, sums of ties, the trace, a middle gauge, and rings of beads."""
from fractions import Fraction as Q
from itertools import product

GAUGE, ARROW = (3, 1), (1, 2)          # 3x + y, and the arrow (1, 2)
GAUGE2, ARROW2 = (1, 1), (1, -1)       # x + y, and the arrow (1, -1)
PUSHES = [(1, 0), (0, 1), (1, 1), (1, -3)]
OTHER = ((1, 4), (2, 3))               # a plate that is no single tie
RODS = ((1, 0), (1, 1))                # another choice of rods
BEADS = {'A': ((0, 1), (0, 0)), 'B': ((0, 0), (1, 0)), 'C': ((1, 0), (0, 0))}
TIES = {'A': ((0, 1), (1, 0)), 'B': ((1, 0), (0, 1)), 'C': ((1, 0), (1, 0))}
BIG, RANK = 40, 3


def read(g, v):
    return sum(a * b for a, b in zip(g, v, strict=True))


def tie(g, w):
    """The plate of the machine v -> g(v) w. Its columns belong to the pushes, its rows to the arrow."""
    return tuple(tuple(a * b for b in g) for a in w)


def put(m, v):
    return tuple(read(line, v) for line in m)


def times(m, n):
    return tuple(tuple(sum(m[i][k] * n[k][j] for k in range(len(n))) for j in range(len(n[0]))) for i in range(len(m)))


def add(m, n):
    return tuple(tuple(a + b for a, b in zip(r, s, strict=True)) for r, s in zip(m, n, strict=True))


def trace(m):
    return sum(m[i][i] for i in range(len(m)))


def rank2(m):
    if m[0][0] * m[1][1] != m[0][1] * m[1][0]:
        return 2
    return 1 if any(x for line in m for x in line) else 0


def in_rods(m, rods):
    """The plate of the same machine for other rods."""
    (a, c), (b, d) = rods
    det = Q(a * d - b * c)
    back = ((d / det, -b / det), (-c / det, a / det))
    return times(back, times(m, ((a, b), (c, d))))


PLATE = tie(GAUGE, ARROW)
SECOND = tie(GAUGE2, ARROW2)
SENT = [(v, read(GAUGE, v), tuple(read(GAUGE, v) * a for a in ARROW)) for v in PUSHES]
COLUMNS = (tie((1, 0), (1, 2)), tie((0, 1), (4, 3)))
RING = read(GAUGE, ARROW)
PLATE_RODS = in_rods(PLATE, RODS)
BOTH, BACK = times(SECOND, PLATE), times(PLATE, SECOND)


def ring(word):
    m = BEADS[word[0]]
    for c in word[1:]:
        m = times(m, BEADS[c])
    return trace(m)


def ring_by_ties(word):
    n = 1
    for k, c in enumerate(word):
        n *= read(TIES[c][0], TIES[word[(k + 1) % len(word)]][1])
    return n


if __name__ == '__main__':
    assert PLATE == ((3, 1), (6, 2)) and rank2(PLATE) == 1
    assert SENT == [((1, 0), 3, (3, 6)), ((0, 1), 1, (1, 2)), ((1, 1), 4, (4, 8)), ((1, -3), 0, (0, 0))]
    assert all(put(PLATE, v) == w for v, _, w in SENT)
    # the ticket of the two halves is the plate turned over
    assert tuple(zip(*PLATE, strict=True)) == ((3, 6), (1, 2)) == tuple(tuple(a * b for b in ARROW) for a in GAUGE)
    # a number crosses: gauge doubled, arrow halved
    assert tie((6, 2), (Q(1, 2), 1)) == PLATE and read((6, 2), (Q(1, 2), 1)) == RING == 5
    # columns
    assert COLUMNS == (((1, 0), (2, 0)), ((0, 4), (0, 3))) and add(*COLUMNS) == OTHER and rank2(OTHER) == 2
    assert read((1, 0), (1, 2)) + read((0, 1), (4, 3)) == 1 + 3 == trace(OTHER) == 4
    # other ties for the same plate give the same sum: rows in place of columns, and all small ties
    assert add(tie((1, 4), (1, 0)), tie((2, 3), (0, 1))) == OTHER and read((1, 4), (1, 0)) + read((2, 3), (0, 1)) == 4
    small = list(product(range(-2, 3), repeat=2))
    assert all(read(g, w) == trace(tie(g, w)) for g in small for w in small)
    # other rods
    assert PLATE_RODS == ((-3, -4), (6, 8)) and trace(PLATE_RODS) == 5
    assert put(PLATE, (1, 0)) == (3, 6) == tuple(-3 * a + 6 * b for a, b in zip(*RODS, strict=True))
    assert put(PLATE, (1, 1)) == (4, 8) == tuple(-4 * a + 8 * b for a, b in zip(*RODS, strict=True))
    # one after the other
    assert SECOND == ((1, 1), (-1, -1)) and read(GAUGE2, ARROW) == 3 and read(GAUGE, ARROW2) == 2
    assert BOTH == ((9, 3), (-9, -3)) == tuple(tuple(3 * x for x in line) for line in tie(GAUGE, ARROW2))
    assert BACK == ((2, 2), (4, 4)) == tuple(tuple(2 * x for x in line) for line in tie(GAUGE2, ARROW))
    assert put(SECOND, put(PLATE, (1, 0))) == (9, -9) == put(BOTH, (1, 0))
    assert trace(BOTH) == trace(BACK) == 6 == 3 * 2
    # rank 3 for a plate of 40 by 40
    assert BIG * BIG == 1600 and RANK * (BIG + BIG) == 240
    # rings
    assert all(tie(*TIES[c]) == BEADS[c] for c in 'ABC')
    for w in ('ABC', 'BCA', 'CAB'):
        assert ring(w) == ring_by_ties(w) == 1
    for w in ('BAC', 'ACB', 'CBA'):
        assert ring(w) == ring_by_ties(w) == 0
    # think about it
    assert tie((1, 2), (3, -1)) == ((3, 6), (-1, -2)) and read((1, 2), (3, -1)) == 1
    # no diagonal plate of size 3 with ones is a sum of two ties: tested on the clock with two hours
    ties3 = {tie(g, w) for g in product((0, 1), repeat=3) for w in product((0, 1), repeat=3)}
    one = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    assert not any(tuple(tuple(x % 2 for x in line) for line in add(a, b)) == one for a in ties3 for b in ties3)
    print('ok')
