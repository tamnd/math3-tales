"""The numbers of N2 5.2: two handles, two wheels, two dials, and a bell that rings at 10."""
from fractions import Fraction as F


def wheels(x, y):
    return x + y * y, x * y


def dials(u, v):
    return u * v, u + v


def first(x, y):
    """The table of the wheels: one row for each wheel, one column for each handle."""
    return [[1, 2 * y], [y, x]]


def second(u, v):
    """The table of the dials: one row for each dial, one column for each wheel."""
    return [[v, u], [1, 1]]


def times(a, b):
    return [[sum(p * q for p, q in zip(row, col, strict=True)) for col in zip(*b, strict=True)] for row in a]


def det(m):
    return m[0][0] * m[1][1] - m[0][1] * m[1][0]


def inverse(m):
    d = F(det(m))
    return [[m[1][1] / d, -m[0][1] / d], [-m[1][0] / d, m[0][0] / d]]


HERE = (1, 2)
WHEELS, DIALS = wheels(*HERE), dials(*wheels(*HERE))
ONE, TWO = first(*HERE), second(*WHEELS)
ALL = times(TWO, ONE)
WRONG = times(second(*HERE), ONE)
QUIET = (F('-0.05'), F('0.03'))
AFTER = dials(*wheels(1 + QUIET[0], 2 + QUIET[1]))

if __name__ == '__main__':
    assert WHEELS == (5, 2) and DIALS == (10, 7)
    assert ONE == [[1, 4], [2, 1]] and TWO == [[2, 5], [1, 1]] and ALL == [[12, 13], [3, 5]]
    assert WRONG[0] == [4, 9]
    assert times(ONE, TWO) == [[6, 9], [5, 11]]  # the tables in the wrong order
    # the second way: small steps to both sides of each handle
    h = F(1, 1000)
    for j in range(2):
        up, down = (dials(*wheels(1 + s * h * (j == 0), 2 + s * h * (j == 1))) for s in (1, -1))
        for i in range(2):
            assert abs((up[i] - down[i]) / (2 * h) - ALL[i][j]) < F(1, 10 ** 5)
    # handle 1 turned by 0.01
    assert wheels(F('1.01'), 2) == (F('5.01'), F('2.02')) and dials(F('5.01'), F('2.02')) == (F('10.1202'), F('7.03'))
    # one handle, three wheels, two dials
    assert times([[1, 0, 2], [0, 1, 1]], [[1], [2], [3]]) == [[7], [5]]
    # areas
    assert det(ONE) == -7 and det(TWO) == -3 and det(ALL) == 21 == det(ONE) * det(TWO)
    # the way back
    back = inverse(ALL)
    assert times(back, ALL) == [[1, 0], [0, 1]] and [[21 * c for c in r] for r in back] == [[5, -13], [-3, 12]]
    assert tuple(r[0] * F('-0.21') for r in back) == QUIET
    assert [r[0] * QUIET[0] + r[1] * QUIET[1] for r in ALL] == [F('-0.21'), 0]
    u, v = wheels(F('0.95'), F('2.03'))
    assert (u, v) == (F('5.0709'), F('1.9285')) and AFTER[1] == F('6.9994')
    assert round(float(AFTER[0]), 3) == 9.779 and round(10 - float(AFTER[0]), 3) == .221
    assert [r[0] * QUIET[0] + r[1] * QUIET[1] for r in ONE] == [F('0.07'), F('-0.07')]
    # a place where the handles do the same: no way back
    assert first(2, 1) == [[1, 2], [1, 2]] and det(first(2, 1)) == 0
    # think about it
    assert det(first(0, 1)) == -2 and wheels(0, 1) == (1, 0) and second(1, 0) == [[0, 1], [1, 1]]
    assert times(second(1, 0), first(0, 1)) == [[1, 0], [2, 2]] and det([[1, 0], [2, 2]]) == 2
    print('ok')
