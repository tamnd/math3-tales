"""Checks each number of N2 1.5: the slope and its arrow, the stone, both poles, the table, the puzzles, the rim book and the play."""
from fractions import Fraction as F
from itertools import product
from math import acos, degrees, gcd, hypot, isclose, sqrt


def dot(a, b): return sum(x*y for x, y in zip(a, b, strict=True))
def plus(p, q, s=1): return tuple(x+s*y for x, y in zip(p, q, strict=True))


# the way: 23 lengths east, 7 south and one up are about 2.4 km, an hour in snow. The hole is open from one to four
assert (40-17, 0-7, 14-13) == (23, -7, 1) and round(hypot(23, 7, 1)*100, -2) == 2400
MARK, STONE = (3990, -4, 1399), (4000, 0, 1400)
STEP = plus(STONE, MARK, -1)
assert STEP == (10, 4, 1)

# two ways in the snow, and the one arrow that is square to both and so to every mixture of them
EAST, NORTH, ARROW = (8, 0, 1), (0, 2, 1), (-1, -4, 8)
assert dot(ARROW, EAST) == dot(ARROW, NORTH) == 0 and dot(ARROW, ARROW) == 1+16+64 == 81
assert all(dot(ARROW, tuple(s*e+t*n for e, n in zip(EAST, NORTH, strict=True))) == 0 for s, t in product(range(-9, 10), repeat=2))
small = [(x, y, z) for x, y, z in product(range(-8, 9), range(-8, 9), range(1, 9)) if dot((x, y, z), EAST) == dot((x, y, z), NORTH) == 0]
assert small == [ARROW] and gcd(1, 4, 8) == 1

# the stone: the sum, the depth along the arrow and the depth straight down
S = dot(ARROW, STEP)
assert (S, -S/9, -S/8) == (-18, 2, 2.25) and -10-16+8 == -18
assert dot(ARROW, MARK) == 7218 and dot(ARROW, STONE) == 7200
TOP = (F(10), F(4), 1+F(18, 8))
FOOT = tuple(F(c)+F(18, 81)*a for c, a in zip(STEP, ARROW, strict=True))
assert dot(ARROW, TOP) == dot(ARROW, FOOT) == 0
along = hypot(*map(float, plus(FOOT, TOP, -1)))
assert round(along, 2) == 1.03 and isclose(along**2+2**2, 2.25**2)
roll = plus(FOOT, TOP, -1)
assert roll[1] == 4*roll[0] < 0 and roll[2] < 0        # down the slope, four south for one west, as the arrow leans
POLE = 2.10
assert round(2.25-POLE, 2) == 0.15 and round(POLE-2, 2) == 0.10
# the top of the stone is a square of 40 cm: no pole that goes straight down can touch it, wherever Oliver makes his hole
assert min(2.25+x/800+y/200 for x, y in product(range(-20, 21), repeat=2)) > POLE

# the table of the three guests
for step, s, d in (((10, 4, 1), -18, -2), ((8, 2, 2), 0, 0), ((2, 1, 3), 18, 2)): assert dot(ARROW, step) == s and s/9 == d

# in the secret: four goods, and the plane x1+x2+x3+x4 = 2
assert 2/sqrt(4) == 1

# the puzzles
assert dot(ARROW, (3, 6, 0)) == -27 and -27/9 == -3
A2 = (-2, -1, 2)
assert hypot(*A2) == 3 and dot(A2, (3, 2, 1)) == -6 and (6/3, 6/2) == (2, 3)
for k in (2, -1):
    a = tuple(k*c for c in ARROW)
    assert dot(a, EAST) == dot(a, NORTH) == 0 and abs(dot(a, STEP))/hypot(*a) == 2
assert dot((-2, -8, 16), STEP) == -36 and hypot(2, 8, 16) == 18 and dot((1, 4, -8), STEP) == 18

# the banana: one centimetre to the side for two down
assert round(3*hypot(1, 2)/2, 1) == 3.4

# the rim book: one metre wide, twenty centimetres deep, half a metre in a second
assert isclose(1*0.20*0.5*1000, 100)

# the play: the slope is drawn along its steepest line, t is the way in the snow from the right place in centimetres
def way(t, deep=200): return hypot(deep, t)/100
angle = degrees(acos(8/9))
assert round(angle) == 27 and round(way(103), 2) == 2.25
one = [t for t in range(-250, 251) if way(t) <= 2.10]
assert (one[0], one[-1]) == (-64, 64) and all(round(way(t), 2) == 2.00 for t in range(-13, 14)) and round(way(15), 2) == 2.01
assert min(way(t) for t in range(-250, 251)) == 2 > 1.9
def fits(t, deep, pole): return round(100*way(t, deep)) <= pole
for deep, pole, most in ((200, 210, 65), (200, 200, 14), (150, 151, 21)):
    assert [t for t in range(-250, 251) if fits(t, deep, pole)] == list(range(-most, most+1))
assert not any(fits(t, 200, 190) for t in range(-250, 251)) and 90-degrees(acos(8/9)) > 62.7
print('N2 1.5: all numbers are right')
