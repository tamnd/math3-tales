"""Every number of N1 4.7: the floor, its slanted lines, the squares inside, the two dice, 23 times 14 and the bill for which it fails."""
from fractions import Fraction as F
from itertools import accumulate
from math import exp, factorial, isclose, sqrt

H = F(1, 2)


def slab(i, k):
    return H ** (i + k)


def line(a, b, n):
    """Slanted line number n: all a[i] b[n-i]."""
    return sum(a[i] * b[n - i] for i in range(n + 1))


halves = [H ** i for i in range(60)]
LINES = [line(halves, halves, n) for n in range(30)]
PAID = list(accumulate(LINES))
roots = [(-1) ** n / sqrt(n + 1) for n in range(400)]
BAD = [line(roots, roots, n) for n in range(300)]


def dice(total):
    return sum(1 for i in range(1, 7) for k in range(1, 7) if i + k == total)


if __name__ == '__main__':
    assert [[1 / slab(i, k) for k in range(4)] for i in range(3)] == [[1, 2, 4, 8], [2, 4, 8, 16], [4, 8, 16, 32]]
    assert LINES[:7] == [1, 1, F(3, 4), H, F(5, 16), F(3, 16), F(7, 64)]
    assert [float(x) for x in PAID[:5]] == [1, 2, 2.75, 3.25, 3.5625] and float(PAID[5]) == 3.75
    assert all(LINES[n] == (n + 1) * H ** n for n in range(30)) and 4 - PAID[29] < F(1, 10 ** 6)
    assert isclose(sum(.25 ** k for k in range(60)), 4 / 3)                              # only the stair
    side = sum(halves[:5])                                                              # the square of 25 slabs
    assert side == F(31, 16) and f'{float(side ** 2):.3f}' == '3.754' and f'{float(PAID[8]):.3f}' == '3.957'
    square = {(i, k) for i in range(5) for k in range(5)}
    triangle = {(i, k) for i in range(9) for k in range(9) if i + k <= 8}
    assert square <= triangle and side ** 2 < PAID[8] < sum(halves[:9]) ** 2 < 4
    assert all(max(i, k) > 4 for i in range(20) for k in range(20) if i + k > 8)
    assert 3 + 4 + 6 + 8 == (1 + 2) * (3 + 4) == 21
    assert 2 - side == F(1, 16) and 4 - PAID[8] <= 2 * 2 * (2 - side) == F(1, 4)          # the two edges outside the square
    # digits and dice
    assert 23 * 14 == 322 == 2 * 100 + 11 * 10 + 12 and 2 * 4 + 3 * 1 == 11
    assert [dice(t) for t in range(2, 13)] == [1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1]
    # growth
    e = lambda x: sum(F(x) ** n / factorial(n) for n in range(25))
    x, y = F(1, 3), F(3, 5)
    p = lambda x: [x ** n / factorial(n) for n in range(12)]
    assert all(line(p(x), p(y), n) == (x + y) ** n / factorial(n) for n in range(12))
    assert f'{float(e(1)):.3f}' == '2.718' and f'{float(e(1) ** 2):.3f}' == '7.389' == f'{float(e(2)):.3f}' and isclose(float(e(1)), exp(1))
    # where it fails
    assert [f'{abs(v):.3f}' for v in BAD[:5]] == ['1.000', '1.414', '1.655', '1.816', '1.935']
    assert all(abs(v) >= 1 - 1e-12 for v in BAD) and all((v > 0) == (n % 2 == 0) for n, v in enumerate(BAD))
    assert all(abs(roots[i] * roots[n - i]) >= 1 / (n + 1) - 1e-12 for n in range(50) for i in range(n + 1))
    s = list(accumulate(roots))
    assert f'{(s[-1] + s[-2]) / 2:.3f}' == '0.605'
    # questions
    thirds = [F(1, 3) ** i for i in range(60)]
    assert [line(halves, thirds, n) for n in range(3)] == [1, F(5, 6), F(19, 36)] and isclose(float(sum(halves) * sum(thirds)), 3)
    assert isclose(float(sum((n + 1) * thirds[n] for n in range(60))), 9 / 4)
    print('ok')
