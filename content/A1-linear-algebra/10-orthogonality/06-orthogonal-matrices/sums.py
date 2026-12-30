"""The numbers of A1 10.6: three machines for a gingerbread man, a slanted shelf and one crumb."""
from fractions import Fraction as F
from math import atan2, degrees, hypot, isclose, sqrt

LEAN, LARGE = ((1, 1), (0, 1)), ((1, -1), (1, 1))                    # the first and the second machine, by rows
TURN = ((F(3, 5), F(-4, 5)), (F(4, 5), F(3, 5)))
FLIP = ((F(3, 5), F(4, 5)), (F(4, 5), F(-3, 5)))
SHELF = ((F(2, 3), F(1, 3)), (F(-2, 3), F(2, 3)), (F(1, 3), F(2, 3)))
PLACES = (1, 0), (0, 1), (1, 1), (-1, 1)


def put(m, v):
    return tuple(sum(a * b for a, b in zip(row, v, strict=True)) for row in m)


def turned(m):
    """Rows and columns exchanged."""
    return tuple(zip(*m, strict=True))


def times(a, b):
    return tuple(zip(*(put(a, column) for column in turned(b)), strict=True))


def det(m):
    return m[0][0] * m[1][1] - m[0][1] * m[1][0]


def crumb(m, n, e=(0, .001)):
    """The length of a crumb of a thousandth after n runs of the machine m."""
    for _ in range(n):
        e = put(m, e)
    return hypot(*e)


if __name__ == '__main__':
    one, plane = ((1, 0), (0, 1)), [(x, y) for x in range(-5, 6) for y in range(-5, 6)]
    assert (det(LEAN), det(LARGE), det(TURN), det(FLIP)) == (1, 2, 1, -1)
    assert [round(hypot(*put(LEAN, p)), 2) for p in PLACES] == [1, 1.41, 2.24, 1]
    assert [round(hypot(*put(LARGE, p)), 2) for p in PLACES] == [1.41, 1.41, 2, 2]
    assert [round(hypot(*p), 2) for p in PLACES] == [1, 1, 1.41, 1.41] == [round(hypot(*put(TURN, p)), 2) for p in PLACES]
    assert put(TURN, (1, 1)) == (F(-1, 5), F(7, 5)) and put(LEAN, (1, 1)) == (2, 1) and put(LEAN, (-1, 1)) == (0, 1)
    # the tables of products
    assert times(turned(LEAN), LEAN) == ((1, 1), (1, 2)) and times(turned(LARGE), LARGE) == ((2, 0), (0, 2))
    assert times(turned(TURN), TURN) == one == times(TURN, turned(TURN)) == times(turned(FLIP), FLIP)
    assert all(sum(c * c for c in put(m, p)) == p[0] ** 2 + p[1] ** 2 for m in (TURN, FLIP, SHELF) for p in plane)
    assert round(degrees(atan2(4, 3))) == 53
    # the way back
    assert times(((1, -1), (0, 1)), LEAN) == one and turned(LEAN) != ((1, -1), (0, 1))
    # the shelf
    assert times(turned(SHELF), SHELF) == one
    assert put(turned(SHELF), (0, 0, 3)) == (1, 2) and put(SHELF, (1, 2)) == (F(4, 3), F(2, 3), F(5, 3))
    fly = (-2, 1, 2)
    assert put(turned(SHELF), fly) == (F(-4, 3), F(4, 3)) and put(SHELF, (F(-4, 3), F(4, 3))) == (F(-4, 9), F(16, 9), F(4, 9)) != fly
    # sum and difference of the pointers: the squares differ by four times the product
    assert (sum(c * c for c in put(LEAN, (1, 1))), sum(c * c for c in put(LEAN, (-1, 1)))) == (5, 1)
    # the flip: its line is that of (2, 1), and twice is nothing
    assert put(FLIP, (2, 1)) == (2, 1) and put(FLIP, (-1, 2)) == (1, -2) and times(FLIP, FLIP) == one
    assert put(FLIP, (1, 1)) == (F(7, 5), F(1, 5))
    # an apple: each axis takes the place of the next one
    apple = ((0, 0, 1), (1, 0, 0), (0, 1, 0))
    assert put(apple, (1, 1, 1)) == (1, 1, 1) and put(apple, (1, 0, 0)) == (0, 1, 0)
    # one crumb: lengths in thousandths
    assert isclose(crumb(TURN, 1000, (0, .001)), .001, rel_tol=1e-9) and round(crumb(LEAN, 20), 3) == .02 and round(crumb(LEAN, 1000), 3) == 1
    assert round(crumb(LARGE, 20), 3) == 1.024
    # think about it
    assert times(turned(FLIP), TURN) != one and det(times(FLIP, FLIP)) == 1
    small = ((F(5, 13), F(-12, 13)), (F(12, 13), F(5, 13)))
    assert times(turned(small), small) == one and put(turned(small), (13, 26)) == (29, -2)
    assert 29 ** 2 + 2 ** 2 == 13 ** 2 + 26 ** 2 and round(sqrt(845), 1) == 29.1
    print('ok')
