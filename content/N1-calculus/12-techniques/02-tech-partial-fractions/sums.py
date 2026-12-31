"""The numbers of N1 12.2. The figures use the same functions."""
from fractions import Fraction as Q
from math import atan, isclose, log, pi


def pot(x):
    return (5 * x + 1) / ((x - 1) * (x + 2))


def first(x):
    return 2 / (x - 1)


def second(x):
    return 3 / (x + 2)


def covered(x):
    """The pot with the thumb on the factor x - 1."""
    return (5 * x + 1) / (x + 2)


def twice(x):
    return 1 / (x * (x + 1) ** 2)


def whole(x):
    return 1 / (x * (x * x + 1))


def low(x):
    return x * x / (x * x - 1)


def area(f, a, b, n=20000):
    h = (b - a) / n
    return h * sum(f(a + (k + .5) * h) for k in range(n))


if __name__ == '__main__':
    for x in (Q(3), Q(7, 2), Q(-5), Q(1, 3)):
        assert pot(x) == first(x) + second(x)
        assert covered(x) == 2 + 3 * (x - 1) / (x + 2)
        assert pot(x) - first(x) == 3 * (x - 1) / ((x - 1) * (x + 2)) == second(x)
        assert twice(x) == 1 / x - 1 / (x + 1) - 1 / (x + 1) ** 2
        assert twice(x) - 1 / x == -(x + 2) / (x + 1) ** 2
        assert whole(x) == 1 / x - x / (x * x + 1)
        assert low(x) == 1 + 1 / (x * x - 1) == 1 + Q(1, 2) / (x - 1) - Q(1, 2) / (x + 1)
        assert (x + 3) / (x * x + 2 * x + 5) == (x + 1) / ((x + 1) ** 2 + 4) + 2 / ((x + 1) ** 2 + 4)
        assert 1 / ((x - 2) * (x - 5)) == Q(-1, 3) / (x - 2) + Q(1, 3) / (x - 5)
        assert x ** 3 / (x * x - 1) == x + x / (x * x - 1) == x + Q(1, 2) / (x - 1) + Q(1, 2) / (x + 1)
    assert pot(Q(3)) == Q(16, 10) and first(Q(3)) == 1 and second(Q(3)) == Q(6, 10)
    assert [round(covered(x), 4) for x in (1.1, 1.01, 1.001)] == [2.0968, 2.0100, 2.0010]
    assert covered(Q(1)) == 2 and Q(5 * -2 + 1, -2 - 1) == 3
    cost = 2 * log(3) + 3 * log(6 / 4)
    assert round(cost, 2) == 3.41 and isclose(area(pot, 2, 4), cost, rel_tol=1e-6)
    assert round(2 * log(3), 2) == 2.20 and round(3 * log(1.5), 2) == 1.22
    assert twice(Q(1)) == Q(1, 4) == 1 - Q(1, 2) - Q(1, 4)
    assert round(log(4 / 3) - 1 / 6, 3) == .121 and isclose(area(twice, 1, 2), log(4 / 3) - 1 / 6, rel_tol=1e-6)
    assert round(log(2) - log(2.5) / 2, 3) == .235 and isclose(area(whole, 1, 2), log(2) - log(2.5) / 2, rel_tol=1e-6)
    assert low(Q(3)) == Q(9, 8) and Q(1, 2) / 2 - Q(1, 2) / 4 == Q(1, 8)
    for x, two in ((3, Q(1, 8)), (10, Q(1, 99)), (-7, Q(1, 48))):
        assert Q(1, 2) / (x - 1) - Q(1, 2) / (x + 1) == two and low(Q(x)) == 1 + two
    # Think about it
    assert round(log(2) / 3, 3) == .231 and isclose(area(lambda x: 1 / ((x - 2) * (x - 5)), 6, 8), log(2) / 3, rel_tol=1e-6)
    third = .5 * log(8 / 4) + pi / 4
    assert round(third, 3) == 1.132 and isclose(area(lambda x: (x + 3) / (x * x + 2 * x + 5), -1, 1), third, rel_tol=1e-6)
    assert isclose(atan(1), pi / 4)
    print('ok')
