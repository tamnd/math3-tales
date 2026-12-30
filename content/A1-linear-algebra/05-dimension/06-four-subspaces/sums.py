"""The numbers of A1 5.6: a machine with three levers and two dials, its four spaces, and a second machine with rank two."""
from fractions import Fraction as F

A = ((1, 2, 3), (2, 4, 6))
NOTCHES = (5, 0, 0)                               # the setting in the first picture
NULL = ((-2, 1, 0), (-3, 0, 1))
TEST = (-2, 1)
SPLIT = ((3, 1, 3), (1, 2, 3), (2, -1, 0))       # a setting, the part that counts, the part that does not
BOOK = ((1, 2), (4, 8), (3, 7), (-2, -4), (5, 10))
WRONG = 2                                         # the place of the false reading in the book
B = ((1, 3, 0, 2), (2, 6, 1, 7), (1, 3, 2, 8))
C = ((1, 0), (2, 1), (1, 2))
R = ((1, 3, 0, 2), (0, 0, 1, 3))
B_NULL = ((-3, 1, 0, 0), (-2, 0, -3, 1))
B_TEST = (3, -2, 1)


def dot(u, v):
    return sum(a * b for a, b in zip(u, v, strict=True))


def times(m, x):
    return tuple(dot(row, x) for row in m)


def flip(m):
    return tuple(zip(*m, strict=True))


def rank(m):
    m, r = [[F(v) for v in row] for row in m], 0
    for j in range(len(m[0])):
        k = next((i for i in range(r, len(m)) if m[i][j]), None)
        if k is not None:
            m[r], m[k] = m[k], m[r]
            for i in range(r + 1, len(m)):
                q = m[i][j] / m[r][j]
                m[i] = [a - q * b for a, b in zip(m[i], m[r], strict=True)]
            r += 1
    return r


if __name__ == '__main__':
    assert [times(A, x) for x in ((1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1))] == [(1, 2), (2, 4), (3, 6), (6, 12)]
    assert times(A, (6, 0, 0)) == times(A, (0, 3, 0)) == (6, 12)
    # the null space: two settings, neither a multiple of the other, and every solution is a sum of them
    assert all(times(A, v) == (0, 0) for v in NULL) and rank(NULL) == 2 == 3 - rank(A)
    # each setting is a part along the row and a part that does nothing
    x, heard, lost = SPLIT
    assert tuple(a + b for a, b in zip(heard, lost, strict=True)) == x and dot(heard, lost) == 0
    assert times(A, lost) == (0, 0) and times(A, x) == times(A, heard) == (14, 28)
    assert all(dot(row, v) == 0 for row in A for v in NULL) and rank(((1, 2, 3), *NULL)) == 3
    # the test
    assert times(flip(A), TEST) == (0, 0, 0)
    assert [i for i, b in enumerate(BOOK) if dot(TEST, b)] == [WRONG] and dot(TEST, BOOK[WRONG]) == 1 and dot(TEST, (1, 1)) == -1
    # the right angle of chapter 1, and a wrong reading that passes
    assert dot((2, 1), (-1, 2)) == 0 and dot(TEST, (3, 6)) == 0 and times(A, NOTCHES) == (5, 10)
    # the second machine
    assert tuple(b - 2 * a for a, b in zip(B[0], B[1], strict=True)) == (0, 0, 1, 3)
    assert tuple(c - a for a, c in zip(B[0], B[2], strict=True)) == (0, 0, 2, 6)
    assert tuple(2 * a + 3 * b for a, b in C) == (2, 7, 8)
    assert tuple(2 * b - 3 * a for a, b in zip(B[0], B[1], strict=True)) == B[2]
    assert rank(B) == 2 == rank(flip(B)) and all(times(B, v) == (0, 0, 0) for v in B_NULL) and rank(B_NULL) == 2
    assert times(flip(B), B_TEST) == (0, 0, 0, 0)
    assert tuple(times(flip(R), row) for row in C) == B
    # think about it: 5 rows, 7 columns, rank 3
    assert (3, 7 - 3, 3, 5 - 3) == (3, 4, 3, 2)
    print('ok')
