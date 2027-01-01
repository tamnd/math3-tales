"""The numbers of tale 10.5: the room below the stairs cut both ways, the puddle, the floor without a corner, and the pile in the corner."""
from fractions import Fraction as F
from math import cos, e, exp, isclose, sin

A, B, C = 2, F(3, 2), F(6, 5)  # the pile in the corner reaches so far to the east, to the north and up, in metres


def middle(f, a, b, n=400):
    """The sum with n middles, for a check."""
    h = (b - a) / n
    return h * sum(f(a + (i + .5) * h) for i in range(n))


def twice(f, a, b, low, high, n=400):
    """An iterated integral: outside from a to b, inside from low(u) to high(u). f gets the outer number first."""
    return middle(lambda u: middle(lambda v: f(u, v), low(u), high(u), n), a, b, n)


def level(z):
    """The area of the level slice of the pile at the height z."""
    return F(A * B, 2) * (1 - z / C)**2


if __name__ == '__main__':
    # the room below the stairs: 0 <= x <= y <= 1 with the height exp(y²) decimetres
    north = twice(lambda x, y: exp(y * y), 0, 1, lambda x: x, lambda x: 1)
    east = twice(lambda y, x: exp(y * y), 0, 1, lambda y: 0, lambda y: y)
    assert isclose(north, (e - 1) / 2, rel_tol=1e-4) and isclose(east, (e - 1) / 2, rel_tol=1e-4)
    assert round((e - 1) / 2, 3) == .859
    # the cuts to the east: y long and exp(y²) high
    assert [round(y * exp(y * y), 2) for y in (.25, .5, .75, 1)] == [.27, .64, 1.32, 2.72]
    assert [round(exp(y * y), 2) for y in (.25, .5, .75, 1)] == [1.06, 1.28, 1.76, 2.72]
    # the corridor, the other half of the square, if it had the same height
    corridor = twice(lambda x, y: exp(y * y), 0, 1, lambda x: 0, lambda x: x)
    assert round(corridor, 2) == .60
    # the puddle between y = x² and y = x
    assert F(1, 2) - F(1, 3) == F(2, 3) - F(1, 2) == F(1, 6)
    assert isclose(twice(lambda y, x: 1, 0, 1, lambda y: y, lambda y: y**.5), 1 / 6, rel_tol=1e-3)
    assert F(1, 2) * (F(1, 4) - F(1, 6)) == F(1, 2) * (F(1, 3) - F(1, 4)) == F(1, 24)
    assert isclose(twice(lambda x, y: x * y, 0, 1, lambda x: x * x, lambda x: x), 1 / 24, rel_tol=1e-3)
    # the floor of 2 by 2 without the corner of 1 by 1
    assert 2 * 1 + 1 * 1 == 2 * 2 - 1 * 1 == 3
    # the pile
    assert [float(level(z)) for z in (0, F(3, 10), F(3, 5), F(9, 10), C)] == [1.5, .84375, .375, .09375, 0]
    assert A * B * C / 6 == F(3, 5) == F(A * B, 2) * C / 3
    assert isclose(middle(lambda z: float(level(z)), 0, 1.2, 4000), .6, rel_tol=1e-6)
    # and by heights above the floor: c(1 - x/a - y/b) above the triangle
    lid = twice(lambda x, y: 1.2 * (1 - x / 2 - y / 1.5), 0, 2, lambda x: 0, lambda x: 1.5 * (1 - x / 2))
    assert isclose(lid, .6, rel_tol=1e-3)
    for x, y in ((0, 0), (F(1, 2), F(1, 4)), (1, F(3, 4)), (2, 0)):
        assert C * (1 - F(x) / A - y / B) == F(6, 5) - F(3, 5) * x - F(4, 5) * y and B * (1 - F(x) / A) == F(3, 2) - F(3, 4) * x
        assert F(1, 2) * (F(3, 2) - F(3, 4) * x) * (F(6, 5) - F(3, 5) * x) == F(9, 10) * (1 - F(x) / 2)**2
    assert F(9, 10) * F(2, 3) == F(3, 5)
    # the puzzle: sin(x²) for y <= x <= 1
    assert isclose(twice(lambda y, x: sin(x * x), 0, 1, lambda y: y, lambda y: 1), (1 - cos(1)) / 2, rel_tol=1e-4) and round((1 - cos(1)) / 2, 3) == .230
    print('ok')
