"""Checks each number of N2 1.2: the table, the three huts, the shadows, the path around the lake, the puzzles and the play."""
from itertools import pairwise
from math import acos, cos, degrees, hypot, isclose, pi, radians, sin, sqrt


def sub(p, q): return tuple(a-b for a, b in zip(p, q, strict=True))
def dot(p, q): return sum(a*b for a, b in zip(p, q, strict=True))
def square(p): return dot(p, p)


ONE, TWO, THREE = (5, 3, 7), (11, 1, 10), (17, 7, 13)
x, y, z = sub(TWO, ONE), sub(THREE, TWO), sub(THREE, ONE)
assert (x, y, z) == ((6, -2, 3), (6, 6, 3), (12, 4, 6))
assert (square(x), square(y), square(z)) == (7**2, 9**2, 14**2) and 12*12+4*4 == 160 and 14**2 == 196
assert 7+9 == 16 and 9-7 == 2 and 17 > 16 and 16-14 == 2

# the two shadows on the straight way
sx, sy = dot(x, z)/14, dot(y, z)/14
assert (dot(x, z), dot(y, z)) == (82, 114) and isclose(sx+sy, 14) and round(sx, 1) == 5.9 and round(sy, 1) == 8.1
assert sx < 7 and sy < 9 and isclose(7**2-sx**2, 9**2-sy**2)

# the path around the lake: a wave on the ground, and six lengths up in an even climb
H = 4.45
def path(t):
    n = (-4/sqrt(160), 12/sqrt(160))
    return tuple(a+t*(b-a)+H*sin(pi*t)*m for a, b, m in zip(ONE, THREE, n, strict=False))
P = [path(i/2000) for i in range(2001)]
ground = sum(hypot(*sub(b, a)) for a, b in pairwise(P))
assert 15.8 < ground < 16 and abs(hypot(ground, 6)-17) < .06, (ground, hypot(ground, 6))
assert all(((a-11)/2.7)**2+((b-5.2)/1.9)**2 > 1.1 for a, b in P)  # the path stays dry

# the puzzles
def can(a, b, c): return max(a, b, c) <= a+b+c-max(a, b, c)
assert can(5, 8, 12) and not can(4, 6, 11) and can(3, 3, 6) and 3+3 == 6
assert sub((2, 0, 3, 6), (1, 2, 3, 4)) == (1, -2, 0, 2) and square((1, -2, 0, 2)) == 9
assert (7-4, 7+4) == (3, 11)

# the play: a hinge of w degrees at the Second Hut
def straight(w): return sqrt(130-126*cos(radians(w)))
assert isclose(straight(180), 16) and isclose(straight(0), 2) and round(degrees(acos(-66/126))) == 122
assert [w for w in range(181) if abs(straight(w)-14) <= .1] == [121, 122, 123]
assert max(map(straight, range(181))) < 16.0001
print('N2 1.2: all numbers are right')
