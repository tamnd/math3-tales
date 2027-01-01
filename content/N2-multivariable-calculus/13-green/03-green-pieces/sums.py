"""The numbers of N2 13.3: two fields at one hedge, a net of fields, the horseshoe and the meadow round the pond, in the wind (-y, x)."""
import sys
from fractions import Fraction as F
from itertools import pairwise
from math import cos, pi, sin
from pathlib import Path

sys.path.append(str(Path(__file__).parents[1]))
from fields import along, side, sides


def turn(x, y):
    return -y, x


def block(a, b, c, d):
    """The corners of the field from x = a to b and from y = c to d, counterclockwise from the south-west."""
    return [(a, c), (b, c), (b, d), (a, d)]


ALICE, OLIVER, BOTH = block(0, 1, 0, 1), block(1, 3, 0, 1), block(0, 3, 0, 1)
SIDES = [sides(turn, f) for f in (ALICE, OLIVER, BOTH)]
HORSESHOE = [(0, 0), (3, 0), (3, 2), (2, 2), (2, 1), (1, 1), (1, 2), (0, 2)]
PIECES = [block(0, 1, 1, 2), block(0, 3, 0, 1), block(2, 3, 1, 2)]


def net(n):
    """Walk round each of the n by n fields of side 1. Count the sides walked, and the sides that are walked in one direction only."""
    walked = []
    for i in range(n):
        for j in range(n):
            f = block(i, i + 1, j, j + 1)
            walked += list(pairwise([*f, f[0]]))
    left = [s for s in walked if s[::-1] not in set(walked)]
    return len(walked), len(walked) - len(left), len(left)


NETS = {n: net(n) for n in (1, 2, 3, 10)}


def circle(r, a=0.0, b=2 * pi):
    return along(turn, lambda t: (r * cos(t), r * sin(t)), a, b)


if __name__ == '__main__':
    assert SIDES == [[0, 1, 1, 0], [0, 3, 2, -1], [0, 3, 3, 0]]
    assert [sum(s) for s in SIDES] == [2, 4, 6]
    assert NETS == {1: (4, 0, 4), 2: (16, 8, 8), 3: (36, 24, 12), 10: (400, 360, 40)}
    assert all(net(n) == (4 * n * n, 4 * n * n - 4 * n, 4 * n) for n in range(1, 12))
    assert [sum(sides(turn, p)) for p in PIECES] == [2, 6, 2] and sum(sides(turn, HORSESHOE)) == 10
    # the two hedges inside the horseshoe: once to the east, once to the west
    assert side(turn, (0, 1), (1, 1)) == -1 and side(turn, (1, 1), (0, 1)) == 1
    # the meadow round the pond, radii 1 and 2
    assert abs(circle(2) - 8 * pi) < 1e-4 and abs(circle(1) - 2 * pi) < 1e-4
    assert abs(circle(2) - circle(1) - 2 * (4 * pi - pi)) < 1e-4
    quarter = circle(2, 0, pi / 2) - circle(1, 0, pi / 2) + float(side(turn, (1, 0), (2, 0)) + side(turn, (0, 2), (0, 1)))
    assert abs(quarter - 3 * pi / 2) < 1e-4 and abs(4 * quarter - 6 * pi) < 1e-3
    assert round(6 * pi, 1) == 18.8 and round(10 * pi, 1) == 31.4
    # questions: a square of side 4 with a square hole of side 2, and three rounds
    assert sum(sides(turn, block(-2, 2, -2, 2))) - sum(sides(turn, block(-1, 1, -1, 1))) == 2 * (16 - 4) == 24
    assert F(5) + F(-2) + F(4) == 7
    print('ok')
