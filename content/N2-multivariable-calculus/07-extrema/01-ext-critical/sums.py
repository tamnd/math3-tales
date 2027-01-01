"""The numbers of N2 7.1: the map of the hut, its slopes, and the four places where a board lies level."""
from fractions import Fraction as F


def p(t):
    return 3 * t - t * t * t


def h(x, y):
    """The height in metres at the place x kilometres east and y kilometres north of the hut."""
    return 1200 + 100 * (p(x) + p(y))


def east(x, y):
    return 300 * (1 - x * x)


def north(x, y):
    return 300 * (1 - y * y)


LEVEL = [(1, 1), (-1, -1), (1, -1), (-1, 1)]
STEP = F(1, 10)  # 100 metres
AROUND = {(x, y): [h(x, y), h(x + STEP, y), h(x - STEP, y), h(x, y + STEP), h(x, y - STEP)] for x, y in LEVEL}


def tent(x, y):
    return 3 - (x * x + y * y) ** .5


if __name__ == '__main__':
    assert [p(t) for t in range(-2, 3)] == [2, -2, 0, 2, -2]
    assert h(0, 0) == 1200 and h(1, 0) == 1400 and h(STEP, 0) == F('1229.9')
    # the slopes again, by a small step to both sides: the mistake is exactly 100 times the square of the step
    for x, y in [(0, 0), (1, 0), (F(1, 2), -2), (1, -2), (F(-3, 2), F(1, 3))]:
        e = F(1, 1000)
        assert (h(x + e, y) - h(x - e, y)) / (2 * e) == east(x, y) - 100 * e * e
        assert (h(x, y + e) - h(x, y - e)) / (2 * e) == north(x, y) - 100 * e * e
    assert (east(0, 0), north(0, 0)) == (300, 300) and (east(1, 0), north(1, 0)) == (0, 300) and (east(1, -2), north(1, -2)) == (0, -900)
    # level places: both slopes are 0 only there, on a fine grid of fractions
    grid = [F(i, 10) for i in range(-20, 21)]
    assert sorted((x, y) for x in grid for y in grid if east(x, y) == 0 == north(x, y)) == sorted(LEVEL)
    assert AROUND[1, 1] == [1600, F('1596.9'), F('1597.1'), F('1596.9'), F('1597.1')]
    assert AROUND[-1, -1] == [800, F('802.9'), F('803.1'), F('802.9'), F('803.1')]
    assert AROUND[1, -1] == [1200, F('1196.9'), F('1197.1'), F('1202.9'), F('1203.1')]
    assert AROUND[-1, 1] == [1200, F('1202.9'), F('1203.1'), F('1196.9'), F('1197.1')]
    whole = range(-2, 3)
    assert sorted((x, y) for x in whole for y in whole if h(x, y) == 1600) == [(-2, -2), (-2, 1), (1, -2), (1, 1)]
    assert max(h(x, y) for x in grid for y in grid) == 1600 and min(h(x, y) for x in grid for y in grid) == 800
    assert h(1, F(-19, 10)) == F('1515.9') and h(1, F(-21, 10)) > 1600
    assert tent(0, 0) == 3 and tent(3, 4) == -2 and abs(tent(.6, .8) - 2) < 1e-12

    # the questions: x^2 + xy + y^2 - 3y, and x^2 - y^2
    def q(x, y):
        return x * x + x * y + y * y - 3 * y
    x, y = -1, 2
    assert 2 * x + y == 0 == x + 2 * y - 3 and q(x, y) == -3
    assert all(q(x + F(i, 7), y + F(j, 7)) >= -3 for i in range(-9, 10) for j in range(-9, 10))
    print('ok')
