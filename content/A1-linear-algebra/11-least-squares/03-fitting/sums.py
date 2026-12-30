"""The numbers of A1 11.3: five Sundays, one small tree, and the line that owes the measurements the least."""
from fractions import Fraction as F
from math import isclose

WEEKS, TALL = [0, 1, 2, 3, 4], [2, 3, 5, 5, 8]
NEXT, SILL = 9, 12  # the height on the sixth Sunday, and the height at which the tree covers Saturn
ONE_DAY = [4.9, 5.1, 5, 5.2, 4.8]  # five measurements on the same afternoon, all of week 2
MOON = 384_400 * 1000 * 100  # cm


def solve(m, r):
    """Gauss elimination with exact fractions."""
    n, m = len(m), [[F(v) for v in row] + [F(b)] for row, b in zip(m, r, strict=True)]
    for i in range(n):
        k = next(j for j in range(i, n) if m[j][i])
        m[i], m[k] = m[k], m[i]
        m[i] = [v / m[i][i] for v in m[i]]
        for j in range(n):
            if j != i:
                m[j] = [v - m[j][i] * w for v, w in zip(m[j], m[i], strict=True)]
    return [row[-1] for row in m]


def normal(degree):
    size = range(degree + 1)
    return [[sum(t ** (i + j) for t in WEEKS) for j in size] for i in size], [sum(y * t ** i for t, y in zip(WEEKS, TALL, strict=True)) for i in size]


def curve(degree):
    return solve(*normal(degree))


def value(c, t):
    return sum(k * t ** i for i, k in enumerate(c))


def residual(c):
    return [y - value(c, t) for t, y in zip(WEEKS, TALL, strict=True)]


def area(c):
    return sum(r * r for r in residual(c))


BEST = curve(1)
TOUCHES = [2, 1]  # Oliver's line 2 + t
MEAN = F(sum(WEEKS), 5), F(sum(TALL), 5)

if __name__ == '__main__':
    assert normal(1) == ([[5, 10], [10, 30]], [23, 60]) and BEST == [F(9, 5), F(7, 5)]
    assert residual(BEST) == [F(1, 5), F(-1, 5), F(2, 5), -1, F(3, 5)] and area(BEST) == F(8, 5) and sum(residual(BEST)) == 0
    assert [value(BEST, t) for t in WEEKS] == [F(18, 10), F(32, 10), F(46, 10), 6, F(74, 10)]
    assert residual(TOUCHES) == [0, 0, 1, 0, 2] and area(TOUCHES) == 5
    # no line touches four of the points, so three is the most
    lines = {(F(TALL[j] - TALL[i], j - i), TALL[i] - F(TALL[j] - TALL[i], j - i) * i) for i in range(5) for j in range(i)}
    assert max(sum(b * t + a == y for t, y in zip(WEEKS, TALL, strict=True)) for b, a in lines) == 3
    assert MEAN == (2, F(46, 10)) and value(BEST, 2) == MEAN[1]
    s, h = [t - MEAN[0] for t in WEEKS], [y - MEAN[1] for y in TALL]
    assert [float(v) for v in h] == [-2.6, -1.6, .4, .4, 3.4]
    assert [float(a * b) for a, b in zip(s, h, strict=True)] == [5.2, 1.6, 0, .4, 6.8]
    assert sum(a * b for a, b in zip(s, h, strict=True)) == 14 and sum(a * a for a in s) == 10
    assert isclose(sum(ONE_DAY) / 5, 5)
    # more powers
    table = [(round(float(area(c)), 2), round(float(value(c, 5)), 1), round(float(value(c, 6)), 1)) for c in map(curve, (1, 2, 3, 4))]
    assert table == [(1.6, 8.8, 10.2), (1.31, 9.8, 12.2), (.91, 12.6, 20.6), (0, 27.0, 83.0)], table
    assert [round(float(v), 2) for v in curve(2)] == [2.09, .83, .14]
    assert abs(NEXT - value(BEST, 5)) == F(1, 5) and NEXT - value(curve(4), 5) == -18
    # when does it cover Saturn, and when does it reach the moon
    assert 7 < (SILL - BEST[0]) / BEST[1] < F(74, 10)
    years = float(MOON / BEST[1]) * 7 / 365.25
    assert 525e6 < years < 527e6
    # think about it: a new tree 1, 2, 4 in the weeks 0, 1, 2, and everything two centimetres higher
    assert F(-1 * 1 + 0 * 2 + 1 * 4, 2) == F(3, 2) and F(7, 3) - F(3, 2) == F(5, 6)
    print('ok')
