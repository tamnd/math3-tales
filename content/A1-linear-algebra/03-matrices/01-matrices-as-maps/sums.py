"""The numbers of A1 3.1: the machine with four numbers, the gallery of the small house, and Edmund's scales."""
from math import cos, isclose, radians, sin

STRETCH = ((2, 0), (0, 1))
A = ((2, -1), (1, 1))  # the machine of Figures 2, 3 and 4
X = (3, 1)
FLIP, LEAN, TURN, PRESS = ((0, 1), (1, 0)), ((1, 1), (0, 1)), ((0, -1), (1, 0)), ((1, 0), (0, 0))
HOUSE = ((0, 0), (2, 0), (2, 1), (1, 2), (0, 1))
SCALES = ((1, 2, 5), (4, 3, 2))  # kilograms and coins for one tin of tea, one bag of sugar, one sack of flour
ORDER = (2, 1, 1)
SLIDE = ((1, 0, 1), (0, 1, 0), (0, 0, 1))  # with the third number 1 it moves a point one step to the right


def times(m, x):
    if any(len(row) != len(x) for row in m):
        raise ValueError('the sizes do not match')
    return tuple(sum(a * b for a, b in zip(row, x, strict=True)) for row in m)


def column(m, j):
    return tuple(row[j] for row in m)


def turn(degrees):
    c, s = cos(radians(degrees)), sin(radians(degrees))
    return (c, -s), (s, c)


if __name__ == '__main__':
    assert [times(STRETCH, p) for p in HOUSE] == [(0, 0), (4, 0), (4, 1), (2, 2), (0, 1)]  # twice as wide, as tall as before
    assert times(A, (1, 0)) == column(A, 0) == (2, 1)
    assert times(A, (0, 1)) == column(A, 1) == (-1, 1)
    assert times(A, X) == (5, 4) == tuple(3 * a + 1 * b for a, b in zip(column(A, 0), column(A, 1), strict=True))
    assert (2 * 3 + -1 * 1, 1 * 3 + 1 * 1) == (5, 4)
    assert times(A, (0, 0)) == (0, 0)
    p, q = (1, 2), (2, -1)  # a sum and a multiple go through the machine
    assert times(A, (3, 1)) == tuple(a + b for a, b in zip(times(A, p), times(A, q), strict=True))
    assert times(A, (4, 8)) == tuple(4 * a for a in times(A, p))
    assert times(A, (1, 1)) == (1, 2) and times(A, (2, 0)) == (4, 2)  # joined before or after
    assert A[0][1] == -1  # row 1, column 2
    assert A[1][0] == 1  # row 2, column 1
    assert times(FLIP, (2, 0)) == (0, 2)
    assert times(LEAN, (1, 2)) == (3, 2)
    assert times(TURN, (2, 1)) == (-1, 2)
    assert times(PRESS, (1, 2)) == times(PRESS, (1, 0)) == (1, 0)
    c, s = turn(30)[0][0], turn(30)[1][0]
    assert round(turn(30)[0][1], 2) == -.5 and round(turn(30)[1][1], 2) == .87
    assert 2 * 10 + 1 * 10 + 1 == 31  # the bottom and one wall of the house, a tenth of a square at a time
    assert round(c, 2) == .87 and isclose(s, .5)
    assert all(isclose(a, b, abs_tol=1e-12) for r, t in zip(turn(90), TURN, strict=True) for a, b in zip(r, t, strict=True))
    assert times(SCALES, ORDER) == (9, 13)
    assert (1 * 2 + 2 * 1 + 5 * 1, 4 * 2 + 3 * 1 + 2 * 1) == (9, 13)
    assert times(SCALES, (4, 2, 2)) == (18, 26)
    assert times(SLIDE, (1, 2, 1)) == (2, 2, 1)
    # answers: the zero matrix; a machine with columns (0, 2) and (1, 0); a machine that sends (1, 0) to (3, 1) and (1, 1) to (4, 3)
    assert times(((3, 1), (1, 2)), (1, 0)) == (3, 1) and times(((3, 1), (1, 2)), (1, 1)) == (4, 3)
