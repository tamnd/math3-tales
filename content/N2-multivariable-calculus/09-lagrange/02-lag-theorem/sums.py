"""The numbers of N2 9.2: the best height on a path that is moved, the yard with round corners, and the path with a sharp tip."""
from fractions import Fraction as F
from math import isclose, sqrt


def p(t):
    return 3 * t - t ** 3


def h(x, y):
    """The height in metres on the map of the hut."""
    return 1200 + 100 * (p(x) + p(y))


def best(c):
    """The greatest height on the path x + y = c, for 0 < c <= 2."""
    return h(c / 2, c / 2)


def price(c):
    """The number between the two arrows at the best place of the path x + y = c."""
    return 300 * (1 - (c / 2) ** 2)


MOVED = [F(1), F(101, 100), F(11, 10), F(3, 2), F(2)]


def farthest(c):
    """The greatest x^2 + y^2 on x^4 + y^4 = c."""
    return sqrt(2 * c)


if __name__ == '__main__':
    assert [best(c) for c in MOVED] == [1475, F('1477.242475'), F('1496.725'), F('1565.625'), 1600]
    assert [best(c) - 1475 for c in MOVED] == [0, F('2.242475'), F('21.725'), F('90.625'), 125]
    assert [(best(c) - 1475) / (c - 1) for c in MOVED[1:]] == [F('224.2475'), F('217.25'), F('181.25'), 125]
    assert [price(c) for c in (F(1), F(3, 2), F(2))] == [225, F('131.25'), 0]
    for c in MOVED:  # the height on the moved path depends on x(c - x) only, and this product is greatest in the middle
        for k in range(-8, 30):
            x = F(k, 10)
            assert h(x, c - x) == 1200 + 100 * (3 * c - c ** 3 + 3 * c * x * (c - x))
            assert x * (c - x) == c * c / 4 - (x - c / 2) ** 2
    # any step to the new path gains the same, up to a much smaller rest
    for u in (F(0), F(1, 200), F(1, 100), F(2, 100)):
        v = F(1, 100) - u
        assert 225 * u + 225 * v == F(9, 4) and abs(h(F(1, 2) + u, F(1, 2) + v) - 1475 - F(9, 4)) < F(1, 10)
    # the yard: f = x^2 + y^2 on x^4 + y^4 = 1
    corner = 2 ** -.25
    assert round(corner, 3) == .841 and isclose(2 * corner ** 4, 1) and isclose(2 * corner ** 2, sqrt(2))
    number = 1 / (2 * corner ** 2)  # from 2x = 4 number x^3
    assert isclose(number, sqrt(2) / 2) and round(number, 3) == .707 and isclose(2 * corner, 4 * number * corner ** 3)
    assert 2 * 1 == 4 * F(1, 2) * 1 ** 3
    assert round(sqrt(2), 3) == 1.414 and round(sqrt(sqrt(2)), 3) == 1.189
    values = [(k / 400) ** 2 + sqrt(1 - (k / 400) ** 4) for k in range(401)]
    assert isclose(max(values), sqrt(2), abs_tol=1e-4) and isclose(min(values), 1)
    assert round(farthest(1.01), 4) == 1.4213 and round(farthest(1.01) - farthest(1), 4) == .0071 and round(number * .01, 4) == .0071
    # the pointed path y^2 = x^3, the height x, and the arrow (-3x^2, 2y) of the condition
    assert (-3 * 0 ** 2, 2 * 0) == (0, 0)
    print('ok')
