"""The numbers of A1 1.7: two apples and a lemon, three days of shopping, the diagonal of a cube, two arrows in four dimensions."""
from math import acos, degrees, isclose, sqrt

APPLE, SECOND, LEMON = (150, 7, 12, 3, 80), (220, 8, 12, 3, 75), (150, 6, 3, 9, 20)  # grams, centimetres, sugar, sourness, red
PRICE = (.5, 2, 4.5, 1.25)  # one apple, one loaf, one cheese, one bottle of milk
MONDAY, TUESDAY, WEDNESDAY = (4, 1, 2, 3), (6, 0, 1, 2), (3, 2, 2, 5)
WEEK = tuple(map(sum, zip(MONDAY, TUESDAY, WEDNESDAY, strict=True)))
SIZES = (2, 3, 4, 100)


def dot(u, v):
    return sum(a * b for a, b in zip(u, v, strict=True))


def size(u):
    return sqrt(dot(u, u))


def far(u, v):
    return size(tuple(a - b for a, b in zip(u, v, strict=True)))


def angle(u, v):
    return degrees(acos(dot(u, v) / size(u) / size(v)))


def kilos(u):
    return (u[0] / 1000, *u[1:])


def lean(n):
    """The angle between an edge of the cube in n dimensions and its diagonal (1, ..., 1)."""
    return angle((1,) + (0,) * (n - 1), (1,) * n)


GRAMS = far(APPLE, SECOND), far(APPLE, LEMON)
KILOS = far(kilos(APPLE), kilos(SECOND)), far(kilos(APPLE), kilos(LEMON))

if __name__ == '__main__':
    assert WEEK == (13, 3, 5, 10)
    assert [dot(PRICE, d) for d in (MONDAY, TUESDAY, WEDNESDAY, WEEK)] == [16.75, 10, 20.75, 47.5] and 16.75 + 10 + 20.75 == 47.5
    assert dot(PRICE, (0, 5, 0, 0)) == 10
    assert dot(MONDAY, MONDAY) == 30 and dot(WEDNESDAY, WEDNESDAY) == 42 and dot(MONDAY, WEDNESDAY) == 33
    t = 33 / 42
    assert round(30 - 33**2 / 42, 2) == 4.07 == round(30 - 2 * t * 33 + t * t * 42, 2) and 33**2 == 1089 < 1260 == 30 * 42
    assert round(33 / sqrt(30 * 42), 2) == .93 and round(angle(MONDAY, WEDNESDAY)) == 22
    assert dot((4, 0, 2, 0), (0, 1, 0, 3)) == 0
    assert [round(x) for x in GRAMS] == [70, 61] and [round(x) for x in KILOS] == [5, 61]
    assert [round(lean(n)) for n in SIZES] == [45, 55, 60, 84] and isclose(lean(4), 60)
    assert all(isclose(size((1,) * n), sqrt(n)) for n in SIZES) and size((1,) * 100) == 10
    a, b = (1, 0, 0, 0), (0, 1, 0, 0)
    assert all(dot(x, y) == 0 for x in (a, b) for y in ((0, 0, 1, 0), (0, 0, 0, 1)))
    assert 176 * 176 == 30976 and 23 * 73 == 1679 and 100 * 100 == 10000
    assert size((1, 1, 1, 1)) == 2 and far((1, 2, 3, 4), (1, 2, 3, 9)) == 5
    print('ok')
