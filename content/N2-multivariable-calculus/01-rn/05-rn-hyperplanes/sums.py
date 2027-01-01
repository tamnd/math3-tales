"""The numbers of N2 1.5: one pole for a slope, the side, the distance, a wall on the map and four mules."""
from fractions import Fraction as F
from itertools import product
from math import hypot, isclose, sqrt

POLE, NUMBER, PLACE = (1, 2, 2), 6, (2, 1, 1)
ARROWS = ((-2, 1, 0), (0, 1, -1))
CORNERS = ((6, 0, 0), (0, 3, 0), (0, 0, 3))
CROW = (3, 3, 3)
WALL, WALL_NUMBER, HUT = (3, 4), 12, (4, 3)
MORE = (1, 2, 3, 4)


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def add(x, y, c=1):
    return tuple(a + c * b for a, b in zip(x, y, strict=True))


def foot(a, b, q):
    return add(q, a, -F(dot(a, q) - b, dot(a, a)))


def far(a, b, q):
    return abs(dot(a, q) - b) / sqrt(dot(a, a))


def height(x, y):
    return 3 - F(x) / 2 - y


if __name__ == '__main__':
    assert hypot(*POLE) == 3 and dot(POLE, PLACE) == NUMBER and all(dot(POLE, u) == 0 for u in ARROWS)
    assert add(PLACE, ARROWS[0]) == (0, 2, 1) and add(PLACE, ARROWS[1]) == (2, 2, 0)
    assert all(dot(POLE, q) == NUMBER for q in (*CORNERS, (0, 2, 1), (2, 2, 0)))
    # start and two arrows give places of the slope and no others; the height formula gives the same places
    for s, t in product(range(-3, 4), repeat=2):
        x = add(add(PLACE, ARROWS[0], s), ARROWS[1], t)
        assert dot(POLE, x) == NUMBER and height(x[0], x[1]) == x[2]
    other = (add(ARROWS[0], ARROWS[1]), add(ARROWS[0], ARROWS[1], -1))
    assert other == ((-2, 2, -1), (-2, 0, 1)) and all(dot(POLE, u) == 0 for u in other)
    # each arrow square to the pole is made of the two
    assert add(tuple(-c for c in ARROWS[0]), ARROWS[1], -1) == (2, -2, 1)
    for x, z in product(range(-4, 5), repeat=2):
        y = -F(x) / 2 - z
        assert dot(POLE, (x, y, z)) == 0 and add(tuple(-F(x) / 2 * c for c in ARROWS[0]), ARROWS[1], -z) == (x, y, z)
    assert dot((0, 0, 3), PLACE) == 3
    # the same slope twice as long and turned round; the upright pole
    assert dot((2, 4, 4), PLACE) == 12 and dot((-1, -2, -2), PLACE) == -6 and dot((0, 0, 1), PLACE) == 1
    # the sides
    assert [dot(POLE, q) for q in ((0, 0, 0), (1, 1, 1), PLACE, CROW)] == [0, 5, 6, 15]
    assert height(0, 0) == 3 and height(1, 1) == F(3, 2)
    # the crow sits on the tip of the pole
    assert add(PLACE, POLE) == CROW and foot(POLE, NUMBER, CROW) == PLACE and far(POLE, NUMBER, CROW) == 3
    assert height(3, 3) == F(-3, 2) and 3 - height(3, 3) == F(9, 2)
    for x in (*CORNERS, (0, 2, 1), (2, 2, 0)):
        way = add(CROW, x, -1)
        assert dot(POLE, way) == 9 and hypot(*way) > 3
    # the wall on the map
    assert dot(WALL, HUT) == 24 and far(WALL, WALL_NUMBER, HUT) == 2.4
    assert foot(WALL, WALL_NUMBER, HUT) == (F(64, 25), F(27, 25)) and (64 / 25, 27 / 25) == (2.56, 1.08)
    for x in ((4, 0), (0, 3)):
        assert dot(WALL, x) == 12 and dot(WALL, add(HUT, x, -1)) == 12
    assert [hypot(4 - x, 3 - y) for x, y in ((4, 0), (0, 3))] == [3, 4]
    # four mules
    ones = (1, 1, 1, 1)
    assert sum(MORE) == 10 and foot(ones, 2, MORE) == (-1, 0, 1, 2) and far(ones, 2, MORE) == 4 and hypot(2, 2, 2, 2) == 4
    assert sum((1, 2, 3, -4)) == 2 and hypot(0, 0, 0, 8) == 8
    # the height formula as a pole
    assert tuple(-2 * c for c in (F(-1, 2), -1, -1)) == POLE
    # the questions
    assert dot((2, -1), (1, 1)) == 1 and dot((2, -1), (1, 2)) == 0
    assert round(far(POLE, NUMBER, (1, 1, 1)), 3) == .333 and foot(POLE, NUMBER, (1, 1, 1)) == (F(10, 9), F(11, 9), F(11, 9))
    assert far(POLE, NUMBER, (0, 0, 0)) == 2 and dot((1, 2, 2), (2, 1, -2)) == 0
    assert isclose(far((2, 4, 4), 12, CROW), 3)
    print('ok')
