"""The numbers of A1 13.2: three machines in a row, turn, stretch, turn, and what they make of the plate.

A turn to the left is positive. The first number goes to the right and the second goes up, to the door.
"""
from math import atan2, cos, degrees, isclose, radians, sin, sqrt

GATE = ((3, 4), (0, 5))  # the rows


def mul(*ms):
    out = ((1, 0), (0, 1))
    for m in ms:
        out = tuple(tuple(sum(out[i][k]*m[k][j] for k in range(2)) for j in range(2)) for i in range(2))
    return out


def turn(f):
    c, s = cos(radians(f)), sin(radians(f))
    return ((c, -s), (s, c))


def three(right, wide, high, left):
    """The first machine turns to the right, the second stretches, the third turns to the left."""
    return mul(turn(left), ((wide, 0), (0, high)), turn(-right))


def near(m, n, e=1e-9):
    return all(abs(m[i][j]-n[i][j]) < e for i in range(2) for j in range(2))


long, short = 3*sqrt(5), sqrt(5)
first = degrees(atan2(3, 1))
assert round(first, 1) == 71.6 and round(long, 2) == 6.71 and round(short, 2) == 2.24 and isclose(long, sqrt(45))

# Alice's setting is the gate, and half a turn more on both turners is the gate again. Half a turn on one of them is not.
assert near(three(first, long, short, 45), GATE)
assert near(three(first+180, long, short, 225), GATE)
assert near(three(first+180, long, short, 45), ((-3, -4), (0, -5)))
assert near(three(71.6, 6.7, 2.2, 45), GATE, .05)  # the marks on the dials

# Oliver's setting: the same egg, another cat.
O = three(0, long, short, 45)
print('Oliver', O)
assert [round(x, 1) for r in O for x in r] == [4.7, -1.6, 4.7, 1.6]
T = lambda m: ((m[0][0], m[1][0]), (m[0][1], m[1][1]))
assert near(mul(O, T(O)), mul(GATE, T(GATE))) and mul(GATE, T(GATE)) == ((25, 20), (20, 25))

# The other gates of the hall: the leaning gate, the stretching gate, the flat gate, a quarter turn.
g = (1+sqrt(5))/2
lean = degrees(atan2(g, 1))
print('lean', lean, g, 1/g)
assert near(three(lean, g, g-1, 90-lean), ((1, 1), (0, 1)))
assert round(lean, 1) == 58.3 and round(90-lean, 1) == 31.7 and round(g, 3) == 1.618 and round(g-1, 3) == .618
assert near(three(0, 2, 1, 0), ((2, 0), (0, 1))) and near(three(0, 1, 0, 0), ((1, 0), (0, 0)))
assert near(three(0, 1, 1, 90), ((0, -1), (1, 0))) and near(three(-20, 1, 1, 70), ((0, -1), (1, 0)))

# After the break the small wheel stands at nought: all comes out on the rising line.
D = three(first, long, 0, 45)
assert near(D, ((1.5, 4.5), (1.5, 4.5)))

# The secret, checked with whole numbers: half of the product of the three tables.
assert mul(((1, -1), (1, 1)), ((3, 9), (-3, 1))) == ((6, 8), (0, 10))
assert isclose(3*sqrt(5)/sqrt(20), 3/2) and isclose(sqrt(5)/sqrt(20), 1/2)

# Puzzles.
assert near(three(0, 3, 2, 90), ((0, -2), (3, 0)))
assert near(three(30, 2, 2, 50), mul(((2, 0), (0, 2)), turn(20))) and near(three(0, 2, 2, 20), three(30, 2, 2, 50))
assert near(three(first-90, short, long, -45), GATE) and round(90-first, 1) == 18.4
print('ok')
