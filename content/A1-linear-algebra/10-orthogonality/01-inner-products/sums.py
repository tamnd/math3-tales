"""Every number of A1 10.1 that a reader can check."""
from itertools import product
from math import acos, degrees, isclose, pi, sin, sqrt

dot = lambda u, v, w=(1, 1, 1, 1): sum(a*b*c for a, b, c in zip(u, v, w, strict=True))
add = lambda *p: tuple(sum(k*t[i] for k, t in p) for i in range(4))
WAVE, MARCH, ROW = (1, 1, -1, -1), (1, -1, 1, -1), (10, -6, -4, 0)

# the opposite of the Wave, and the March
assert dot(WAVE, tuple(-x for x in WAVE)) == -4 and dot(WAVE, WAVE) == dot(MARCH, MARCH) == 4
assert [a*b for a, b in zip(WAVE, MARCH, strict=True)] == [1, -1, -1, 1] and dot(WAVE, MARCH) == 0

# the pencil row of Arthur
assert [a*b for a, b in zip(ROW, WAVE, strict=True)] == [10, -6, 4, 0] and dot(ROW, WAVE) == 8 == 2*4
assert [a*b for a, b in zip(ROW, MARCH, strict=True)] == [10, 6, -4, 0] and dot(ROW, MARCH) == 12 == 3*4
assert add((2, WAVE), (3, MARCH)) == (5, -1, 1, -5)
left = add((1, ROW), (-2, WAVE), (-3, MARCH))
assert left == (5, -5, -5, 5) and dot(left, WAVE) == dot(left, MARCH) == 0
STRANGER = (1, -1, -1, 1)
assert left == add((5, STRANGER)) and dot(ROW, STRANGER) == 20 == 5*4

# in the corner the first beat counts double
C = (2, 1, 1, 1)
assert [a*b*c for a, b, c in zip(WAVE, MARCH, C, strict=True)] == [2, -1, -1, 1] and dot(WAVE, MARCH, C) == 1
assert dot(WAVE, WAVE, C) == dot(MARCH, MARCH, C) == 5
assert round(degrees(acos(1/5)), 1) == 78.5
assert dot(WAVE, STRANGER, C) == dot(MARCH, STRANGER, C) == 1

# the secret: two pure notes, with a sum over a whole period
n = 1000
s = sum(sin(2*pi*k/n)*sin(4*pi*k/n) for k in range(n))*2*pi/n
assert abs(s) < 1e-9 and isclose(sum(sin(2*pi*k/n)**2 for k in range(n))*2*pi/n, pi)
assert isclose(sqrt(dot(WAVE, WAVE)), 2)

# at home: hum and clap; the row of the reader (7, 3, -3, -7) is 5 Wave and 2 March
assert add((5, WAVE), (2, MARCH)) == (7, 3, -3, -7) and dot((7, 3, -3, -7), WAVE)/4 == 5 and dot((7, 3, -3, -7), MARCH)/4 == 2

# puzzles
assert dot((3, 1, 1, 3), WAVE) == 0 == dot((3, 1, 1, 3), MARCH)
B = (0, 1, 1, 1)
assert dot((1, 0, 0, 0), (1, 0, 0, 0), B) == 0
assert dot((1, 0, 0, 2), WAVE, C) == 0 == dot((1, 0, 0, 2), MARCH, C)

# the play: with whole numbers from -2 to 2
R = range(-2, 3)
flat = [t for t in product(R, repeat=4) if any(t) and dot(t, WAVE) == 0 == dot(t, MARCH)]
corner = [t for t in product(R, repeat=4) if any(t) and dot(t, WAVE, C) == 0 == dot(t, MARCH, C)]
assert len(flat) == 24 and all(t[0] == t[3] and t[1] == t[2] for t in flat)
assert corner and all(t[3] == 2*t[0] and t[1] == t[2] for t in corner)
assert all(t[0] == 0 == t[3] for t in set(flat) & set(corner))
