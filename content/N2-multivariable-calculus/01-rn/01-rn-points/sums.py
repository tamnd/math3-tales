"""The numbers of N2 1.1: one message read from three starts, two zeros, a pine and a quarry, four mules, and the snow table xy."""
from fractions import Fraction as F

MESSAGE = (3, 1)
STOVE, WELL, BRIDGE = (0, 0), (1, 2), (-2, 1)
HUT, SHED = (3, 1), (4, 3)
PINE, QUARRY = (2, 3, 2), (1, 1, 3)
MONDAY, TUESDAY = (1, 2, 3, 4), (2, 0, 3, 6)


def add(x, y):
    return tuple(a + b for a, b in zip(x, y, strict=True))


def times(c, x):
    return tuple(c * a for a in x)


def walk(here, there):
    """There minus here."""
    return tuple(b - a for a, b in zip(here, there, strict=True))


def summer(place):
    """The same place, counted from the well."""
    return walk(WELL, place)


def on_the_way(p, q, t):
    return add(p, times(t, walk(p, q)))


def snow(x, y):
    return x * y


if __name__ == '__main__':
    # the message from three starts
    assert add(STOVE, MESSAGE) == HUT and add(WELL, MESSAGE) == SHED and add(BRIDGE, MESSAGE) == WELL
    # two zeros: the addresses change and the walk does not
    assert summer(HUT) == (2, -1) and summer(SHED) == (3, 1) == MESSAGE
    assert walk(HUT, SHED) == (1, 2) == walk(summer(HUT), summer(SHED))
    # the sum of two addresses depends on the zero, their middle does not
    assert add(HUT, SHED) == (7, 4) and add(summer(HUT), summer(SHED)) == (5, 0)
    assert add((5, 0), WELL) == (6, 2) != (7, 4)
    middle = times(F(1, 2), add(HUT, SHED))
    assert middle == (F(7, 2), 2) and times(F(1, 2), (5, 0)) == (F(5, 2), 0) and add(times(F(1, 2), (5, 0)), WELL) == middle
    # the pine and the quarry
    way = walk(PINE, QUARRY)
    assert way == (-1, -2, 1) and add(PINE, way) == QUARRY and walk(QUARRY, PINE) == (1, 2, -1)
    half = on_the_way(PINE, QUARRY, F(1, 2))
    assert half == (F(3, 2), 2, F(5, 2)) == times(F(1, 2), add(PINE, QUARRY))
    assert on_the_way(PINE, QUARRY, 0) == PINE and on_the_way(PINE, QUARRY, 1) == QUARRY
    # two walks, and a walk stretched
    assert add((3, 1), (-1, 2)) == (2, 3) == add((-1, 2), (3, 1))
    assert times(2, (3, 1)) == (6, 2) and times(F(1, 2), (3, 1)) == (F(3, 2), F(1, 2)) and times(-1, (3, 1)) == (-3, -1)
    # the mules
    change = walk(MONDAY, TUESDAY)
    assert change == (1, -2, 0, 2) and add(MONDAY, change) == TUESDAY
    unit = [tuple(int(i == j) for i in range(4)) for j in range(4)]
    built = (0, 0, 0, 0)
    for c, e in zip(MONDAY, unit, strict=True):
        built = add(built, times(c, e))
    assert built == MONDAY
    # the snow: a step east gives y, wherever x is
    assert [snow(x, 1) for x in (1, 2, 3)] == [1, 2, 3] and [snow(x, 3) for x in (1, 2, 3)] == [3, 6, 9]
    assert all(snow(x + 1, y) - snow(x, y) == y for x in range(5) for y in range(5))
    assert snow(1, 4) == snow(2, 2) == snow(4, 1) == 4
    # the contour lines of Figure 6: the lower arrow goes from line 1 to 2, the upper from line 3 to 6
    assert (snow(1, 1), snow(2, 1), snow(1, 3), snow(2, 3)) == (1, 2, 3, 6)
    # the questions
    assert walk(BRIDGE, HUT) == (5, 0) == walk(summer(BRIDGE), summer(HUT))
    assert add(TUESDAY, change) == (3, -2, 3, 8)
    assert on_the_way(PINE, QUARRY, F(1, 4)) == (F(7, 4), F(5, 2), F(9, 4)) and on_the_way(PINE, QUARRY, 2) == (0, -1, 4)
    print('ok')
