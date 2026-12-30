"""The numbers of A1 8.2: a dial that subtracts, the area of the square, and the equation that comes from it."""
from math import atan2, cos, degrees, radians, sin, sqrt

A = ((2, 1), (1, 2))
PUSH, TURN = ((1, 1), (0, 1)), ((0, -1), (1, 0))
BIG = ((2, 1, 0), (1, 3, 1), (0, 1, 2))
SWEPT = ((2, 1), (0, 1.5))  # A after "row 2 minus half of row 1"
DIAL = (0, .5, 1, 2, 3, 4)
TRIES = 83


def minus(m, lam):
    """The machine A - lambda I."""
    return tuple(tuple(x - lam * (i == j) for j, x in enumerate(row)) for i, row in enumerate(m))


def det(m):
    if len(m) == 1:
        return m[0][0]
    return sum((-1) ** j * m[0][j] * det(tuple(r[:j] + r[j + 1:] for r in m[1:])) for j in range(len(m)))


def go(m, v):
    return tuple(sum(a * x for a, x in zip(row, v, strict=True)) for row in m)


def p(m, lam):
    """det(lambda I - A)"""
    return (-1) ** len(m) * det(minus(m, lam))


def roots(trace, area):
    d = trace ** 2 - 4 * area
    return () if d < 0 else tuple(sorted({(trace - sqrt(d)) / 2, (trace + sqrt(d)) / 2}))


if __name__ == '__main__':
    # none of the 83 chalk lines is right, and number 21 is the nearest miss
    chalk = [k * 180 / TRIES for k in range(1, TRIES + 1)]
    assert min(abs(c - 45) for c in chalk) > .1 and min(abs(c - 135) for c in chalk) > .1
    miss = [min(abs(c - 45), abs(c - 135)) for c in chalk]
    assert {k + 1 for k in range(TRIES) if miss[k] - min(miss) < 1e-9} == {21, 62}
    c21 = radians(chalk[20])
    x, y = go(A, (cos(c21), sin(c21)))
    assert round(chalk[20], 1) == 45.5 and round(degrees(atan2(y, x)), 1) == 45.2
    # the dial
    assert [det(minus(A, k)) for k in DIAL] == [3, 1.25, 0, -1, 0, 3]
    assert minus(A, 1) == ((1, 1), (1, 1)) and go(minus(A, 1), (1, -1)) == (0, 0)
    assert minus(A, 3) == ((-1, 1), (1, -1)) and go(minus(A, 3), (1, 1)) == (0, 0)
    assert minus(A, 2) == ((0, 1), (1, 0))
    assert all(p(A, k / 10) - (k * k / 100 - 4 * k / 10 + 3) < 1e-9 for k in range(60))
    assert roots(4, 3) == (1, 3) and roots(2, 1) == (1,) and roots(0, 1) == () and (16 - 12, 4 - 4, 0 - 4) == (4, 0, -4)
    # three rows
    assert all(p(BIG, k) == k ** 3 - 7 * k ** 2 + 14 * k - 8 for k in range(-3, 9)) and [p(BIG, k) for k in (1, 2, 4)] == [0, 0, 0]
    assert 1 + 2 + 4 == 2 + 3 + 2 and det(BIG) == 8 == 1 * 2 * 4
    # Oliver sweeps first
    assert det(SWEPT) == 3 == det(A) and p(SWEPT, 2) == 0 == p(SWEPT, 1.5) and p(SWEPT, 3) != 0
    # think about it: rows (4, 1) and (2, 3); trace 7 and determinant 10; triangular with 5, 0, -2
    assert roots(4 + 3, 4 * 3 - 1 * 2) == (2, 5) and roots(7, 10) == (2, 5)
    assert p(((5, 1, 4), (0, 0, 7), (0, 0, -2)), 0) == 0 == det(((5, 1, 4), (0, 0, 7), (0, 0, -2)))
    print('ok')
