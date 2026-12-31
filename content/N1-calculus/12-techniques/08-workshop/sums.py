"""The numbers of the workshop N1 12.8. The figures use the same functions."""
from math import comb, cos, e, exp, factorial, isclose, log, log10, pi, sin, sqrt


def total(n, p=2):
    return sum(1 / k ** p for k in range(1, n + 1))


def marks(n, p=2):
    """The two marks after n steps: the sum and the slide from n+1 on, the sum and the slide from n on."""
    s = total(n, p)
    return s + 1 / ((p - 1) * (n + 1) ** (p - 1)), s + 1 / ((p - 1) * n ** (p - 1))


def share(n):
    """The share of throws of 2n coins with exactly n heads."""
    return comb(2 * n, n) / 4 ** n


def area(f, a, b, n=20000):
    h = (b - a) / n
    return h * sum(f(a + (k + .5) * h) for k in range(n))


if __name__ == '__main__':
    # the paper around the candle
    assert round(pi * 2.2, 1) == 6.9 and round(6.9 * 2.2 / 2, 1) == 7.6
    assert isclose(area(lambda t: sin(t) ** 2, 0, pi), pi / 2, rel_tol=1e-6) and round(pi / 2, 3) == 1.571
    assert isclose(sin(.7) ** 2, .5 - .5 * cos(1.4))
    # the coins
    assert 10 * 9 * 8 * 7 * 6 == 30240 == 252 * 120
    assert isclose(sqrt(4 * pi * 7) / (2 * pi * 7), 1 / sqrt(7 * pi))
    assert comb(10, 5) == factorial(10) // factorial(5) ** 2 == 252 and 2 ** 10 == 1024
    assert round(share(5), 3) == .246 and round(1 / sqrt(5 * pi), 3) == .252 and round(60 * share(5)) == 15
    assert [round(1 / (5 * (h / 60) ** 2), 2) for h in (13, 15, 17)] == [4.26, 3.2, 2.49]
    assert round(1 / (5 * share(5) ** 2), 2) == 3.30 and round(1 / (50 * share(50) ** 2), 2) == 3.16
    # the play
    rows = {1: (1, 1.5, 2), 2: (1.25, 1.5833, 1.75), 5: (1.4636, 1.6303, 1.6636), 10: (1.5498, 1.6407, 1.6498), 32: (1.6142, 1.6445, 1.6454)}
    for n, row in rows.items():
        got = (total(n), *marks(n))
        assert tuple(round(v, 4) for v in got) == row, got
    gap = lambda n, p=2: marks(n, p)[1] - marks(n, p)[0]
    assert gap(32) < .001 < gap(31) and gap(10, 3) < .001 < gap(9, 3)
    assert pi ** 2 / 6 - total(1000) < .001 < pi ** 2 / 6 - total(999)
    assert abs(sum(marks(32)) / 2 - pi ** 2 / 6) < .00001 and round(sum(marks(32)) / 2, 5) == 1.64494
    assert round(total(32, 1), 2) == 4.06 and round(sum(marks(10, 3)) / 2, 4) == 1.2021
    # the puzzles
    assert isclose(area(lambda x: x ** 2 * exp(x), 0, 1), e - 2, rel_tol=1e-6) and round(e - 2, 3) == .718
    assert isclose(area(lambda x: x * exp(x * x), 0, 1), (e - 1) / 2, rel_tol=1e-6) and round((e - 1) / 2, 3) == .859
    assert isclose(area(lambda x: 1 / (4 - x * x), 0, 1), log(3) / 4, rel_tol=1e-6) and round(log(3) / 4, 3) == .275
    assert isclose(area(lambda x: sqrt(4 - x * x), 0, 2), pi, rel_tol=1e-5)
    assert isclose(area(lambda x: x * (1 + x) ** -3, 0, 2000, 400000), .5, rel_tol=3e-3)
    assert isclose(area(lambda x: sqrt(sin(x)) / (sqrt(sin(x)) + sqrt(cos(x))), 0, pi / 2), pi / 4, rel_tol=1e-6) and round(pi / 4, 3) == .785
    assert isclose(area(lambda x: 1 / (x * (x + 1)), 1, 5000, 1000000), log(2), rel_tol=1e-3)
    assert round(1000 * log10(1000 / e) + .5 * log10(2000 * pi), 1) == 2567.6 and len(str(factorial(1000))) == 2568
    assert isclose(area(lambda x: exp(2 * x - x * x), -8, 10), e * sqrt(pi), rel_tol=1e-6) and round(e * sqrt(pi), 3) == 4.818
    s = sum(k ** -1.5 for k in range(1, 100001)) + 2 / sqrt(100000.5)
    assert round(s, 3) == 2.612
    print('ok')
