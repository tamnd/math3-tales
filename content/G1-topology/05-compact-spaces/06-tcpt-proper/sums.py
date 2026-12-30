"""The numbers of G1 5.6: the orders of the four machines, the far readers, the valley and the exercises.

The theorems are those of the handbook section tcpt-proper: a map between locally compact Hausdorff spaces is proper exactly if its
extension to the knots is continuous, a proper map into such a space is closed, and a proper function has a lowest value.
"""
from fractions import Fraction as F


def square(x):
    return x * x


def double(x):
    return 2.0 ** float(x)


def third(x):
    return 1 / (1 + x * x)


def valley(x):
    return x * x - 6 * x + 11


GRID = [F(k, 20) for k in range(-4000, 4001)]  # readers from -200 to 200


def owners(f, a, b):
    """The readers of the grid whose books lie from a to b, as pieces (first, last)."""
    pieces, old = [], None
    for x in GRID:
        if a <= f(x) <= b:
            if old is not None and x - old == F(1, 20):
                pieces[-1][1] = x
            else:
                pieces.append([x, x])
            old = x
    return [tuple(p) for p in pieces]


if __name__ == '__main__':
    assert owners(square, 0, 9) == [(-3, 3)] and owners(square, 1, 4) == [(-2, -1), (1, 2)]
    assert owners(double, 0, 1) == [(GRID[0], 0)] and owners(third, 0, 1) == [(GRID[0], GRID[-1])]  # to the end of the grid: without end
    assert owners(third, F(1, 10), 1) == [(-3, 3)] and owners(lambda x: 5, 5, 5) == [(GRID[0], GRID[-1])]
    assert [F(2) ** k for k in (0, -1, -2, -10)] == [1, F(1, 2), F(1, 4), F(1, 1024)]
    # the closed set of the readers from 2 on: the owners of 1 to 9, and those of our readers among them
    assert owners(square, 1, 9) == [(-3, -1), (1, 3)] and [square(x) for x in (2, 3)] == [4, 9]
    # the far readers
    assert F(2) ** -100 < F(1, 10 ** 30) and 2 ** 100 > 10 ** 30 and square(-100) == 10000 and 2 ** 10 == 1024
    assert abs(third(10) - .01) < .0002 and abs(third(100) - .0001) < 1e-7 and abs(double(-10) - .001) < .0001
    # the valley: nobody outside 0 to 6 lives lower than the house, and 3 is the lowest place
    assert valley(0) == 11 and owners(valley, 0, 11) == [(0, 6)] and min((valley(x), x) for x in GRID) == (2, 3)
    assert all(valley(x) == (x - 3) ** 2 + 2 for x in GRID)
    # the plane: the owners of the order from 0 to 9 lie in the disc of radius 3, the shadow machine has an endless column
    assert all((x * x + y * y <= 9) == (0 <= x * x + y * y <= 9) for x in range(-5, 6) for y in range(-5, 6))
    # the exercises
    assert owners(lambda x: x ** 3, 0, 8) == [(0, 2)] and [x for x in GRID if x ** 3 - x == 0] == [-1, 0, 1]
    assert min((x + 1 / x, x) for x in GRID if x > 0) == (2, 1) and all(x + 1 / x - 2 == (x - 1) ** 2 / x for x in GRID if x > 0)
    print('ok')
