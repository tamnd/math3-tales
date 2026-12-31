"""The numbers of N1 12.1: a table of antiderivatives, each one tested by its derivative, and four slips of the well digger."""
from math import asin, atan, cos, e, exp, isclose, log, pi, sin, sqrt, tan


def slope(F, x, h=1e-5):
    return (F(x + h) - F(x - h)) / (2 * h)


def area(f, a, b, n=20000):
    """The middle sum with n thin strips."""
    w = (b - a) / n
    return w * sum(f(a + (i + .5) * w) for i in range(n))


# what the tool opens, what it gives, and places where the test is made
DRAWER = {
    'x^2': (lambda x: x ** 2, lambda x: x ** 3 / 3, (-2, 0, 1, 3)),
    'x^(1/2)': (sqrt, lambda x: 2 / 3 * x ** 1.5, (.5, 1, 4)),
    '1/x': (lambda x: 1 / x, lambda x: log(abs(x)), (-3, -.5, .5, 3)),
    'e^x': (exp, exp, (-1, 0, 2)),
    'sin': (sin, lambda x: -cos(x), (-1, 0, 2)),
    'cos': (cos, sin, (-1, 0, 2)),
    '1/cos^2': (lambda x: 1 / cos(x) ** 2, tan, (-1, 0, 1.2)),
    '1/(1+x^2)': (lambda x: 1 / (1 + x * x), atan, (-3, 0, 2)),
    '1/sqrt(1-x^2)': (lambda x: 1 / sqrt(1 - x * x), asin, (-.9, 0, .5)),
    'ln': (log, lambda x: x * log(x) - x, (.3, 1, 5)),
}
WELL = 3 ** 3 / 3                       # x^2 hours a metre, down to 3 metres
CLAY, WRONG = (e ** 2 - 1) / 2, e ** 2 - 1  # e^(2x) hours a metre, one metre deep
PARTNER = log(2) / 2                    # x/(1+x^2) from 0 to 1
ROOT = 52 / 9                           # x^2 sqrt(1+x^3) from 0 to 2
DEEP = 1.5                              # the well with two bills

if __name__ == '__main__':
    for f, F, places in DRAWER.values():
        assert all(isclose(slope(F, x), f(x), rel_tol=1e-6, abs_tol=1e-8) for x in places)
    assert WELL == 9 and isclose(area(lambda x: x * x, 0, 3), 9, rel_tol=1e-6)
    assert isclose(area(lambda x: exp(2 * x), 0, 1), CLAY, rel_tol=1e-6)
    assert round(CLAY, 2) == 3.19 and round(WRONG, 2) == 6.39
    assert round(CLAY * 60) == 192 and round(WRONG * 60) == 383          # 8:00 + 3 h 12 min = 11:12, 8:00 + 6 h 23 min = 14:23
    assert isclose(area(lambda x: x / (1 + x * x), 0, 1), PARTNER, rel_tol=1e-6) and round(PARTNER, 3) == .347
    assert isclose(area(lambda x: x * x * sqrt(1 + x ** 3), 0, 2), ROOT, rel_tol=1e-6) and round(ROOT, 2) == 5.78
    assert all(isclose(slope(lambda t: 2 / 9 * (1 + t ** 3) ** 1.5, x), x * x * sqrt(1 + x ** 3), rel_tol=1e-6) for x in (.5, 1, 2))
    A, O = lambda x: sin(x) ** 2, lambda x: -cos(x) ** 2
    assert all(isclose(slope(A, x), 2 * sin(x) * cos(x), abs_tol=1e-8) and isclose(slope(O, x), 2 * sin(x) * cos(x), abs_tol=1e-8) for x in (0, .4, 1.1, 1.5))
    assert all(isclose(A(x) - O(x), 1) for x in (0, .3, 1, 1.5))
    assert [f'{v:.3f}' for v in (A(0), A(DEEP), O(0), O(DEEP))] == ['0.000', '0.995', '-1.000', '-0.005']
    assert isclose(area(lambda x: 1 / x ** 2, -2, -1), .5, rel_tol=1e-6) and isclose(area(lambda x: 1 / x ** 2, 1, 2), .5, rel_tol=1e-6)
    assert -1 / 1 - (-1 / -1) == -2                                      # what the tool says across the gap
    assert round(area(lambda x: exp(-x * x), 0, 1), 4) == .7468 and round(area(lambda x: exp(-x * x), 0, 2), 4) == .8821
    # think about it: 1/(1+4x^2) from 0 to 1/2, and tan
    assert isclose(area(lambda x: 1 / (1 + 4 * x * x), 0, .5), pi / 8, rel_tol=1e-6) and round(pi / 8, 3) == .393
    assert all(isclose(slope(lambda t: -log(cos(t)), x), tan(x), rel_tol=1e-6, abs_tol=1e-9) for x in (0, .7, 1.4))
    print('ok')
