"""Every number of A1 8.2 that a reader can check."""
from math import atan2, cos, degrees, exp, isclose, radians, sin


def board(v):
    return (4 * v[0] + v[1], 2 * v[0] + 3 * v[1])


def turn(d):
    v = (cos(radians(d)), sin(radians(d)))
    w = board(v)
    return degrees(atan2(v[0] * w[1] - v[1] * w[0], v[0] * w[0] + v[1] * w[1]))


def size(a, b, c, d, lam):
    return (a - lam) * (d - lam) - b * c


assert board((1, 0)) == (4, 2) and board((0, 1)) == (1, 3) and board((1, 1)) == (5, 5)

# of the 180 whole directions only one keeps its road
kept = [d for d in range(-90, 90) if abs(turn(d)) < 1e-9]
assert kept == [45]
assert -1 < turn(-64) < 0 < turn(-63) < 1          # to the right at 64 below east, to the left at 63
assert round(abs(turn(-63.5)), 1) == 0.1

assert (-1) * (-2) - 1 * 2 == 0
assert [size(4, 1, 2, 3, k) for k in range(7)] == [10, 4, 0, -2, -2, 0, 4]
for lam in (-3, 0.5, 2.5, 7):
    assert isclose(size(4, 1, 2, 3, lam), lam**2 - 7 * lam + 10) and isclose(lam**2 - 7 * lam + 10, (lam - 2) * (lam - 5))
assert 2 + 5 == 4 + 3 and 2 * 5 == 4 * 3 - 1 * 2
assert [k for k in range(-9, 10) if size(2, 1, 1, 2, k) == 0] == [1, 3]

# the puzzles
assert [k for k in range(-9, 10) if size(3, 1, 0, 8, k) == 0] == [3, 8]
assert 2 + 3 == 5 and 2 * 3 == 6
assert [k for k in range(-9, 10) if size(1, 1, 0, 1, k) == 0] == [1]
flat = {(-1, 2), (1, -2)}                            # what is left of the two sides after 5 is taken away
assert {tuple(board(e)[i] - 5 * e[i] for i in range(2)) for e in ((1, 0), (0, 1))} == flat
assert board((-1, 2)) == (-2, 4)

# take away 5, then take away 2: every arrow vanishes
for v in ((1, 0), (0, 1), (3, -7)):
    w = tuple(board(v)[i] - 5 * v[i] for i in range(2))
    assert tuple(board(w)[i] - 2 * w[i] for i in range(2)) == (0, 0)

# the postcard from the mill: y'' = 7y' - 10y
for k in (2, 5):
    assert isclose(k * k * exp(k), 7 * k * exp(k) - 10 * exp(k))

# the red boat
x, y = 6, 0
assert ((5 * x + 2 * y) / 6, (x + 4 * y) / 6) == (5, 1)
