"""The numbers of N2 6.1. The slope of the warden is f = x^3 y + y^2, and the post stands at (1, 2).
Each derivative is calculated twice: by its rule, and from heights or slopes nearby."""
from fractions import Fraction as F


def f(x, y):
    return x**3 * y + y**2


def east(x, y):
    return 3 * x**2 * y


def north(x, y):
    return x**3 + 2 * y


def bends(x, y):
    """f_xx, f_xy, f_yx, f_yy."""
    return 6 * x * y, 3 * x**2, 3 * x**2, 2


POST = (F(1), F(2))
STEPS = [F(1, 10), F(1, 100), F(1, 1000)]


def carried(rule, dx, dy):
    """The slope after the step, its growth, and the growth for one rope."""
    x, y = POST
    there = rule(x + dx, y + dy)
    return there, there - rule(x, y), (there - rule(x, y)) / (dx + dy)


def three(height, t, s):
    """Three heights in a row: the two climbs, their difference, and the difference divided by the square of the step."""
    a, b, c = height(t - s), height(t), height(t + s)
    return (b - a, c - b), c - 2 * b + a, (c - 2 * b + a) / s**2


def corners():
    """The steps (u, v) from the post at which both numbers of the board have changed by 1 or -1, by the four bends."""
    a, b, c, d = bends(*POST)
    return [((d * p - b * q) / (a * d - b * c), (a * q - c * p) / (a * d - b * c)) for p, q in ((1, 1), (1, -1), (-1, -1), (-1, 1))]


if __name__ == '__main__':
    x, y = POST
    assert (east(x, y), north(x, y)) == (6, 5)
    assert (east(2, 2), north(2, 2)) == (24, 12) and (east(1, 3), north(1, 3)) == (9, 7)
    tiny = F(1, 10**9)
    assert abs((f(x + tiny, y) - f(x, y)) / tiny - 6) < F(1, 10**6) and abs((f(x, y + tiny) - f(x, y)) / tiny - 5) < F(1, 10**6)
    assert [carried(east, s, 0) for s in STEPS] == [(F('7.26'), F('1.26'), F('12.6')), (F('6.1206'), F('0.1206'), F('12.06')),
                                                     (F('6.012006'), F('0.012006'), F('12.006'))]
    assert three(lambda t: f(t, y), x, F(1, 10)) == ((F('0.542'), F('0.662')), F('0.12'), 12)
    assert carried(north, F(1, 10), 0) == (F('5.331'), F('0.331'), F('3.31')) and carried(north, F(1, 100), 0)[2] == F('3.0301')
    assert carried(east, 0, F(1, 10)) == (F('6.3'), F('0.3'), 3) and carried(north, 0, F(1, 10)) == (F('5.2'), F('0.2'), 2)
    assert bends(x, y) == (12, 3, 3, 2)
    for i, (rule, dx, dy) in enumerate([(east, 1, 0), (east, 0, 1), (north, 1, 0), (north, 0, 1)]):
        assert abs(carried(rule, dx * tiny, dy * tiny)[2] - bends(x, y)[i]) < F(1, 10**6)
    # the step of 10 metres east and 20 metres north
    h, k = F(1, 10), F(1, 5)
    assert (6 + 12 * h + 3 * k, 5 + 3 * h + 2 * k) == (F('7.8'), F('5.7'))
    assert (east(x + h, y + k), north(x + h, y + k)) == (F('7.986'), F('5.731'))
    # how far the old board is right to within 1
    assert round(100 / 12) == 8 and round(100 / 3) == 33 and 100 / 2 == 50
    for u, v in corners():
        assert abs(12 * u + 3 * v) == 1 and abs(3 * u + 2 * v) == 1
    # the twist xy, from three heights and from four corners
    assert three(lambda t: t * 3, F(1), F(1))[2] == 0 and (2 * 2 - 2 * 1 - 1 * 2 + 1) == 1
    # answers
    assert (east(2, 1), north(2, 1)) == (12, 10) and bends(2, 1) == (12, 12, 12, 2)
    assert (14 - 10, 15 - 14, 15 - 28 + 10) == (4, 1, -3)
    assert [three(lambda t: 6 * t**2 + 3 * t * v + v**2, F(u), F(1, 10))[2] for u, v in ((0, 0), (5, 7))] == [12, 12]
    # the summit of the map of the hut: slope 0 and bend -600, in metres and kilometres
    p = lambda t: 1200 + 100 * (3 * t - t**3) + 200
    assert p(F(1)) == 1600 and three(p, F(1), F(1, 100))[2] == -600
