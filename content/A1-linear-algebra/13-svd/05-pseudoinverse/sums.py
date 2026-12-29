"""The numbers of A1 13.5: the way back for a gate that forgets, the shortest rod and the nearest rod."""
from fractions import Fraction as F
from math import atan, cos, degrees, hypot, isclose, radians, sin, sqrt

GATE = ((1, 2), (2, 4))
BACK = tuple(tuple(F(a, 25) for a in r) for r in GATE)


def go(m, p):
    return tuple(sum(a*b for a, b in zip(r, p, strict=True)) for r in m)


def mul(m, n):
    return tuple(tuple(sum(m[i][k]*n[k][j] for k in range(len(n))) for j in range(len(n[0]))) for i in range(len(m)))


def flip(m):
    return tuple(zip(*m, strict=True))


def turn(f):
    c, s = cos(radians(f)), sin(radians(f))
    return ((c, -s), (s, c))


def near(m, n):
    return all(isclose(a, b, abs_tol=1e-9) for r, s in zip(m, n, strict=True) for a, b in zip(r, s, strict=True))


def penrose(a, x):
    ax, xa = mul(a, x), mul(x, a)
    return mul(ax, a) == a and mul(xa, x) == x and flip(ax) == ax and flip(xa) == xa


# The brass number is nought, so the old rule for the way back divides by nought.
assert 1*4-2*2 == 0
# The three machines of the gate: 63.4 degrees to the right, wheels 5 and 0, and 63.4 degrees back to the left.
f = degrees(atan(2))
assert round(f, 1) == 63.4 and near(mul(turn(f), mul(((5, 0), (0, 0)), turn(-f))), GATE)
assert near(mul(turn(f), mul(((1/5, 0), (0, 0)), turn(-f))), BACK)
assert penrose(GATE, BACK)
# The rod of the lamplighter, and what comes home.
assert go(GATE, (3, 1)) == (5, 10) and go(BACK, (5, 10)) == (1, 2) and go(GATE, (1, 2)) == (5, 10)
assert round(hypot(5, 10), 2) == 11.18
# Four rods that the gate cannot tell from each other, and their lengths.
for p, n in (((5, 0), 5), ((3, 1), 3.16), ((1, 2), 2.24), ((-1, 3), 3.16)):
    assert go(GATE, p) == (5, 10) and round(hypot(*p), 2) == n
assert go(GATE, (2, -1)) == (0, 0) and 1*2-2*1 == 0           # (3, 1) = (1, 2) + (2, -1), and the two are square
assert all(hypot(1+2*t/10, 2-t/10) > hypot(1, 2) for t in range(-30, 31) if t)
# The rod (15, 5) is not on the line of the gate. The nearest is (5, 10), and the gap is square to the line.
assert go(BACK, (15, 5)) == (1, 2) and (15-5)*1+(5-10)*2 == 0 and round(hypot(10, 5), 2) == 11.18
assert all(hypot(15-k/10, 5-k/5) > hypot(10, 5) for k in range(-50, 151) if k != 50)
assert go(BACK, (10, -5)) == (0, 0)                           # the third letter in the play
assert go(BACK, (-10, 15)) == (F(4, 5), F(8, 5))              # the fourth letter in the play
# There and back is the shadow on the line through (1, 2).
assert mul(BACK, GATE) == mul(GATE, BACK) == ((F(1, 5), F(2, 5)), (F(2, 5), F(4, 5)))
# An invertible gate: the pseudoinverse is the old way back. The last gate, for example.
last = ((3, 4), (0, 5))
assert penrose(last, ((F(1, 3), F(-4, 15)), (0, F(1, 5))))
# A wheel that is nearly nought: 1/0.00001.
assert isclose(1/0.00001, 100000)
# Puzzles: wheels 4, 1/2, 0; the flat gate of 6.1; the gate of ones.
assert (F(1, 4), 1/F(1, 2)) == (F(1, 4), 2)
flat = ((1, 0), (0, 0))
assert penrose(flat, flat) and go(flat, (5, 0)) == go(flat, (5, 3)) == (5, 0)
ones, quarter = ((1, 1), (1, 1)), ((F(1, 4),)*2,)*2
assert penrose(ones, quarter) and go(quarter, (4, 0)) == (1, 1) and go(ones, (1, 1)) == (2, 2)
assert near(mul(turn(45), mul(((2, 0), (0, 0)), turn(-45))), ones) and isclose(hypot(2, 2), hypot(2, -2)) and sqrt(4) == 2
print('ok')
