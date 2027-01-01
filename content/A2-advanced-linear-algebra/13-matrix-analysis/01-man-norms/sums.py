"""The numbers of tale 13.1: the plate 3 0 over 4 5 and its worst push for three rulers.

Integers and fractions carry each claim. The usual length is compared by its square, so no root is necessary.
"""
from fractions import Fraction as F
from itertools import product
from math import cos, pi, sin, sqrt

A = ((3, 0), (4, 5))
I2 = ((1, 0), (0, 1))


def push(m, v):
    return tuple(sum(a * x for a, x in zip(row, v, strict=True)) for row in m)


def times(a, b):
    return tuple(tuple(sum(x * y for x, y in zip(row, col, strict=True)) for col in zip(*b, strict=True)) for row in a)


def one(v):
    return sum(map(abs, v))


def biggest(v):
    return max(map(abs, v))


def square(v):
    return sum(x * x for x in v)


def column_sum(m):
    return max(one(c) for c in zip(*m, strict=True))


def row_sum(m):
    return max(one(r) for r in m)


# the pushes of the first table
TRIES = ((1, 0), (0, 1), (F(3, 5), F(4, 5)), (F(1, 2), F(1, 2)), (1, 1), (1, -1))
TABLE = [(v, push(A, v)) for v in TRIES]
ONE, MAX, TWO_SQUARED = column_sum(A), row_sum(A), 45
FROBENIUS_SQUARED = sum(a * a for row in A for a in row)
AA = times(A, A)
NEG = ((2, -3), (1, 1))  # a plate with a minus sign, to show the choice of the signs

if __name__ == '__main__':
    assert TABLE[2][1] == (F(9, 5), F(32, 5)) and square(TABLE[2][1]) == F(221, 5) and round(sqrt(221 / 5), 2) == 6.65
    assert [p for _, p in TABLE] == [(3, 4), (0, 5), (F(9, 5), F(32, 5)), (F(3, 2), F(9, 2)), (3, 9), (3, -1)]
    # the three sizes of the push (3, 4) itself
    assert (one((3, 4)), square((3, 4)), biggest((3, 4))) == (7, 25, 4)
    # sum: a push of size 1 is a mixture of the columns, and no mixture beats the largest column
    assert (ONE, one((3, 4)), one((0, 5))) == (7, 7, 5)
    grid = [F(k, 40) for k in range(-40, 41)]
    assert max(one(push(A, (x, s * (1 - abs(x))))) for x in grid for s in (1, -1)) == 7
    # largest entry: the largest row sum, reached with the right signs
    assert (MAX, biggest(push(A, (1, 1)))) == (9, 9)
    assert max(biggest(push(A, v)) for v in product(grid, repeat=2) if biggest(v) == 1) == 9
    assert row_sum(NEG) == 5 and biggest(push(NEG, (1, -1))) == 5 and biggest(push(NEG, (1, 1))) == 2
    # length: |Ax|^2 = 25 x^2 + 40 x y + 25 y^2 = 45 (x^2 + y^2) - 20 (x - y)^2
    for x, y in product(range(-6, 7), repeat=2):
        assert square(push(A, (x, y))) == 25 * x * x + 40 * x * y + 25 * y * y == 45 * (x * x + y * y) - 20 * (x - y) ** 2
        assert square(push(A, (x, y))) == 5 * (x * x + y * y) + 20 * (x + y) ** 2
    assert F(square(push(A, (1, 1))), 2) == TWO_SQUARED and F(square(push(A, (1, -1))), 2) == 5
    assert round(sqrt(45), 2) == 6.71 and round(3 * sqrt(5), 2) == 6.71 and round(sqrt(5), 2) == 2.24
    # the transpose times the plate has the eigenvalues 45 and 5
    G = times(tuple(zip(*A, strict=True)), A)
    assert G == ((25, 20), (20, 25)) and push(G, (1, 1)) == (45, 45) and push(G, (1, -1)) == (5, -5)
    # the direction of the worst push with length 1
    assert (round(1 / sqrt(2), 2), round(3 / sqrt(2), 2), round(9 / sqrt(2), 2)) == (0.71, 2.12, 6.36)
    # any push: the answer is at most the norm times the push
    assert (biggest((2, -1)), push(A, (2, -1)), 9 * 2) == (2, (6, 3), 18)
    # two times
    assert AA == ((9, 0), (32, 25)) and (column_sum(AA), row_sum(AA)) == (41, 57) and 41 <= 49 and 57 <= 81
    # Frobenius
    assert FROBENIUS_SQUARED == 50 and round(sqrt(50), 2) == 7.07 and round(sqrt(2), 2) == 1.41
    assert (column_sum(I2), row_sum(I2)) == (1, 1)
    # largest entry of a plate is not submultiplicative
    J = ((1, 1), (1, 1))
    assert times(J, J) == ((2, 2), (2, 2))
    # the three rulers for vectors: largest <= length <= sum <= n * largest
    for v in product(range(-5, 6), repeat=3):
        assert biggest(v) ** 2 <= square(v) <= one(v) ** 2 and one(v) <= 3 * biggest(v)
    # the puzzles
    B = ((1, -2), (0, 4))
    assert (column_sum(B), row_sum(B)) == (6, 4) and push(B, (0, 1)) == (-2, 4)
    assert push(A, (F(1, 100), F(-1, 100))) == (F(3, 100), F(-1, 100))
    worst = max(range(3600), key=lambda k: square(push(A, (cos(k * pi / 1800), sin(k * pi / 1800)))))
    assert worst % 1800 == 450
