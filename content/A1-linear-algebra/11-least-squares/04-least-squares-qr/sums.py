"""The numbers of A1 11.4: the five Sundays in the great book, a machine with four windows, and the way through A = QR."""
from fractions import Fraction as F
from math import asin, degrees, isclose, sqrt

WEEKS, TALL, MIDDLE = [1560, 1561, 1562, 1563, 1564], [2, 3, 5, 5, 8], 1562
SMALL = [t - MIDDLE for t in WEEKS]
SW, SWW, SY, SWY = sum(WEEKS), sum(t * t for t in WEEKS), sum(TALL), sum(t * y for t, y in zip(WEEKS, TALL, strict=True))


def four(x):
    """What the machine keeps: the first four figures of a number."""
    return float(f'{x:.4g}')


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


ONES = [1] * 5
R11, R12, R22 = sqrt(5), 1562 * sqrt(5), sqrt(10)
Q1, Q2 = [1 / R11] * 5, [t / R22 for t in SMALL]
C1, C2 = dot(Q1, TALL), dot(Q2, TALL)
PARTS = 105.8, 19.6, 1.6  # the squared length 127 in three parts

if __name__ == '__main__':
    assert (SW, SWW, SY, SWY) == (7810, 12_199_230, 23, 35_940)
    # exact: 70 and 50; with four figures: 100 and 0
    assert (5 * SWY, SW * SY, 5 * SWW, SW * SW) == (179_700, 179_630, 60_996_150, 60_996_100)
    assert F(5 * SWY - SW * SY, 5 * SWW - SW * SW) == F(70, 50) == F(14, 10)
    assert (four(SW), four(SWY), four(SWW)) == (7810, 35940, 12_200_000)
    assert (5 * four(SWY), four(SW * SY), 5 * four(SWW), four(SW * SW)) == (179_700, 179_600, 61_000_000, 61_000_000)
    # the two columns are nearly parallel: the angle is a twentieth of a degree, which clock hands reach half a second after noon
    angle = degrees(asin(sqrt((5 * SWW - SW * SW) / (5 * SWW))))
    assert isclose(angle, .052, abs_tol=.001) and .5 < angle / (6 - .5) * 60 < .6
    # the figures: 1560 and 1562 differ in the fourth, the two products in the seventh
    assert next(i for i, (a, b) in enumerate(zip('1560', '1562', strict=True), 1) if a != b) == 4
    assert next(i for i, (a, b) in enumerate(zip('60996150', '60996100', strict=True), 1) if a != b) == 7
    # weeks counted from the middle
    assert SMALL == [-2, -1, 0, 1, 2] and dot(ONES, SMALL) == 0 and dot(SMALL, SMALL) == 10 and dot(SMALL, TALL) == 14 and SY / 5 == 4.6
    assert F(SW, 5) == 1562 and four(R11) == 2.236 and four(R22) == 3.162 and isclose(four(R12), 3493)
    # A = QR
    for i in range(5):
        assert isclose(Q1[i] * R11, 1) and isclose(Q1[i] * R12 + Q2[i] * R22, WEEKS[i])
    assert isclose(dot(Q1, Q1), 1) and isclose(dot(Q2, Q2), 1) and abs(dot(Q1, Q2)) < 1e-15
    assert isclose(four(C1), 10.29) and isclose(four(C2), 4.427)
    # the stairs, exact and with four figures at every step
    b, a = C2 / R22, (C1 - R12 * C2 / R22) / R11
    assert isclose(b, 1.4) and isclose(a, -2182.2) and isclose(a + b * MIDDLE, 4.6)
    mb = four(4.427 / 3.162)
    product = four(3493 * mb)
    rest = four(10.29 - product)
    assert mb == 1.4 and product == 4890 and rest == -4880 and four(rest / 2.236) == -2182
    # the ribbon
    miss = [y - 4.6 - 1.4 * t for t, y in zip(SMALL, TALL, strict=True)]
    assert dot(TALL, TALL) == 127 and all(map(isclose, (C1 ** 2, C2 ** 2, dot(miss, miss)), PARTS)) and isclose(sum(PARTS), 127)
    # Q Q^T y is the fit
    assert all(isclose(C1 * p + C2 * q, 4.6 + 1.4 * t) for p, q, t in zip(Q1, Q2, SMALL, strict=True))
    # think about it: the columns (1, 2, 2) and (3, 3, 0), and b = (6, 3, 3)
    p, q, a2, b = [F(1, 3), F(2, 3), F(2, 3)], [F(2, 3), F(1, 3), F(-2, 3)], [3, 3, 0], [6, 3, 3]
    assert dot(p, p) == dot(q, q) == 1 and dot(p, q) == 0 and dot(p, a2) == 3 and dot(q, a2) == 3
    assert (dot(p, b), dot(q, b)) == (6, 3) and [6 - 3 * 1, 3 * 1] == [3 * 1, 3]
    miss = [y - u - v for y, u, v in zip(b, [1, 2, 2], a2, strict=True)]
    assert miss == [2, -2, 1] and dot(miss, miss) == 9 == dot(b, b) - 36 - 9
    print('ok')
