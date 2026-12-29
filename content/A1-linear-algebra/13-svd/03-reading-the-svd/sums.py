"""The numbers of A1 13.3: the last gate with one dead wheel, its four rooms, and the two flat gates that are added.

A turn to the left is positive. The first number goes to the right and the second goes up, to the door.
"""
from math import atan2, cos, degrees, hypot, isclose, radians, sin, sqrt

GATE, STRONG, WEAK = ((3, 4), (0, 5)), ((1.5, 4.5), (1.5, 4.5)), ((1.5, -.5), (-1.5, .5))


def go(m, p):
    return tuple(sum(a*b for a, b in zip(r, p, strict=True)) for r in m)


def mul(m, n):
    return tuple(tuple(sum(m[i][k]*n[k][j] for k in range(2)) for j in range(2)) for i in range(2))


def add(m, n):
    return tuple(tuple(a+b for a, b in zip(r, s, strict=True)) for r, s in zip(m, n, strict=True))


def turn(f):
    c, s = cos(radians(f)), sin(radians(f))
    return ((c, -s), (s, c))


def three(right, wide, high, left):
    return mul(turn(left), mul(((wide, 0), (0, high)), turn(-right)))


def near(m, n, e=1e-9):
    return all(abs(m[i][j]-n[i][j]) < e for i in range(2) for j in range(2))


def sizes(m):
    """The two wheels of a table with two columns, the larger one first."""
    a, b, c = sum(r[0]**2 for r in m), sum(r[0]*r[1] for r in m), sum(r[1]**2 for r in m)
    d = sqrt((a-c)**2+4*b*b)
    return sqrt((a+c+d)/2), sqrt(max(0, (a+c-d)/2))


# The broken racks: one wheel at nought. The two square rods, and four others.
first, good, lost = degrees(atan2(3, 1)), 3*sqrt(5), sqrt(5)
assert near(three(first, good, 0, 45), STRONG)
assert go(STRONG, (1, 3)) == (15, 15) == go(GATE, (1, 3)) and go(STRONG, (-3, 1)) == (0, 0) and go(GATE, (-3, 1)) == (-5, 5)
assert go(STRONG, (-2, 4)) == go(STRONG, (4, 2)) == go(STRONG, (7, 1)) == (15, 15)
assert (1-3, 3+1) == (-2, 4) and (1+3, 3-1) == (4, 2) and (1+6, 3-2) == (7, 1)
# The four rooms are two pairs of square lines.
assert 1*-3+3*1 == 0 and 1*-1+1*1 == 0

# What is missing at the two single steps.
assert go(STRONG, (1, 0)) == (1.5, 1.5) and go(STRONG, (0, 1)) == (4.5, 4.5) and go(GATE, (1, 0)) == (3, 0) and go(GATE, (0, 1)) == (4, 5)
assert (3-1.5, 0-1.5) == (1.5, -1.5) and (4-4.5, 5-4.5) == (-.5, .5)
assert add(STRONG, WEAK) == GATE and sizes(WEAK)[1] == 0 and isclose(sizes(WEAK)[0], lost) and isclose(sizes(STRONG)[0], good)

# The good wheel makes the other half: 161.6 degrees to the right, 2.24, 135 degrees to the left.
other = degrees(atan2(1, -3))
assert round(other, 1) == 161.6 and near(three(other, lost, 0, 135), WEAK) and near(three(161.6, 2.24, 0, 135), WEAK, .01)
assert go(WEAK, (-3, 1)) == (-5, 5) and go(WEAK, (1, 3)) == (0, 0)
# One after the other is not both at once.
assert go(WEAK, go(STRONG, (1, 3))) == (15, -15) and mul(WEAK, STRONG) == ((1.5, 4.5), (-1.5, -4.5)) and mul(STRONG, WEAK) == ((-4.5, 1.5), (-4.5, 1.5))

# The stick of the plate is thirteen hands long, the other one four and a half.
print('sticks', 2*good, 2*lost)
assert round(2*lost, 1) == 4.5 and int(2*good) == 13
# Product of the wheels, and the way back.
assert isclose(good*lost, 15)
# The machine of Edmund in 5.6 has one wheel, the root of 70.
r = sizes(((1, 2), (2, 4), (3, 6)))
print('Edmund', r)
assert isclose(r[0], sqrt(70)) and r[1] < 1e-6 and round(r[0], 2) == 8.37

# Puzzles.
P = ((3, 0), (4, 0))
assert sizes(P) == (5, 0) and go(P, (1, 0)) == (3, 4) and go(P, (0, 1)) == (0, 0) and 3*-4+4*3 == 0
assert (2, 3-2, 2, 5-2) == (2, 1, 2, 3)
assert isclose(5*2*.1, 1) and isclose(1/.1, 10)

# The play: the last machine swallows nothing, but nearly.
D = ((2, 2), (1, 1.1))
s = sizes(D)
print('play', s, s[0]/s[1], degrees(.5*atan2(2*(4+1.1), 5-5.21))+90, hypot(*go(D, (-.7, .7))))
assert round(s[1], 2) == .06 and isclose(s[0]*s[1], .2)
print('ok')
