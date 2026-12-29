"""Every number of N1 1.2 that a reader can check. Metres on the rope, centimetres on the table."""
from fractions import Fraction as F
from itertools import product
from math import isclose, sqrt

LANDING = 100 * sqrt(2)
CALLS = [F(1), F(3, 2), F(7, 5), F(17, 12), F(41, 29), F(99, 70), F(239, 169)]


def way(x, y, stop):
    """What it costs to go from x to y over a stop."""
    return abs(x - stop) + abs(stop - y)


legs = [100 * (q - p) for p, q in zip([F(0), *CALLS], CALLS, strict=False)]    # the bill of Monday
assert [float(d) for d in legs[:3]] == [100, 50, -10] and round(float(legs[3]), 2) == 1.67
assert isclose(float(sum(legs)), 141.42, abs_tol=.01) and isclose(float(sum(abs(d) for d in legs)), 162.01, abs_tol=.005)
assert int(sum(abs(d) for d in legs)) + int(LANDING) == 303 and 303 - 2 * 141 == 21     # there and back, and then a bit

assert [way(40, 100, s) for s in (70, 55, 86, 40, 100)] == [60] * 5                     # between the cups
assert [way(40, 100, s) for s in (120, 110, 20, 10)] == [100, 80, 100, 120]             # outside
for s in range(-50, 200):
    outside = max(40 - s, s - 100, 0)
    assert way(40, 100, s) == 60 + 2 * outside

gap = 100 * (F(17, 12) - F(7, 5))                                                       # the landing lies between two marks
assert gap == F(5, 3) and F(17, 12) - F(7, 5) == F(1, 60) and 140 < LANDING < 100 * F(17, 12)
assert max(LANDING - 140, 100 * 17 / 12 - LANDING) < gap and .60 + 1 < gap              # and puzzle 2

some = [F(p, q) for p, q in product(range(-4, 5), (1, 2, 3))]                           # the eleven rules, tried on fractions
for x, y, z in product(some, repeat=3):
    assert x + y == y + x and (x + y) + z == x + (y + z) and x + 0 == x and x + (-x) == 0
    assert x * y == y * x and (x * y) * z == x * (y * z) and x * 1 == x and (x == 0 or x * (1 / x) == 1) and x * (y + z) == x * y + x * z
    assert (x < y) + (x == y) + (y < x) == 1 and (not (x < y < z) or x < z)
    assert not x < y or (x + z < y + z and (z <= 0 or x * z < y * z))
    assert abs(x - y) <= way(x, y, z) and (abs(x - y) == way(x, y, z)) == (min(x, y) <= z <= max(x, y))

assert way(40, 100, 60) == 60 and way(40, 100, 20) == 20 + 80                           # the liar with the coin
assert not any(abs(p - 40) == 50 and abs(p - 100) == 40 for p in range(-200, 300))
x = (50 ** 2 - 40 ** 2 + 60 ** 2) / 120                                                 # beside the tape the two strings meet
h = sqrt(50 ** 2 - x ** 2)
assert x == 37.5 and isclose((60 - x) ** 2 + h ** 2, 40 ** 2) and h > 0

assert [x for x in range(100) if abs(x - 20) <= 3] == list(range(17, 24))               # puzzle 1
assert all((abs(2 * x - 5) < 3) == (1 < x < 4) for x in [F(n, 7) for n in range(-20, 50)])
assert {(x, y) for x, y in product(range(-9, 10), repeat=2) if abs(x) + abs(y) == 9 and abs(x + y) == 1} == {(5, -4), (-5, 4), (4, -5), (-4, 5)}   # puzzle 3
