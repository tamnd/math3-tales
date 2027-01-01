"""The numbers of N2 1.2: the road from the well to the customs hut, an inn at four places, shadows, and changes of four loads."""
from fractions import Fraction as F
from math import acos, cos, degrees, isclose, radians, sin, sqrt

WELL, CUSTOMS = (1, 2), (4, 6)
ROAD = (3, 4)
CORNER, NORTH, MIDDLE, BEHIND = (4, 2), (2, 5), (F(5, 2), 4), (F(2, 5), F(6, 5))
CHANGE = (1, -2, 0, 2)
LOADS = {'one': (3, 0, 0, 0), 'real': CHANGE, 'all': (F(3, 2),) * 4}


def walk(here, there):
    return tuple(b - a for a, b in zip(here, there, strict=True))


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def norm(x):
    return sqrt(dot(x, x))


def legs(inn):
    return walk(WELL, inn), walk(inn, CUSTOMS)


def shadow(x, y):
    """The length, with a sign, of the shadow of x on the line of y."""
    return dot(x, y) / norm(y)


def part(x, y):
    """The part of x along y, as a list."""
    t = F(dot(x, y), dot(y, y))
    return tuple(t * b for b in y)


if __name__ == '__main__':
    assert walk(WELL, CUSTOMS) == ROAD and dot(ROAD, ROAD) == 25 and norm(ROAD) == 5
    # one square more under the root for each new number
    assert dot((-1, -2), (-1, -2)) == 5 and dot((-1, -2, 1), (-1, -2, 1)) == 6 and round(sqrt(6), 3) == 2.449
    assert dot(CHANGE, CHANGE) == 9 and walk((1, 2, 3, 4), (2, 0, 3, 6)) == CHANGE
    assert norm((-3, -4)) == 5 and norm((6, 8)) == 10
    # the inn
    assert legs(CORNER) == ((3, 0), (0, 4)) and sum(map(norm, legs(CORNER))) == 7
    assert legs(NORTH) == ((1, 3), (2, 1))
    a, b = map(norm, legs(NORTH))
    assert (round(a, 3), round(b, 3), round(a + b, 3)) == (3.162, 2.236, 5.398)
    assert [norm(x) for x in legs(MIDDLE)] == [2.5, 2.5]
    assert legs(BEHIND) == ((F(-3, 5), F(-4, 5)), (F(18, 5), F(24, 5)))
    assert [dot(x, x) for x in legs(BEHIND)] == [1, 36]
    # the shadows
    assert [dot(x, ROAD) for x in legs(NORTH)] == [15, 10] and [shadow(x, ROAD) for x in legs(NORTH)] == [3, 2]
    assert [shadow(x, ROAD) for x in legs(CORNER)] == [1.8, 3.2]
    assert [F(dot(x, ROAD), 5) for x in legs(BEHIND)] == [-1, 6]
    for inn in (CORNER, NORTH, MIDDLE, BEHIND, (7, -2), (-3, 9)):
        assert sum(F(dot(x, ROAD), 5) for x in legs(inn)) == 5 and sum(map(norm, legs(inn))) >= 5
    # the part along the road and the rest
    along = part((1, 3), ROAD)
    rest = walk(along, (1, 3))
    assert along == (F(9, 5), F(12, 5)) and rest == (F(-4, 5), F(3, 5)) and dot(rest, ROAD) == 0
    assert dot(rest, along) == 0 and dot(along, along) == 9 and dot(rest, rest) == 1 and 9 + 1 == dot((1, 3), (1, 3))
    # the formula with the double product
    x, y = (1, 3), (2, 1)
    assert dot((3, 4), (3, 4)) == dot(x, x) + 2 * dot(x, y) + dot(y, y) == 10 + 10 + 5
    # the angle
    c = dot(x, y) / (norm(x) * norm(y))
    assert dot(x, y) == 5 and round(norm(x) * norm(y), 3) == 7.071 and round(c, 3) == .707 and isclose(degrees(acos(c)), 45)
    assert isclose(norm(x) * norm(y), sqrt(50)) and 180 - 45 == 135
    assert dot((1, 1, 1, 1), (1, 1, -1, -1)) == 0
    assert [round(cos(radians(t)), 2) + 0 for t in (0, 45, 90, 135)] == [1, .71, 0, -.71]
    # the total of four loads: at most 2 times the length of the change
    ones = (1, 1, 1, 1)
    assert norm(ones) == 2 and [dot(v, v) for v in LOADS.values()] == [9, 9, 9] and [dot(v, ones) for v in LOADS.values()] == [3, 1, 6]
    best = max(3 * (cos(u) * cos(v) + cos(u) * sin(v) + sin(u) * cos(w) + sin(u) * sin(w))
               for u in [radians(k * 5) for k in range(72)] for v in [radians(k * 5) for k in range(72)] for w in [radians(k * 45) for k in range(8)])
    assert isclose(best, 6)
    # the questions
    assert norm((1, 2, 2, 4)) == 5 and dot((1, 2), (4, 8)) == 20 and isclose(norm((1, 2)) * norm((4, 8)), 20)
    assert dot((1, 2), (4, -2)) == 0 and norm((-2, 3, 6)) == 7
    print('ok')
