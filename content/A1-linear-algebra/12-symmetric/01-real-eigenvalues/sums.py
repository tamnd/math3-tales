"""The numbers of A1 12.1: two teapots on springs, three pushes, a quarter turn, and one pair of arrows multiplied twice."""
from cmath import sqrt as csqrt
from math import acos, degrees, hypot

K = [[2, -1], [-1, 2]]  # the force on each cart, for one step of each cart
TURN = [[0, -1], [1, 0]]
B = [[2, 1], [0, 1]]  # real eigenvalues, and not symmetric
A3 = [[3, 2, 1], [2, 5, 4], [1, 4, 7]]
PUSHES = [(1, 0), (0, 1), (2, 1), (1, 1), (1, -1)]
X, Y = (1, 2), (3, 1)  # the pair of arrows of the rule


def times(m, v):
    return tuple(sum(a * b for a, b in zip(row, v, strict=True)) for row in m)


def dot(a, b):
    return sum(p * q for p, q in zip(a, b, strict=True))


def turned(m):
    return [list(r) for r in zip(*m, strict=True)]


def eigenvalues(m):
    (a, b), (c, d) = m
    root = csqrt((a + d) ** 2 - 4 * (a * d - b * c))
    return ((a + d - root) / 2, (a + d + root) / 2)


def springs(x1, x2):
    """The three springs: the wall, the middle and the other wall. Each pulls with 1 for each step."""
    return (x1 + (x1 - x2), x2 + (x2 - x1))


if __name__ == '__main__':
    assert all(times(K, p) == springs(*p) for p in PUSHES)
    assert [times(K, p) for p in PUSHES] == [(2, -1), (-1, 2), (3, 0), (1, 1), (3, -3)]
    assert turned(K) == K and turned(A3) == A3 and turned(B) != B and turned(TURN) != TURN
    assert eigenvalues(K) == (1, 3) and eigenvalues(TURN) == (-1j, 1j) and eigenvalues(B) == (1, 2)
    assert dot((1, 1), (1, -1)) == 0
    # the rule: the matrix changes sides
    assert times(K, X) == (0, 3) and times(K, Y) == (5, -1)
    assert dot(times(K, X), Y) == dot(X, times(K, Y)) == 3
    assert times(B, X) == (4, 2) and times(B, Y) == (7, 1)
    assert dot(times(B, X), Y) == 14 and dot(X, times(B, Y)) == 9
    # the machine B: directions (1, 0) and (1, -1), and 45 degrees between their lines
    assert times(B, (1, 0)) == (2, 0) and times(B, (1, -1)) == (1, -1)
    assert round(degrees(acos(1 / hypot(1, -1)))) == 45
    # the quarter turn has the eigenvalue i, and with -i in place of i the eigenvalue -i
    assert times(TURN, (1, -1j)) == (1j, 1) == (1j * 1, 1j * -1j) and times(TURN, (1, 1j)) == (-1j, 1) == (-1j * 1, -1j * 1j)
    # one piece of the rule: the -1 meets the 2 of x and the 3 of y on both sides
    assert K[0][1] * X[1] * Y[0] == X[1] * K[1][0] * Y[0] == -6
    # a number with an i, times its mirror image
    assert (2 + 3j) * (2 - 3j) == 13
    # think about it
    assert eigenvalues([[1, 4], [4, 1]]) == (-3, 5) and dot(times([[1, 4], [4, 1]], (1, 1)), (1, -1)) == 0
    print('ok')
