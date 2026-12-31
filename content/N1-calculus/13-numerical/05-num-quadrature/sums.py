"""The numbers of N1 13.5. The flow is 1000/t barrels an hour, t hours after noon, and the hour goes from 1 to 2."""
from fractions import Fraction as F
from math import ceil, log, sqrt

TRUE = 1000 * log(2)


def flow(t):
    return F(1000) / t


def planks(f, n, a=F(1), b=F(2)):
    """The trapezoidal rule with n pieces."""
    h = (b - a) / n
    return h * ((f(a) + f(b)) / 2 + sum(f(a + k * h) for k in range(1, n)))


def laths(f, n, a=F(1), b=F(2)):
    """Simpson's rule: n pieces, one lath for each two of them."""
    h = (b - a) / n
    return h / 3 * sum(f(a + k * h) * (1 if k in (0, n) else 4 if k % 2 else 2) for k in range(n + 1))


READINGS = [flow(F(k, 4)) for k in range(4, 9)]
PRINTED = [round(x, 1) for x in READINGS]     # the table shows them to a tenth
PLANKS = {n: float(planks(flow, n)) for n in (1, 2, 4, 8)}
LATHS = {n: float(laths(flow, n)) for n in (2, 4, 8)}


def start(t):
    """The flow in the first hour after the opening, as an example with a steep start."""
    return 1000 * sqrt(t)


if __name__ == '__main__':
    print('readings', [round(float(x), 2) for x in READINGS])
    print('planks', PLANKS, [round(v - TRUE, 3) for v in PLANKS.values()])
    print('laths ', LATHS, [round(v - TRUE, 4) for v in LATHS.values()])
    assert PRINTED == [1000, 800, F('666.7'), F('571.4'), 500]
    # the printed readings give the same numbers, up to the last digit that is shown
    a, b, c, d, e = PRINTED
    assert round(float(a / 2 + b + c + d + e / 2) / 4, 1) == 697.0 and float((a / 2 + c + e / 2) / 2) == 708.35
    assert round(float(a + 4 * b + 2 * c + 4 * d + e) / 12, 2) == 693.25 and round(float(a + 4 * b + c), 1) == 4866.7
    assert [round(PLANKS[n], 1) for n in (1, 2, 4, 8)] == [750, 708.3, 697.0, 694.1]
    assert [round(PLANKS[n] - TRUE, 1) for n in (1, 2, 4)] == [56.9, 15.2, 3.9] and round(PLANKS[8] - TRUE, 2) == .97
    assert [round(LATHS[n] - TRUE, d) for n, d in ((2, 1), (4, 2), (8, 4))] == [1.3, .11, .0074]
    # one lath over the first half hour, the long way: plank, bulge, two thirds
    left, mid, right = READINGS[:3]
    assert round(float((left + right) / 2), 1) == 833.3 and round(float((left + right) / 2 - mid), 1) == 33.3
    mean = (left + right) / 2 - F(2, 3) * ((left + right) / 2 - mid)
    assert mean == (left + 4 * mid + right) / 6 and round(float(mean), 1) == 811.1 and round(float(mean / 2), 1) == 405.6
    second = (READINGS[2] + 4 * READINGS[3] + READINGS[4]) / 6
    assert round(float(second), 1) == 575.4 and round(float(second / 2), 1) == 287.7
    assert (mean + second) / 2 == laths(flow, 4) and round(LATHS[4], 2) == 693.25
    # the curve lies below its chords: the largest gap below one plank, two planks
    # right for cubics, and not for the fourth power
    for p in range(4):
        assert laths(lambda x, p=p: x**p, 2, F(-1), F(3)) == (F(3)**(p + 1) - F(-1)**(p + 1)) / (p + 1)
    one, half = laths(lambda x: x**4, 2, F(-1), F(1)), laths(lambda x: x**4, 2, F(-1, 2), F(1, 2))
    assert (one, half) == (F(2, 3), F(1, 48)) and (one - F(2, 5)) / (half - F(1, 80)) == 32
    assert round(float(one - F(2, 5)), 3) == .267 and round(float(half - F(1, 80)), 4) == .0083
    # the bill: a begun barrel counts
    assert (ceil(LATHS[4]), ceil(PLANKS[2])) == (694, 709)
    assert planks(lambda x: x**3, 2, F(0), F(2)) == 5 and laths(lambda x: x**3, 2, F(0), F(2)) == 4
    # the bound of the box: at most 2 for the bend, 24 for the fourth derivative of 1/t
    assert all(PLANKS[n] - TRUE <= 2000 / 12 / n**2 for n in PLANKS) and all(LATHS[n] - TRUE <= 24000 / 180 / n**4 for n in LATHS)
    # the steep start
    whole = 2000 / 3
    p = {n: planks(start, n, 0., 1.) - whole for n in (2, 4, 8, 16)}
    s = {n: laths(start, n, 0., 1.) - whole for n in (2, 4, 8, 16)}
    print('steep', p, s)
    print([round(p[n] / p[2 * n], 2) for n in (2, 4, 8)], [round(s[n] / s[2 * n], 2) for n in (2, 4, 8)])
    assert [round(-p[n]) for n in (4, 8)] == [23, 9] and [round(-s[n], 1) for n in (4, 8)] == [10.1, 3.6]
    # the exercises
    assert laths(lambda x: x * x, 2, F(0), F(6)) == 72 and planks(lambda x: x * x, 2, F(0), F(6)) == 81
