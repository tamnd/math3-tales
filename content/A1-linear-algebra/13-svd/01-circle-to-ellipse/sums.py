"""The numbers of A1 13.1: the egg, the two lines on the door, and the cross that is turned.

One square on the floor is as wide as a hand. The first number goes to the right and the second goes up, to the door.
"""
from math import acos, atan2, cos, degrees, hypot, isclose, pi, radians, sin, sqrt

GATE = ((3, 0), (4, 5))  # the rows


def go(p, m=GATE):
    return tuple(a*p[0]+b*p[1] for a, b in m)


def between(p, q):
    return degrees(acos((p[0]*q[0]+p[1]*q[1])/hypot(*p)/hypot(*q)))


def cross(f, m=GATE):
    """The two rods that come out when the cross is turned by f degrees to the left."""
    f = radians(f)
    return go((cos(f), sin(f)), m), go((-sin(f), cos(f)), m)


# The egg: walk round the plate and measure the half length and the half width.
ring = [go((cos(t*pi/3600), sin(t*pi/3600))) for t in range(3600)]
long, short = max(ring, key=lambda p: hypot(*p)), min(ring, key=lambda p: hypot(*p))
assert isclose(hypot(*long), 3*sqrt(5)) and isclose(hypot(*short), sqrt(5))
assert round(3*sqrt(5), 2) == 6.71 and round(sqrt(5), 2) == 2.24 and 13.4 < 6*sqrt(5) < 13.5 and 4.4 < 2*sqrt(5) < 4.5
assert isclose(3*sqrt(5)*sqrt(5), 15) and 3*5-0*4 == 15
assert isclose(long[1]/long[0], 3) and isclose(short[0]/short[1], -3)
assert round(degrees(atan2(3, 1)), 1) == 71.6

# Oliver sends the two lines of the door.
assert go((1, 3)) == (3, 19) and go((-3, 1)) == (-9, -7)
assert round(between((3, 19), (-9, -7))) == 137 and round(hypot(3, 19)) == 19

# Alice turns the cross.
assert go((1, 0)) == (3, 4) and go((0, 1)) == (0, 5) and go((-1, 0)) == (-3, -4)
print([(f, round(between(*cross(f)), 1)) for f in range(0, 91, 15)])
assert round(between(*cross(0)), 1) == 36.9 and round(between(*cross(90)), 1) == 143.1
angles = [between(*cross(f)) for f in range(91)]
assert all(a < b for a, b in zip(angles, angles[1:], strict=False)) and isclose(angles[45], 90)
assert go((1, 1)) == (3, 9) and go((-1, 1)) == (-3, 1) and 3*-3+9*1 == 0

# The secret: the table that is made of the gate and its mirror image.
AtA = [[sum(GATE[k][i]*GATE[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
assert AtA == [[25, 20], [20, 25]] and go((1, 1), AtA) == (45, 45) and go((-1, 1), AtA) == (-5, 5)
assert go((1, -2)) == (3, -6) and go((0, 1)) == (0, 5)  # the arrows that keep their direction, with 3 and 5

# Puzzles. 1: a gate with the rows 0 2 and 3 0. 2: a quarter turn and twice as large. 3: the slide.
assert go((1, 0), ((0, 2), (3, 0))) == (0, 3) and go((0, 1), ((0, 2), (3, 0))) == (2, 0) and 0*0-2*3 == -6
assert all(isclose(between(*cross(f, ((0, -2), (2, 0)))), 90) for f in range(91))
SLIDE = ((1, 1), (0, 1))
assert isclose(between(*cross(0, SLIDE)), 45) and isclose(between(*cross(90, SLIDE)), 135)
assert go((1, 1), SLIDE) == (2, 1) and go((-1, 1), SLIDE) == (0, 1) and round(between((2, 1), (0, 1)), 1) == 63.4
best = min(range(0, 9001), key=lambda n: abs(between(*cross(n/100, SLIDE))-90))/100
assert round(best, 1) == 58.3
print('ok', best)
