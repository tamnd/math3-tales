"""The numbers of A1 3.4: the three tools of Edmund, and the machine that he takes apart and puts together."""
from fractions import Fraction as F
from functools import reduce

I = ((1, 0), (0, 1))
A = ((2, 1), (2, 2))
SLY = ((1, 2), (2, 4))
SWAP = ((0, 1), (1, 0))
FIRST = ((1, 0), (-1, 1))  # row 2 minus row 1
SECOND = ((1, -1), (0, 1))  # row 1 minus row 2
THIRD = ((F(1, 2), 0), (0, 1))  # half of row 1
WIDE, LEAN, LIFT = ((2, 0), (0, 1)), ((1, 1), (0, 1)), ((1, 0), (1, 1))  # they undo THIRD, SECOND and FIRST
BIG = (((0, 0, 1), (0, 1, 0), (1, 0, 0)), ((1, 0, 0), (0, 4, 0), (0, 0, 1)), ((1, 0, 0), (0, 1, 0), (-2, 0, 1)))


def product(*ms):
    def two(a, b):
        return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))) for i in range(len(a)))
    return reduce(two, ms)


def times(m, x):
    return tuple(sum(a * b for a, b in zip(row, x, strict=True)) for row in m)


def area(m):
    return m[0][0] * m[1][1] - m[0][1] * m[1][0]


STATES = (A, product(FIRST, A), product(SECOND, FIRST, A), product(THIRD, SECOND, FIRST, A))


if __name__ == '__main__':
    assert STATES == (A, ((2, 1), (0, 1)), ((2, 0), (0, 1)), I)
    back = product(THIRD, SECOND, FIRST)
    assert back == ((1, F(-1, 2)), (-1, 1)) and product(back, A) == product(A, back) == I
    assert product(THIRD, WIDE) == product(SECOND, LEAN) == product(FIRST, LIFT) == product(SWAP, SWAP) == I
    assert product(LIFT, LEAN, WIDE) == A
    assert product(LEAN, WIDE) == ((2, 1), (0, 1))
    assert product(WIDE, LEAN, LIFT) != A  # the wrong order
    assert product(A, FIRST) == ((1, 1), (0, 2))  # from the right: column 1 minus column 2
    assert product(FIRST, I) == FIRST
    assert product(((1, 0), (-2, 1)), SLY) == ((1, 2), (0, 0))
    assert product(SWAP, ((0, 1), (1, 1))) == ((1, 1), (0, 1))
    # Alice takes the same machine apart in another way
    assert product(THIRD, A) == ((1, F(1, 2)), (2, 2))
    assert product(((1, F(-1, 2)), (0, 1)), ((1, 0), (-2, 1)), THIRD, A) == I
    # the area of the window: a flip changes the sign, a stretch by c multiplies by c, adding a row changes nothing
    assert (area(SWAP), area(WIDE), area(LEAN), area(LIFT), area(A)) == (-1, 2, 1, 1, 2)
    assert [times(A, p) for p in ((0, 0), (2, 0), (2, 1), (1, 2), (0, 1))] == [(0, 0), (4, 4), (5, 6), (4, 6), (1, 2)]
    m = ((1, 2, 3), (4, 5, 6), (7, 8, 9))
    assert product(BIG[2], m)[2] == (5, 4, 3) and product(BIG[1], m)[1] == (16, 20, 24) and product(BIG[0], m)[0] == (7, 8, 9)
    # answers
    b = ((0, 2), (1, 3))
    assert product(((1, -3), (0, 1)), ((1, 0), (0, F(1, 2))), SWAP, b) == I
    assert b == product(SWAP, ((1, 0), (0, 2)), ((1, 3), (0, 1)))
    assert product(((1, 0), (2, 1)), ((1, 0), (3, 1))) == ((1, 0), (5, 1))
