"""The numbers of the workshop of N1 7: the two sides of an instant, the mirror on the curve, the cube of sugar, the puzzles."""
from fractions import Fraction as F
from math import factorial


def way(case, x):
    """The four curves of the play, counted from the place that is asked about."""
    if case == 0:
        return ((10 + x) ** 2 - 100) / 10
    if case == 1:
        return max(0, 2 * x)
    if case == 2:
        return abs(x) ** (1 / 3) * (1 if x > 0 else -1)
    return 2 * x if x < 0 else 3 * x * x


def sides(case, h):
    return -way(case, -h) / h, way(case, h) / h


def mirror(x):
    """Where the line across the curve y = x^2/10 at x meets the upright axis."""
    return F(x * x, 10) + F(x) / F(x, 5)


def shell(n):
    return 3 * n * n, 3 * n, 1


if __name__ == '__main__':
    got = [[tuple(round(v, 3) for v in sides(c, h)) for h in (1, .1, .01, .001)] for c in range(4)]
    assert got[0] == [(1.9, 2.1), (1.99, 2.01), (1.999, 2.001), (2.0, 2.0)]
    assert got[1] == [(0, 2)] * 4
    assert [round(a, 1) for a, b in got[2]] == [1.0, 4.6, 21.5, 100.0] and all(a == b for a, b in got[2])
    assert got[3] == [(2, 3), (2, .3), (2, .03), (2, .003)]
    # the mirror always meets the axis 5 above the point
    assert [mirror(x) - F(x * x, 10) for x in (2, 4, 5, 6, 8)] == [5] * 5
    assert [mirror(x) for x in (2, 4, 5, 6, 8)] == [F(27, 5), F(33, 5), F(15, 2), F(43, 5), F(57, 5)]
    # the sugar
    assert 3 ** 3 - 2 ** 3 == 19 and 6 ** 3 == 216 < 331 < 7 ** 3
    assert shell(4) == (48, 12, 1) and sum(shell(4)) == 5 ** 3 - 4 ** 3 == 61 and sum(shell(10)) == 331 and shell(10) == (300, 30, 1)
    assert [round(100 * shell(n)[0] / sum(shell(n))) for n in (1, 4, 10, 100)] == [43, 79, 91, 99]
    # puzzles
    assert [3 * x * x - 12 * x for x in (0, 4)] == [0, 0]
    assert 2 * 1 - 1 == 1
    assert all(4 + 2 * a * (0 - a) == -4 for a in (2, -2))
    f = lambda x: x ** 3 + 2 * x
    assert (f(1), f(2)) == (3, 12) and (3 + 2, 12 + 2) == (5, 14)
    assert 20 * 30 + 10 * 30 + 10 * 20 == 1100 and 11 * 21 * 31 - 6000 == 1161
    for a, h in ((F(3), F(1, 7)), (F(-2), F(5))):
        assert ((a + h) ** 2 - (a - h) ** 2) / (2 * h) == 2 * a
    x = F(1, 3)
    d = [factorial(n) / (1 - x) ** (n + 1) for n in range(5)]
    e = F(1, 10 ** 8)
    for n in range(4):
        assert abs((factorial(n) / (1 - x - e) ** (n + 1) - d[n]) / e - d[n + 1]) < F(1, 1000)
    # the two posts
    assert F(1000, 200) == 5
    print('ok')
