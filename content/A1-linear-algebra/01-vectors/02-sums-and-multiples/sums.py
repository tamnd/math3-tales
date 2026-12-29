"""Every number of A1 1.2 that a reader can check. Forces are arrows in paving stones: one stone is 100 newtons, east first."""
from math import acos, cos, degrees, hypot, isclose, radians, sin, sqrt

NEEDED = 17                                                  # the sledge begins to slide at 1,700 newtons


def add(*arrows):
    return tuple(map(sum, zip(*arrows, strict=True)))


def angle(u, v):
    return degrees(acos((u[0] * v[0] + u[1] * v[1]) / (hypot(*u) * hypot(*v))))


def pair(degree, a=10.0, b=10.0):
    """The length of the sum of two pulls of a and b stones with this angle between them."""
    return hypot(a + b * cos(radians(degree)), b * sin(radians(degree)))


boris, magnus = (10, 0), (0, 10)
assert add(boris, magnus) == add(magnus, boris) == (10, 10)
assert round(100 * hypot(10, 10)) == 1414 and 2000 - 1414 == 586 and 1700 - 1414 == 286
assert hypot(10, 10) < NEEDED < 20                           # it cannot move, and both men were sure that it must
assert 1414 + 150 < 1700                                     # the honest pull of the children, even if it is all in the right direction

assert [round(100 * pair(a)) for a in (180, 120, 90, 60, 0)] == [0, 1000, 1414, 1732, 2000]
assert round(degrees(2 * acos(NEEDED / 20))) == 64           # they must come closer than this
together = add((8, 6), (6, 8))                               # shoulder to shoulder
assert hypot(8, 6) == hypot(6, 8) == 10 and together == (14, 14) and round(hypot(*together), 1) == 19.8
assert round(angle((8, 6), (6, 8))) == 16
assert add((10, 0), (-10, 0)) == (0, 0) and hypot(20, 0) == 20

lopsided = add((10, 0), (6, 8))                              # puzzle 1
assert lopsided == (16, 8) and round(hypot(*lopsided), 1) == 17.9
back = tuple(-c for c in add((3, 1), (1, 2), (-2, 4)))       # puzzle 2
assert add((3, 1), (1, 2), (-2, 4)) == (2, 7) and back == (-2, -7)
assert isclose(pair(120), 10)                                # puzzle 3: with the sum, three sides of ten
assert add((3, 1), (1, 2)) == (4, 3) and tuple(2 * c for c in (3, 1)) == (6, 2)

for between, times in ((120, 1.0), (170, 5.7)):              # the bag on the rope: what each hand holds, in weights of the bag
    assert round(1 / (2 * cos(radians(between / 2))), 1) == times
assert isclose(10 * sqrt(2), hypot(10, 10))
cosine = (NEEDED**2 - 10**2 - 8**2) / (2 * 10 * 8)           # the play: Magnus with 800 newtons
assert round(degrees(acos(cosine))) == 39
