"""The numbers of N1 15.4: the wave at mark 3, the curve 1/x above mark 1, and the flat valley."""
from fractions import Fraction as F
from math import exp, factorial, sin

WAVE = [F(0), F(1), F(0), F(-1, 6), F(0), F(1, 120), F(0), F(-1, 5040)]


def wave(x, last):
    """The lamp of the wave after wick number last."""
    return sum((-1) ** (n // 2) * F(x) ** n / factorial(n) for n in range(1, last + 1, 2))


def bound(x, last):
    return F(x) ** (last + 1) / factorial(last + 1)


def valley(x):
    return exp(-1 / x ** 2) if x else 0.


ROWS = [(n, float(wave(3, n)), abs(float(wave(3, n)) - sin(3)), float(bound(3, n))) for n in range(1, 14, 2)]


def slopes(order):
    """Coefficients of P in u = 1/x, where the slope number order of the valley is P(1/x) e^(-1/x^2)."""
    p = {0: 1}
    for _ in range(order):
        q = {}
        for k, c in p.items():
            q[k + 1] = q.get(k + 1, 0) - k * c       # the slope of x^-k
            q[k + 3] = q.get(k + 3, 0) + 2 * c       # the slope of -1/x^2 is 2/x^3
        p = q
    return p


if __name__ == '__main__':
    assert [f'{h:.4f} {e:.4f} {b:.4f}' for _, h, e, b in ROWS] == [
        '3.0000 2.8589 4.5000', '-1.5000 1.6411 3.3750', '0.5250 0.3839 1.0125', '0.0911 0.0500 0.1627',
        '0.1453 0.0042 0.0163', '0.1409 0.0002 0.0011', '0.1411 0.0000 0.0001']
    assert all(e <= b for *_, e, b in ROWS) and f'{sin(3):.4f}' == '0.1411'
    assert [f'{float(wave(1, n)):.4f}' for n in (1, 3, 5, 7)] == ['1.0000', '0.8333', '0.8417', '0.8415'] and f'{sin(1):.4f}' == '0.8415'
    assert f'{1 - sin(1):.2f}' == '0.16' and float(bound(1, 1)) == .5 and exp(-1) == valley(1) and exp(-4) == valley(.5)
    # 3^n / n!: it grows, and from wick 5 on each is at most half of the one before
    b = [F(3) ** n / factorial(n) for n in range(20)]
    assert b[1] < b[2] == b[3] > b[4] and all(b[n + 1] <= b[n] / 2 for n in range(5, 19))
    # 1/x above mark 1: slopes 1, -1, 2, -6, 24
    assert [(-1) ** n * factorial(n) for n in range(5)] == [1, -1, 2, -6, 24]
    x = F(3, 2)
    assert abs(sum((-1) ** n * (x - 1) ** n for n in range(100)) - 1 / x) < F(1, 10 ** 29)
    # the valley
    assert [f'{valley(x):.2g}' for x in (2, 1, .5, .3, .2, .1)] == ['0.78', '0.37', '0.018', '1.5e-05', '1.4e-11', '3.7e-44']
    assert valley(.1) / .1 ** 10 < 1e-33 and valley(.05) / .05 ** 50 < 1e-100
    for order in range(9):
        near = [abs(sum(c * x ** -k for k, c in slopes(order).items())) * exp(-1 / x ** 2) / x for x in (.05, .06)]
        assert max(near) < 1e-80
    assert slopes(1) == {1: 0, 3: 2}
    # answers
    assert all(F(1, 2 - F(1, 3)) == F(3, 5) for _ in [0]) and abs(sum(F(1, 3) ** n / 2 ** (n + 1) for n in range(40)) - F(3, 5)) < F(1, 10 ** 30)
    assert all(1 + 3 * (x - 1) + 3 * (x - 1) ** 2 + (x - 1) ** 3 == x ** 3 for x in map(F, range(-3, 6)))
    assert -factorial(10) == -3628800
    print('ok')
