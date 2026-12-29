"""Every number of A1 10.5 that a reader can check."""
from fractions import Fraction as F
from math import isclose, sqrt

dot = lambda u, v: sum(a*b for a, b in zip(u, v, strict=True))
less = lambda u, c, v: tuple(a-c*b for a, b in zip(u, v, strict=True))
times = lambda c, v: tuple(c*a for a in v)
share = lambda u, v: F(dot(u, v), dot(v, v))         # how much of v lies in the shadow of u on v
ONE, TWO, THREE = (1, 1, 0), (1, 0, 1), (0, 1, 1)      # the bent arms
H = F(1, 2)

assert dot(ONE, TWO) == dot(ONE, THREE) == dot(TWO, THREE) == 1

# the second arm loses its shadow on the first
assert share(TWO, ONE) == H and less(TWO, H, ONE) == (H, -H, 1)
two = (1, -1, 2)
assert times(2, less(TWO, H, ONE)) == two and dot(two, ONE) == 0

# breakfast: the third arm loses its shadows on the two old arms
assert share(THREE, ONE) == H == share(THREE, TWO)
bad = (-2, 1, 1)
assert times(2, less(less(THREE, H, ONE), H, TWO)) == bad
assert dot(bad, ONE) == -1 == dot(bad, two) == dot(bad, TWO)

# the right way: on the two arms that are ready
assert (dot(THREE, two), dot(two, two), share(THREE, two)) == (1, 6, F(1, 6))
rest = less(less(THREE, H, ONE), F(1, 6), two)
three = (-1, 1, 1)
assert rest == (-F(2, 3), F(2, 3), F(2, 3)) == times(F(2, 3), three) and times(F(1, 6), two) == (F(1, 6), -F(1, 6), F(1, 3))
assert dot(three, ONE) == dot(three, two) == dot(ONE, two) == 0
assert min(dot(v, v) for v in (ONE, times(H, two), rest)) > 1          # each arm is longer than a metre

# the poker
POKER = (2, 1, 1)
assert (share(POKER, ONE), share(POKER, two), share(POKER, three)) == (F(3, 2), H, 0)
assert less(less(POKER, F(3, 2), ONE), H, two) == (0, 0, 0)

# A = QR, once with the long arms and once with arms of one metre
mul = lambda a, b: [[sum(x*y for x, y in zip(r, c, strict=True)) for c in zip(*b, strict=True)] for r in a]
A = [[1, 1, 0], [1, 0, 1], [0, 1, 1]]
V = [list(r) for r in zip(ONE, times(H, two), rest, strict=True)]
assert mul(V, [[1, H, H], [0, 1, F(1, 3)], [0, 0, 1]]) == A
Q = [list(r) for r in zip(*(times(1/sqrt(dot(v, v)), v) for v in (ONE, two, three)), strict=True)]
R = [[sqrt(2), 1/sqrt(2), 1/sqrt(2)], [0, sqrt(3/2), 1/sqrt(6)], [0, 0, 2/sqrt(3)]]
assert all(isclose(x, y, abs_tol=1e-12) for r, s in zip(mul(Q, R), A, strict=True) for x, y in zip(r, s, strict=True))

# try it at home
a, b = (2, 1), (1, 3)
assert share(b, a) == 1 and less(b, 1, a) == (-1, 2)
assert share(a, b) == H and times(2, less(a, H, b)) == (3, -1)

# puzzles
first = times(2, less(ONE, share(ONE, TWO), TWO))
assert first == (1, 2, -1)
last = less(less(THREE, share(THREE, TWO), TWO), share(THREE, first), first)
assert (share(THREE, TWO), share(THREE, first)) == (H, F(1, 6)) and last == rest
assert (share(bad, ONE), share(bad, two)) == (-H, -F(1, 6))
assert less(less(bad, -H, ONE), -F(1, 6), two) == times(F(4, 3), three)
ones, four = (1, 1, 1, 1), (1, 2, 3, 4)
assert share(four, ones) == F(5, 2) and times(2, less(four, F(5, 2), ones)) == (-3, -1, 1, 3)
