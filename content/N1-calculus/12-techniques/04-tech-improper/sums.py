"""The numbers of N1 12.4. The figures use the same functions."""
from fractions import Fraction as Q
from math import atan, exp, isclose, log, pi, sin, sqrt


def bill(b):
    """The bill of the endless well from 1 to b metres, at 4/x^2 coins a metre."""
    return 4 * (1 - 1 / b)


def other(b):
    """The bill of the neighbour, at 4/x coins a metre."""
    return 4 * log(b)


def price(p):
    """The integral of 1/x^p from 1 on, for p above 1."""
    return 1 / (p - 1)


def area(f, a, b, n=40000):
    h = (b - a) / n
    return h * sum(f(a + (k + .5) * h) for k in range(n))


if __name__ == '__main__':
    assert [bill(Q(b)) for b in (2, 4, 10, 100, 1000)] == [2, 3, Q(36, 10), Q(396, 100), Q(3996, 1000)]
    assert [bill(Q(2 * b)) - bill(Q(b)) for b in (1, 2, 4, 8)] == [2, 1, Q(1, 2), Q(1, 4)] and bill(400) == 3.99
    assert isclose(area(lambda x: 4 / x ** 2, 1, 10), 3.6, rel_tol=1e-6)
    assert [round(other(b), 1) for b in (2, 4, 10, 100, 1000)] == [2.8, 5.5, 9.2, 18.4, 27.6]
    assert round(4 * log(2), 2) == 2.77 and all(isclose(other(2 * b) - other(b), 4 * log(2)) for b in (1, 3, 50))
    assert round(exp(25) / 1e9, 1) == 72.0 and isclose(other(exp(25)), 100)      # metres, that is 72 million km
    assert .45 < exp(25) / 1.496e11 < .5
    assert [round(price(p)) for p in (2, 1.5, 1.1, 1.01)] == [1, 2, 10, 100]
    b = 50.
    for p in (.5, .9, 1.5, 2, 3):
        assert isclose(area(lambda x: x ** -p, 1, b, 200000), (b ** (1 - p) - 1) / (1 - p), rel_tol=1e-4)
    # the chimney
    assert isclose(2 - 2 * sqrt(.04), 1.6) and isclose(2 - 2 * sqrt(.0001), 1.98) and isclose(area(lambda x: 1 / sqrt(x), .04, 1), 1.6, rel_tol=1e-6)
    # the slip that nobody can work out
    assert round(exp(-1), 3) == .368 and round(area(lambda x: exp(-x * x), 1, 8), 3) == .139
    assert all((2 + sin(k / 10)) / (k / 10) >= 1 / (k / 10) for k in range(10, 900))      # the fourth village
    for p in (.5, .8, 1, 3):      # the axes exchanged
        y = .3 ** -p
        assert isclose(y ** (-1 / p), .3)
    # two ends
    assert isclose(area(lambda x: x, -10, 20), 150) and isclose(area(lambda x: x, -10, 10), 0, abs_tol=1e-9)
    assert isclose(2 * atan(1e9), pi, rel_tol=1e-6)
    # sin x / x^2, both signs
    assert all(0 <= sin(x) / x ** 2 + 1 / x ** 2 <= 2 / x ** 2 for x in (1, 2.5, 4, 5.5, 9))
    # Think about it
    assert isclose(area(lambda x: x * exp(-x), 0, 60), 1, rel_tol=1e-6)
    assert all(isclose(sum(n * (2 / n ** 3) / 2 for n in range(1, N)), sum(1 / n ** 2 for n in range(1, N))) for N in (5, 50))
    print('ok')
