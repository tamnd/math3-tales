"""The numbers of N1 12.7. The figures use the same functions."""
from math import e, exp, factorial, gamma, isclose, lgamma, log, pi, sqrt


def fac(x):
    """The factorial from the area, also between the whole numbers."""
    return gamma(x + 1)


def hump(t, n):
    return exp(n * log(t) - t) if t > 0 else (1 if n == 0 else 0)


def area(f, a, b, n=40000):
    h = (b - a) / n
    return h * sum(f(a + (k + .5) * h) for k in range(n))


def stirling(n):
    return sqrt(2 * pi * n) * (n / e) ** n


if __name__ == '__main__':
    assert [round(t ** 3 * exp(-t), d) for t, d in ((5, 2), (10, 3), (20, 5))] == [.84, .045, .00002]
    for n in (0, 1, 2, 3, 4):
        assert isclose(area(lambda t, n=n: hump(t, n), 0, 60), factorial(n), rel_tol=1e-4)
    # one half
    assert round(fac(.5), 4) == .8862 == round(sqrt(pi) / 2, 4)
    assert isclose(area(lambda x: 2 * x * x * exp(-x * x), 0, 8), sqrt(pi) / 2, rel_tol=1e-6)
    assert round(fac(1.5), 4) == 1.3293 and round(fac(2.5), 4) == 3.3234
    low = min(range(1, 1000), key=lambda i: fac(i / 1000)) / 1000
    assert round(low, 2) == .46 and round(fac(low), 4) == .8856
    # the hump of ten
    assert round((10 / e) ** 10) == 453999 and factorial(10) == 3628800 and hump(10, 10) > hump(9.9, 10) and hump(10, 10) > hump(10.1, 10)
    # the hump of a hundred beside the bell
    rows = {-20: (.099, .135), -10: (.585, .607), 0: (1, 1), 10: (.626, .607), 20: (.171, .135)}
    for u, row in rows.items():
        got = exp(100 * log(1 + u / 100) - u), exp(-u * u / 200)
        assert tuple(round(v, 3) for v in got) == row
    # Stirling
    for n, a, d in ((1, .9221, 4), (2, 1.919, 3), (5, 118.02, 2), (10, 3598696, 0)):
        assert round(stirling(n), d) == a
    assert [round(factorial(n) / stirling(n), 4) for n in (1, 2, 5, 10)] == [1.0844, 1.0422, 1.0168, 1.0084]
    assert factorial(10) - 3598696 == 30104 and len(str(factorial(100))) == 158
    assert round(100 * (exp(lgamma(101) - 100 * log(100) + 100 - .5 * log(200 * pi)) - 1), 2) == .08
    lg = 100 * log(100, 10) - 100 * log(e, 10) + .5 * log(200 * pi, 10)
    assert int(lg) == 157 and round(10 ** (lg - 157), 2) == 9.32 and round(factorial(100) / 10 ** 157, 2) == 9.33
    # Think about it
    assert round(fac(100.5) / factorial(100), 3) == 10.037
    p = 1
    for k in range(1, 11):
        p *= (2 * k / (2 * k - 1)) * (2 * k / (2 * k + 1))
    assert round(p, 3) == 1.534 and round(pi / 2, 3) == 1.571
    assert isclose(gamma(.5), sqrt(pi)) and round(sqrt(pi), 3) == 1.772
    print('ok')
