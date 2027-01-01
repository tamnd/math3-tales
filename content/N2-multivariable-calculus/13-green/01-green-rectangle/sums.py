"""The numbers of N2 13.1: the cabbage bed of 2 by 1 metres, its evening wind, and the sum of one round."""
import sys
from fractions import Fraction as F
from pathlib import Path

sys.path.append(str(Path(__file__).parents[1]))
from fields import side, sides

BED = [(0, 0), (2, 0), (2, 1), (0, 1)]


def evening(x, y):
    return y * y, 3 * x * y


def hill(x, y):
    return y, x


def plate(x, y):
    return -y, x


WINDS = (hill, plate, evening)
ROUNDS = [sides(w, BED) for w in WINDS]
SIDES = ROUNDS[2]


def tile(i, j, curl=lambda x, y: y):
    """The sum of a curl of degree 1 over the tile number (i, j) with side 1/2: its area times the value in its middle."""
    return F(1, 4) * curl(F(2 * i + 1, 4), F(2 * j + 1, 4))


TILES = [[tile(i, j) for i in range(4)] for j in range(2)]

if __name__ == '__main__':
    assert SIDES == [0, 3, -2, 0] and sum(SIDES) == 1
    assert sum(sides(evening, BED[::-1])) == -1
    assert [evening(F(x), F(y)) for x, y in ((0, 0), (2, 0), (2, 1), (0, 1))] == [(0, 0), (0, 0), (1, 6), (1, 0)]
    assert evening(F(1), F(1, 2)) == (F(1, 4), F(3, 2))
    # the inside, tile by tile, and once more with a fine net
    assert TILES == [[F(1, 16)] * 4, [F(3, 16)] * 4] and sum(map(sum, TILES)) == 1
    n = 40
    assert sum(F(2, n) * F(1, n) * (2 * j + 1) * F(1, 2 * n) for i in range(n) for j in range(n)) == 1
    # the two pairs of sides alone: 3y over the bed is 3, and 2y over the bed is 2
    assert SIDES[1] + SIDES[3] == 3 * F(1, 2) * 2 == 3 and SIDES[0] + SIDES[2] == -2 * F(1, 2) * 2 == -2
    assert ROUNDS[0] == [0, 2, -2, 0] and ROUNDS[1] == [0, 2, 2, 0]
    assert [sum(r) for r in ROUNDS] == [0, 4, 1]
    # the three questions at the end
    other = [(0, 0), (1, 0), (1, 3), (0, 3)]
    assert sides(lambda x, y: (x * y, x * x), other) == [0, 3, F(-3, 2), 0]
    quiet = [(-1, 0), (1, 0), (1, 1), (-1, 1)]
    assert sides(lambda x, y: (0, x * x), quiet) == [0, 1, 0, -1]
    assert side(evening, (1, 0), (1, 1)) == F(3, 2)
    print('ok')
