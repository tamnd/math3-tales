"""The numbers of A1 7.2: the hedge has slid along the wall, and three laws tell that the field is as big as before."""
from itertools import product
from math import hypot


def field(p, q):
    """The number of the field with the first side p and the second side q."""
    return p[0]*q[1]-q[0]*p[1]


def add(p, q):
    return (p[0]+q[0], p[1]+q[1])


wall, old, new = (3, 1), (1, 2), (4, 3)
assert add(old, wall) == new
assert field(wall, old) == 5 and field(wall, new) == 3*3-4*1 == 5
assert round(hypot(*old), 2) == 2.24 and hypot(*new) == 5 and round(hypot(*wall), 2) == 3.16

# ---- in paces: one square of the book has a side of twenty paces
assert round(20*hypot(*old)) == 45 and 20*hypot(*new) == 100

# ---- the three laws, on all small fields
small = [*product(range(-2, 3), repeat=2)]
for p, q, r in product(small, repeat=3):
    assert field(p, add(q, r)) == field(p, q)+field(p, r) and field(add(p, r), q) == field(p, q)+field(r, q)
for p, q in product(small, repeat=2):
    assert field((3*p[0], 3*p[1]), q) == 3*field(p, q) == field(p, (3*q[0], 3*q[1]))
    assert field(p, p) == 0
    assert field(p, q) == -field(q, p)                                  # follows from the laws
    assert all(field(p, (q[0]+k*p[0], q[1]+k*p[1])) == field(p, q) for k in range(-3, 4))
    assert field((2*p[0], 2*p[1]), (2*q[0], 2*q[1])) == 4*field(p, q)   # both sides twice as long
assert field((1, 0), (0, 1)) == 1

# ---- the shop on the hedge: old hedge and wall as two fields on one wall
assert field(wall, old)+field(wall, wall) == 5+0 == field(wall, new)

# ---- the field from the laws alone: nine squares are never drawn
e, n = (1, 0), (0, 1)
assert 3*1*field(e, e)+3*2*field(e, n)+1*1*field(n, e)+1*2*field(n, n) == 0+6-1+0 == 5

# ---- the bets of the play: number and length of both sides together
bets = [((3, 1), (1, 2), (3, 1), (4, 3)), ((2, 0), (1, 3), (4, 0), (1, 3)), ((2, 1), (0, 2), (4, 2), (0, 4)),
        ((4, 2), (2, 1), (1, 0), (0, 1)), ((4, 0), (3, 2), (3, 0), (0, 3)), ((5, 1), (2, 2), (5, 1), (-3, 1))]
assert [(field(a, b), field(c, d)) for a, b, c, d in bets] == [(5, 5), (6, 12), (4, 16), (0, 1), (8, 9), (8, 8)]
assert hypot(4, 0)+hypot(3, 2) > 7.6 and 3+3 == 6

# ---- the puzzles
assert field((3, 1), (1+10*3, 2+10*1)) == 5 and round(hypot(31, 12), 1) == 33.2
assert field((6, 2), (3, 6)) == 30 and 2*3*5 == 30
assert field((1, 0), (0, 1)) == 1 and field(add((1, 0), (3, 1)), add((0, 1), (1, 2))) == field((4, 1), (1, 3)) == 11 != 5+1
