"""Every number of A1 12.3 that a reader can check."""
from fractions import Fraction as F
from math import cos, hypot, isclose, pi, sin, sqrt


def form(a, k, c): return lambda x, y: a * x * x + k * x * y + c * y * y   # k is the whole number in front of xy
def times(m, v): return tuple(sum(a * b for a, b in zip(r, v, strict=True)) for r in m)


q = form(5, 6, 5)
# the places on the floor
assert (q(0, 0), q(1, 0), q(0, 1), q(2, 0), q(F(1, 2), F(1, 2)), q(1, 1), q(1, -1)) == (0, 5, 5, 20, 4, 16, 4)
assert round(q(.7, .7), 2) == 7.84 and isclose(q(sqrt(.5), sqrt(.5)), 8)
# the machine: half of the six in each corner, 8 and 2, square to each other
M = ((5, 3), (3, 5))
assert times(M, (1, 1)) == (8, 8) and times(M, (1, -1)) == (2, -2)
# on the turned cross the six is gone
for x, y in ((1, 0), (.3, -1.2), (2, 5)):
    u, v = (x + y) / sqrt(2), (x - y) / sqrt(2)
    assert isclose(q(x, y), 8 * u * u + 2 * v * v)
assert 8 * 1 ** 2 == 8 and 2 * 1 ** 2 == 2 and 2 * 2 ** 2 == 8

# the rim: nearest one foot, farthest two feet
R = [1 / sqrt(5 * cos(t) ** 2 + 6 * cos(t) * sin(t) + 5 * sin(t) ** 2) * sqrt(8) for t in (k * pi / 720 for k in range(1440))]
assert isclose(min(R), 1) and isclose(max(R), 2) and isclose(R[180], 1) and isclose(R[540], 2)

# the lath: the needle is two feet from the first peg and one foot from the second
for k in range(60):
    v, u = 2 * cos(k / 9), sin(k / 9)
    assert isclose(8 * u * u + 2 * v * v, 8) and isclose(hypot(v, 2 * u), 2) and isclose(hypot(v - v / 2, u), 1)

# puzzle 1
p = form(3, -2, 3)
assert times(((3, -1), (-1, 3)), (1, 1)) == (2, 2) and times(((3, -1), (-1, 3)), (1, -1)) == (4, -4)
assert isclose(p(sqrt(2), sqrt(2)), 8) and p(1, -1) == 8 and isclose(sqrt(8 / 2), 2) and isclose(sqrt(8 / 4), hypot(1, -1))
# puzzle 2
C = ((5, 2), (2, 2))
assert times(C, (2, 1)) == (12, 6) and times(C, (-1, 2)) == (-1, 2) and 2 * -1 + 1 * 2 == 0
assert isclose(form(5, 4, 2)(2 / sqrt(5), 1 / sqrt(5)), 6) and isclose(form(5, 4, 2)(-sqrt(6 / 5), 2 * sqrt(6 / 5)), 6) and round(sqrt(6), 2) == 2.45
# puzzle 3
h = form(1, 6, 1)
assert h(1, 1) == 8 and h(1, -1) == -4 and all(h(s, -s) <= 0 for s in range(9)) and times(((1, 3), (3, 1)), (1, -1)) == (-2, 2)
# puzzle 4
assert q(2 * 1, 2 * 0) == 4 * q(1, 0) and 4 * 8 == 32

# the three dishes of the play: the number of the rim and the long line
for (a, k, c), n, long, short in (((5, 6, 5), 8, (-1, 1), (1, 1)), ((3, -2, 3), 8, (1, 1), (-1, 1)), ((5, 4, 2), 6, (-1, 2), (2, 1))):
    f = form(a, k, c)
    r = {d: sqrt(n / f(*d)) * hypot(*d) for d in ((1, 0), (2, 1), (1, 1), (1, 2), (0, 1), (-1, 2), (-1, 1), (-2, 1))}
    assert max(r, key=r.get) == long and min(r, key=r.get) == short
    # three questions are enough
    assert (f(1, 0), f(0, 1), f(1, 1) - f(1, 0) - f(0, 1)) == (a, c, k)
