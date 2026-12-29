"""Every number of A1 8.1 that a reader can check."""
from fractions import Fraction as F
from math import atan2, cos, degrees, radians, sin


def machine(v):
    return (2 * v[0] + v[1], v[0] + 2 * v[1])


def angle(v):
    return degrees(atan2(v[1], v[0]))


assert machine((1, 0)) == (2, 1) and machine((0, 1)) == (1, 2)
assert machine((1, 1)) == (3, 3) and machine((1, -1)) == (1, -1)

v, row = (1, 0), []
for _ in range(6):
    row.append(round(angle(v), 1))
    v = machine(v)
assert row == [0, 26.6, 38.7, 42.9, 44.3, 44.8]

v = (cos(radians(-44)), sin(radians(-44)))          # one degree away from the red arrow
turns = [angle(v)]
for _ in range(7):
    v = machine(v)
    turns.append(angle(v))
assert 1.9 < turns[1] - turns[0] < 2.1
assert 0 < 45 - turns[7] < 2

v = (1, 0)
for _ in range(10):
    v = machine(v)
assert 3**10 == 59049 and v == (29525, 29524)
assert (F(3**10 + 1, 2), F(3**10 - 1, 2)) == v

slide = [(1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-1, -1), (0, -1), (1, -1)]
kept = [p for p in slide if p[0] * p[1] == (p[0] + F(4, 5) * p[1]) * p[1]]
assert kept == [(1, 0), (-1, 0)]
# four of the twenty-four arrows stay on their roads: two roads, two arrows on each
stay = [k for k in range(24) if abs((lambda x, y: x * (x + 2 * y) - y * (2 * x + y))(cos(radians(15 * k)), sin(radians(15 * k)))) < 1e-9]
assert [15 * k for k in stay] == [45, 135, 225, 315]
