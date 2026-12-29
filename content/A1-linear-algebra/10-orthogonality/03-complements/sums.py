"""Every number of A1 10.3 that a reader can check."""
from math import acos, asin, degrees, isclose, sin

dot = lambda u, v: sum(a*b for a, b in zip(u, v, strict=True))
mix = lambda a, u, b, v: tuple(a*x+b*y for x, y in zip(u, v, strict=True))
angle = lambda u, v: degrees(acos(dot(u, v)/(dot(u, u)*dot(v, v))**.5))
RIGHT, BACK, MAST, PLUMB = (8, 0, 1), (0, 4, 1), (-1, -2, 8), (0, 0, 1)

# the plumb line is not square to the floor, the mast of the tale is
assert dot(PLUMB, RIGHT) == 1 == dot(PLUMB, BACK) and round(angle(PLUMB, BACK)) == 76
assert dot(MAST, RIGHT) == 0 == dot(MAST, BACK)
assert 15 < angle(PLUMB, MAST) < 16 and 1 < 4*sin(asin(1)*angle(PLUMB, MAST)/90) < 1.1    # four metres of mast, a good metre at the top
assert [(x, y) for x in range(-9, 10) for y in range(-9, 10) if 8*x+8 == 0 and 4*y+8 == 0] == [(-1, -2)]

# the crumb of the beetle, and every other place of the floor
assert mix(1, RIGHT, 1, BACK) == (8, 4, 2) and -8-8+16 == 0
assert all(dot(MAST, mix(a, RIGHT, b, BACK)) == 0 for a in range(-9, 10) for b in range(-9, 10))

# the jump of Euclid
jump = (7, 2, 10)
assert dot(jump, MAST) == 69 == dot(MAST, MAST) and mix(1, (8, 4, 2), 1, MAST) == jump and -7-4+80 == 69

# with one board only, the mast can swing: all of these are square to RIGHT
assert all(dot((-1, y, 8), RIGHT) == 0 for y in range(-9, 10))

# puzzles
m = (-3, -2, 6)
assert dot(m, (2, 0, 1)) == 0 == dot(m, (0, 3, 1)) and dot(m, m) == 49
p = (6, -8, 16)
assert dot(p, MAST) == 138 == 2*69 and mix(1, p, -2, MAST) == (8, -4, 0) == mix(1, RIGHT, -1, BACK) and dot((8, -4, 0), MAST) == 0

# the play: boards (8, 4, 2) and (8, -4, 0), mast (x, y, 8) in half steps, and the second board laid beside the first
A, B = (8, 4, 2), (8, -4, 0)
half = [k/2 for k in range(-10, 11)]
assert [(x, y) for x in half for y in half if isclose(dot((x, y, 8), A), 0) and isclose(dot((x, y, 8), B), 0)] == [(-1, -2)]
assert len([1 for x in half for y in half if dot((x, y, 8), A) == 0]) > 5
