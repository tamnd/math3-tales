"""Every number of A1 3.4 that a reader can check. mul(A, B) is the plate of: first B, then A."""
from fractions import Fraction as F
from itertools import product


def go(m, p):
    return m[0]*p[0]+m[1]*p[1], m[2]*p[0]+m[3]*p[1]


def mul(*ms):
    r = (1, 0, 0, 1)
    for m in ms:
        a, b, c, d = r
        r = a*m[0]+b*m[2], a*m[1]+b*m[3], c*m[0]+d*m[2], c*m[1]+d*m[3]
    return r


ONE, SWAP, TWICE, TURN, SQ = (1, 0, 0, 1), (0, 1, 1, 0), (2, 0, 0, 1), (0, -1, 1, 0), (0, -2, 1, 0)


def side(k):
    """The slide that lies: it adds k times the second number to the first."""
    return 1, k, 0, 1


def up(k):
    """The slide that stands: it adds k times the first number to the second."""
    return 1, 0, k, 1


# the three tools and the arrow (2, 3)
assert go(SWAP, (2, 3)) == (3, 2) and go(TWICE, (2, 3)) == (4, 3) and go(up(3), (2, 3)) == (2, 9) and go(side(3), (2, 3)) == (11, 3)

# three slides for the two arrows
a, b, tool = (0, 4), (4, 0), (side(-1), up(1), side(-1))
way = [(a, b)]
for t in tool: way.append((go(t, way[-1][0]), go(t, way[-1][1])))
assert way == [((0, 4), (4, 0)), ((-4, 4), (4, 0)), ((-4, 0), (4, 4)), ((-4, 0), (0, 4))]
assert mul(side(-1), up(1), side(-1)) == TURN and mul(TWICE, TURN) == SQ and go(SQ, a) == (-8, 0)
# the third slide is the only one that brings the side arrow home and leaves the bridge arrow alone
assert [k for k in range(-9, 10) if go(side(k), (4, 4)) == (0, 4)] == [-1] and all(go(side(k), (-4, 0)) == (-4, 0) for k in range(-9, 10))
assert not any(go(up(k), (4, 4)) == (0, 4) for k in range(-9, 10))

# slides that all lie never change the height
assert all(go(side(k), (x, y))[1] == y for k in range(-3, 4) for x in range(4) for y in range(4))
# slides of both kinds keep ad - bc = 1, so they give no mirror and no doubling
R = [F(k, 2) for k in range(-4, 5)]
for p, q, r in product(R, repeat=3):
    m = mul(side(r), up(q), side(p))
    assert m[0]*m[3]-m[1]*m[2] == 1

# Oliver's plate of last week
assert mul(up(-3), (1, 2, 3, 7)) == (1, 2, 0, 1) and mul(side(-2), (1, 2, 0, 1)) == ONE and mul(up(3), side(2)) == (1, 2, 3, 7)
# each tool can be undone by a tool of its kind
assert mul(SWAP, SWAP) == ONE == mul((F(1, 2), 0, 0, 1), TWICE) == mul(up(-3), up(3))

# the F out of whole squares
f = {(0, 0), (0, 1), (0, 2), (0, 3), (0, 4), (1, 4), (2, 4), (1, 2)}
g = {go(tool[2], go(tool[1], go(tool[0], c))) for c in f}
assert g == {(-y, x) for x, y in f}

# puzzles
assert go(SWAP, (5, 1)) == (1, 5) and go(TWICE, (5, 1)) == (10, 1) and go(up(3), (5, 1)) == (5, 16)
assert mul(side(1), up(-1), side(1)) == (0, 1, -1, 0) and mul((0, 1, -1, 0), TURN) == ONE
half = (F(1, 2), 0, 0, 1)
assert mul(half, (2, 6, 1, 4)) == (1, 3, 1, 4) and mul(up(-1), (1, 3, 1, 4)) == (1, 3, 0, 1) and mul(side(-3), (1, 3, 0, 1)) == ONE
assert mul(TWICE, up(1), side(3)) == (2, 6, 1, 4) and mul(up(-1), half, (2, 6, 1, 3)) == (1, 3, 0, 0)

# the play: the jobs that can be done, with slides from -2 to 2 in halves
jobs = {'left': TURN, 'right': (0, 1, -1, 0), 'long': (2, 1, 1, 1), 'mirror': SWAP, 'wide': TWICE}
sol = {n: [(p, q, r) for p, q, r in product(R, repeat=3) if mul(side(r), up(q), side(p)) == m] for n, m in jobs.items()}
assert sol == {'left': [(-1, 1, -1)], 'right': [(1, -1, 1)], 'long': [(0, 1, 1)], 'mirror': [], 'wide': []}
print('3.4 ok')
