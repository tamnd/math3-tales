"""Checks each number of N2 1.4: the iron box, the three ropes, the walk around the clock, the reason, the puzzles and the play."""
from math import asin, cos, degrees, hypot, isclose, radians, sin, sqrt

BOX = ((1, 2), (2, 1))


def work(m, p): return tuple(sum(a*b for a, b in zip(r, p, strict=True)) for r in m)
def pull(deg): return cos(radians(deg)), sin(radians(deg))   # along, down; 0 is three o'clock and 90 is six o'clock
def rope(deg, m=BOX): return hypot(*work(m, pull(deg)))


# the tag, and the two main directions
assert max(max(r) for r in BOX) == 2 and 100*2 == 200
assert work(BOX, (1, 0)) == (1, 2) and work(BOX, (0, 1)) == (2, 1) and round(100*sqrt(5)) == 224 and 200 < 224 < 250

# around the clock: half an hour is 15 degrees
HOURS = {'3': 0, '4': 30, '4:30': 45, '5': 60, '6': 90, '7': 120, '7:30': 135, '8': 150, '9': 180}
seen = {h: round(rope(d), 2) for h, d in HOURS.items()}
assert seen == {'3': 2.24, '4': 2.91, '4:30': 3.0, '5': 2.91, '6': 2.24, '7': 1.24, '7:30': 1.0, '8': 1.24, '9': 2.24}, seen
assert 24*15 == 360 and all(isclose(rope(d), rope(d+180)) for d in range(180))
assert work(BOX, (1, 1)) == (3, 3) and isclose(rope(45), 3) and isclose(rope(135), 1) and work(BOX, (1, -1)) == (-1, 1)

# the reason: nine times the square, minus something that is never below nought
for x in range(-7, 8):
    for y in range(-7, 8):
        p, q = work(BOX, (x, y))
        assert p*p+q*q == 9*(x*x+y*y)-4*(x-y)**2
assert 9*2-0 == 3*3+3*3 and 9*1-4 == 5

# the ropes, the list of Edmund, and the cat
assert round(100*sqrt(1+4+4+1)) == 316 and 300 < 310 < 316 < 320 and 104*3 == 312 > 310 and 103*3 < 310
edge = degrees(asin((2.5**2-5)/4))/2
assert 9 < edge < 9.2 and isclose(rope(edge), 2.5) and isclose(rope(90-edge), 2.5)   # nine degrees from straight down are enough
assert 2*3 == 6 and 10*3 == 30

# the puzzles
A = ((3, 0), (0, -5))
assert round(max(rope(d, A) for d in range(360)), 9) == 5 and round(max(rope(d, ((0, -1), (1, 0))) for d in range(360)), 9) == 1
ONES = ((1, 1), (1, 1))
assert isclose(max(rope(d, ONES) for d in range(360)), 2) and isclose(rope(45, ONES), 2) and sqrt(4) == 2

# the play: steps of 1 degree. Most, least, the edge of the rope of 250, and the wish that cannot be met
R = {d: rope(d) for d in range(360)}
assert max(R, key=R.get) in (45, 225) and min(R, key=R.get) in (135, 315) and max(R.values()) < 3.0001 and 3.16 > 3.1
assert R[81] < 2.5 < R[80] and R[9] < 2.5 < R[10] and round(100*R[81]) == 250
assert {d for d in range(180) if R[d] > 2.995} == set(range(42, 49)) and {d for d in range(180) if R[d] < 1.005} == set(range(133, 138))
print('N2 1.4: all numbers are right')
