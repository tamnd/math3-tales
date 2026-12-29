"""Every number of A1 12.1 that a reader can check."""
from math import isqrt, sqrt

K = ((2, -1), (-1, 2))


def run(m, v):
    return tuple(sum(a * b for a, b in zip(row, v, strict=True)) for row in m)


def dot(v, w):
    return sum(a * b for a, b in zip(v, w, strict=True))


# the two measurements, and the two roads of the boards
assert run(K, (1, 0)) == (2, -1) and run(K, (0, 1)) == (-1, 2)
assert run(K, (1, 1)) == (1, 1) and run(K, (1, -1)) == (3, -3)
assert dot((1, 1), (1, -1)) == 0
for lam in (1, 3):
    assert (2 - lam) ** 2 - 1 == 0

# the weathervane of 8.6: its square is minus one
R = ((0, -1), (1, 0))
assert run(R, run(R, (1, 0))) == (-1, 0)


# under the root: (a - c)^2 + 4 b^2
def under(a, b, c):
    return (a - c) ** 2 + 4 * b * b


assert under(2, -1, 2) == 4 and under(3, 0, 7) == 16 and under(1, 5, 1) == 100 and under(6, 2, 1) == 41
assert all(under(a, b, c) >= 0 for a in range(-9, 10) for b in range(-9, 10) for c in range(-9, 10))
assert all(under(a, b, c) > 0 or (a == c and b == 0) for a in range(-9, 10) for b in range(-9, 10) for c in range(-9, 10))
assert (0 - 0) ** 2 + 4 * (-1) * 1 == -4  # the weathervane

# the exchange: the pull of one page along the way of the other
x, y = (3, 1), (1, 2)
assert run(K, x) == (5, -1) and run(K, y) == (0, 3)
assert dot(run(K, x), y) == 5 * 1 - 1 * 2 == 3 and dot(x, run(K, y)) == 3 * 0 + 1 * 3 == 3
# a machine with unequal corners does not keep this rule
U = ((2, 1), (0, 1))
assert dot(run(U, x), y) != dot(x, run(U, y))
assert run(U, (1, 0)) == (2, 0) and run(U, (1, -1)) == (1, -1)
assert abs(dot((1, 0), (1, -1)) / sqrt(2) - sqrt(0.5)) < 1e-12  # 45 degrees

# the puzzles
A = ((1, 3), (3, 1))
assert run(A, (1, 1)) == (4, 4) and run(A, (1, -1)) == (-2, 2)
B = ((5, 2), (2, 2))
assert run(B, (2, 1)) == (12, 6) and run(B, (1, -2)) == (1, -2) and dot((2, 1), (1, -2)) == 0
assert under(5, 2, 2) == 25 == isqrt(25) ** 2
a = 0  # (1,2,2) and (2,a,-1) are square to each other when 2 + 2a - 2 = 0
assert dot((1, 2, 2), (2, a, -1)) == 0
assert (1 - 1) ** 2 + 4 * 4 * 1 == 16 and (1 - 1) ** 2 + 4 * (-4) * 1 == -16
