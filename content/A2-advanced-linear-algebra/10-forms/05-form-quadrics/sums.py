"""The numbers of A2 10.5: near a place of rest a floor is a quadratic form."""
from fractions import Fraction as F
from itertools import product
from math import comb


def f(x, y):
    return x ** 4 - 2 * x ** 2 + y ** 2


def shifted(a):
    """The coefficients of 1, h, h², h³, h⁴ in f(a + h, 0)."""
    return [comb(4, k) * a ** (4 - k) - 2 * (comb(2, k) * a ** (2 - k) if k < 3 else 0) for k in range(5)]


def near(h, k):
    """The quadratic floor near (1, 0)."""
    return -1 + 4 * h * h + k * k


def mixed(x, y):
    return x * x + 3 * x * y + y * y


def beside(x, y):
    return x * x + 4 * x * y + y * y - 2 * x - 4 * y


STEPS = [F(1), F(1, 2), F(1, 10), F(1, 100)]
RESTS = [(-1, 0), (0, 0), (1, 0)]
FLAT = [('x⁴ + y²', lambda x, y: x ** 4 + y ** 2), ('−x⁴ + y²', lambda x, y: -x ** 4 + y ** 2)]

if __name__ == '__main__':
    assert shifted(1) == [-1, 0, 4, 4, 1] == [shifted(-1)[0], -shifted(-1)[1], shifted(-1)[2], -shifted(-1)[3], shifted(-1)[4]]
    assert shifted(0) == [0, 0, -2, 0, 1]
    assert shifted(F(1, 2)) == [F(-7, 16), F(-3, 2), F(-1, 2), 2, 1]
    for a in [F(n, 7) for n in range(-20, 21)]:
        s = shifted(a)
        assert s[1] == 4 * a ** 3 - 4 * a == 4 * a * (a - 1) * (a + 1)
        assert all(sum(c * h ** k for k, c in enumerate(s)) == f(a + h, 0) for h in STEPS)
    assert [(f(1 + h, 0), near(h, 0), f(1 + h, 0) - near(h, 0)) for h in STEPS] == [
        (8, 3, 5), (F(9, 16), 0, F(9, 16)), (F(-9559, 10000), F(-96, 100), F(41, 10000)),
        (F('-0.99959599'), F('-0.9996'), F('0.00000401'))]
    # near (1, 0) no place is lower: 4h³ takes away at most a tenth of 4h²
    for i, j in product(range(-20, 21), repeat=2):
        h, k = F(i, 200), F(j, 200)
        assert f(1 + h, k) + 1 >= F(18, 5) * h * h + k * k
    assert f(F(1, 10), 0) < 0 < f(0, F(1, 10))
    # second derivatives by differences of a polynomial: 12x² − 4 and 2
    for a, want in ((1, 8), (-1, 8), (0, -4)):
        assert 12 * a * a - 4 == want == 2 * shifted(a)[2]
    assert [mixed(1, 0), mixed(0, 1), mixed(1, 1), mixed(1, -1)] == [1, 1, 5, -1]
    assert all(mixed(F(x), F(y)) == (x + F(3, 2) * y) ** 2 - F(5, 4) * y * y for x, y in product(range(-5, 6), repeat=2))
    assert 1 * 1 - F(3, 2) ** 2 == F(-5, 4) and 2 * 2 - 3 * 3 == -5
    assert FLAT[0][1](F(1, 10), 0) == F(1, 10000) and FLAT[1][1](F(1, 10), 0) == -F(1, 10000)
    # the shifted floor
    for x, y in product(range(-5, 6), repeat=2):
        assert beside(x, y) == (x - 1) ** 2 + 4 * (x - 1) * y + y * y - 1
    # points on the surfaces x² + y² − z² = 1, 0, −1
    assert [a * a + b * b - c * c for a, b, c in ((1, 0, 0), (1, 0, 1), (0, 0, 1))] == [1, 0, -1]
    # answers
    assert all(x ** 3 - 3 * x + y * y == -2 + 3 * (x - 1) ** 2 + (x - 1) ** 3 + y * y for x, y in product(range(-5, 6), repeat=2))
    assert all(x ** 3 - 3 * x + y * y == 2 - 3 * (x + 1) ** 2 + (x + 1) ** 3 + y * y for x, y in product(range(-5, 6), repeat=2))
    assert all(3 * x * x + 2 * x * y + 3 * y * y == 2 * (x + y) ** 2 + (x - y) ** 2 for x, y in product(range(-5, 6), repeat=2))
    print('ok')
