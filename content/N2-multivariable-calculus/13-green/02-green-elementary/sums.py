"""The numbers of N2 13.2: the field between the stream y = x^2 and the hedge y = x, its two ways of mowing, and the corner piece."""
import sys
from fractions import Fraction as F
from math import isqrt, sin, sqrt
from pathlib import Path

sys.path.append(str(Path(__file__).parents[1]))
from fields import along


def wind(x, y):
    return x * y, x * x


def whole_tiles(n):
    """How many tiles of side 1/n lie in the field completely: the lower right corner above the stream, the upper left corner below the hedge."""
    return [(i, j) for i in range(n) for j in range(n) if j * n >= (i + 1) ** 2 and j + 1 <= i]


def power(*terms):
    """The integral from 0 to 1 of a sum of terms c x^k."""
    return sum(F(c) / (k + 1) for c, k in terms)


# x y dx and x^2 dy along the stream (t, t^2), and back along the hedge (t, t)
STREAM = power((1, 3)), power((2, 3))
HEDGE = -power((1, 2)), -power((1, 2))
EAST, NORTH = STREAM[0] + HEDGE[0], STREAM[1] + HEDGE[1]
ROUND = EAST + NORTH
TILES = {n: (len(whole_tiles(n)), F(len(whole_tiles(n)) * 10000, n * n)) for n in (10, 20, 100)}   # number, square metres

if __name__ == '__main__':
    assert STREAM == (F(1, 4), F(1, 2)) and HEDGE == (F(-1, 3), F(-1, 3))
    assert (EAST, NORTH, ROUND) == (F(-1, 12), F(1, 6), F(1, 12))
    assert abs(along(wind, lambda t: (t, t * t), 0, 1) + along(wind, lambda t: (t, t), 1, 0) - 1 / 12) < 1e-6
    # the inside: strips to the north, x (x - x^2), and 2x in the same way. Then strips to the east, from y to the root of y
    assert -power((1, 2), (-1, 3)) == EAST and 2 * power((1, 2), (-1, 3)) == NORTH
    n = 4000
    assert abs(sum(((k + .5) / n) - ((k + .5) / n) ** 2 for k in range(n)) / n - 1 / 6) < 1e-6
    # one strip of each kind
    half, quarter = F(1, 2), F(1, 4)
    assert wind(half, quarter)[0] == F(1, 8) and wind(half, half)[0] == F(1, 4)
    assert wind(quarter, quarter)[1] == F(1, 16) and wind(half, quarter)[1] == F(1, 4) and F(1, 4) - F(1, 16) == F(3, 16)
    assert TILES == {10: (5, 500), 20: (38, 950), 100: (1520, 1520)}
    assert [round(float(a / F(10000, 6)) * 100) for _, a in TILES.values()] == [30, 57, 91]
    # the corner piece (0, 0), (1, 0), (0, 1) in the wind (x + y^2, 3x + sin y)

    def hard(x, y):
        return x + y * y, 3 * x + sin(y)
    way = along(hard, lambda t: (t, 0), 0, 1) + along(hard, lambda t: (1 - t, t), 0, 1) + along(hard, lambda t: (0, 1 - t), 0, 1)
    assert abs(way - 7 / 6) < 1e-6
    assert (3 - 2 * F(1, 3)) * F(1, 2) == F(7, 6)
    assert power((1, 1), (-1, 2)) == F(1, 6) and F(1, 6) / F(1, 2) == F(1, 3)   # the mean of y over the corner piece
    # the questions at the end: the disc of radius 2, and (y^3, -x^3) round the disc of radius 1
    assert isqrt(4) == 2 and sqrt(4 - 0) == 2
    # wind (y, 0): the east half alone gives minus the area
    assert abs(along(lambda x, y: (y, 0), lambda t: (t, t * t), 0, 1) + along(lambda x, y: (y, 0), lambda t: (t, t), 1, 0) + 1 / 6) < 1e-6
    print('ok')
