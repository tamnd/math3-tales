"""The numbers of A1 6.5: one gate, measured from the wall and from the hammock."""
from fractions import Fraction as F


def times(m, n):
    return [[sum(row[k] * n[k][j] for k in range(len(n))) for j in range(len(n[0]))] for row in m]


def use(m, v):
    return tuple(sum(a * b for a, b in zip(row, v, strict=True)) for row in m)


def trace(m):
    return sum(m[i][i] for i in range(len(m)))


WALL = [[2, 1], [1, 2]]  # the plan of the first draughtsman
HAMMOCK = [[3, 0], [0, 1]]  # the plan of the second one
B1, B2 = (1, 1), (1, -1)
P = [[1, 1], [1, -1]]
BACK = [[F(1, 2), F(1, 2)], [F(1, 2), F(-1, 2)]]
ONE = [[1, 0], [0, 1]]
LEAN = [[1, 1], [0, 1]]
U1, U2 = (1, 2), (-2, 1)  # along the slanted mirror and across it
FLIP = [[1, 0], [0, -1]]
MIRROR = [[F(-3, 5), F(4, 5)], [F(4, 5), F(3, 5)]]


if __name__ == '__main__':
    assert use(P, (2, 1)) == (3, 1) and use(BACK, (3, 1)) == (2, 1) and times(BACK, P) == ONE == times(P, BACK)
    assert use(WALL, (3, 1)) == (7, 5) and use(HAMMOCK, (2, 1)) == (6, 1) and use(P, (6, 1)) == (7, 5)
    assert use(HAMMOCK, (3, 1)) == (9, 1)  # the wall numbers in the hammock plan: another arrow
    assert use(P, (3, 1)) == (4, 2)  # what the hammock numbers (3, 1) mean on the floor
    assert use(P, (9, 1)) == (10, 8) == use(WALL, (4, 2))
    assert times(BACK, times(WALL, P)) == HAMMOCK
    assert use(WALL, B1) == (3, 3) and use(WALL, B2) == B2
    assert trace(WALL) == trace(HAMMOCK) == 4 and trace(ONE) == trace(LEAN) == 2 and times(BACK, times(ONE, P)) == ONE
    m = ONE
    for _ in range(10):
        m = times(WALL, m)
    assert 3 ** 10 == 59049 and use(m, (3, 1)) == (118099, 118097) == use(P, (2 * 59049, 1))
    turn = [[1, -2], [2, 1]]
    assert use(MIRROR, U1) == U1 and use(MIRROR, U2) == (2, -1) and times(MIRROR, MIRROR) == ONE
    assert times(MIRROR, turn) == times(turn, FLIP)
    for v, (a, b) in (((1, 0), (F(1, 5), F(-2, 5))), ((0, 1), (F(2, 5), F(1, 5)))):
        assert tuple(a * x + b * y for x, y in zip(U1, U2, strict=True)) == v
        assert tuple(a * x - b * y for x, y in zip(U1, U2, strict=True)) == use(MIRROR, v)
    x, y = [[1, 2], [3, 4]], [[0, 1], [5, 1]]
    assert trace(times(x, y)) == 1 * 0 + 2 * 5 + 3 * 1 + 4 * 1 == 17 == 0 * 1 + 1 * 3 + 5 * 2 + 1 * 4 == trace(times(y, x))
    # think about it
    q = [[2, 1], [1, 1]]
    assert use(q, (-1, 5)) == (3, 4)
    assert times([[1, 1], [0, 1]], [[1, 2], [0, 3]]) != times([[1, 2], [0, 3]], [[1, 1], [0, 1]])
    assert times([[1, -1], [0, 1]], times([[1, 2], [0, 3]], [[1, 1], [0, 1]])) == [[1, 0], [0, 3]]
    assert trace([[1, 0], [0, 2]]) == 3 and trace([[1, 0], [0, 3]]) == 4
    print('A1 6.5: all sums are right')
