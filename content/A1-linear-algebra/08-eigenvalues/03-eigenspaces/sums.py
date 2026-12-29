"""Every number of A1 8.3 that a reader can check."""
from itertools import product
from math import atan2, degrees


def board(v):
    return (4 * v[0] + v[1], 2 * v[0] + 3 * v[1])


def drum(v):
    return tuple(p + sum(v) for p in v)


def times(c, v):
    return tuple(c * p for p in v)


def add(u, v):
    return tuple(p + q for p, q in zip(u, v, strict=True))


# the second road of the pattern board
assert board((1, -2)) == (2, -4) and board((1, 1)) == (5, 5)
assert round(degrees(atan2(2, 1)), 2) == 63.43

# the drum is the box with nine numbers
B = ((2, 1, 1), (1, 2, 1), (1, 1, 2))
for v in product(range(-3, 4), repeat=3):
    assert drum(v) == tuple(sum(p * q for p, q in zip(row, v, strict=True)) for row in B)
assert drum((1, 0, 0)) == (2, 1, 1)
assert drum((1, 1, 1)) == (4, 4, 4)
for v in ((1, -1, 0), (0, -1, 1), (1, -2, 1), (3, -5, 2), (1, 0, -1)):
    assert drum(v) == v
assert add(times(3, (1, -1, 0)), times(2, (0, -1, 1))) == (3, -5, 2)
assert sum(B[i][i] for i in range(3)) == 6 == 4 + 1 + 1

# a pull keeps its road only on the wall or if all three pulls are equal
for v in product(range(-5, 6), repeat=3):
    w = drum(v)
    keeps = all(v[i] * w[j] == v[j] * w[i] for i in range(3) for j in range(3))
    assert keeps == (sum(v) == 0 or v[0] == v[1] == v[2])

# one from each drawer
assert add((-1, 1, 0), (1, 1, 1)) == (0, 2, 1) and drum((0, 2, 1)) == (3, 5, 4) == add((-1, 1, 0), (4, 4, 4))

# the puzzles
assert (3 * 1, 1 + 2 * 1) == (3, 3) and (0, 2 * 1) == (0, 2)
assert drum((1, 1, 1, 1)) == (5, 5, 5, 5)
assert drum((1, -2, 1)) == (1, -2, 1) and (1, 0, -1) != times(-1, (1, -2, 1))

# the red boat
x, y = 5, 1
assert ((5 * x + 2 * y) / 6, (x + 4 * y) / 6) == (4.5, 1.5)
