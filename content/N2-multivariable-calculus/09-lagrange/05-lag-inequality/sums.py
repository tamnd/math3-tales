"""The numbers of N2 9.5: the goat in the three-cornered field, the field beyond the summit, the round field and the pointed field."""
from fractions import Fraction as F
from math import cos, isclose, pi, sin, sqrt


def p(t):
    return 3 * t - t ** 3


def h(x, y):
    """The height on the map of the hut in metres, x and y in kilometres."""
    return 1200 + 100 * (p(x) + p(y))


def arrow(x, y):
    return 300 * (1 - x * x), 300 * (1 - y * y)


def best(c):
    """The height of the goat in the field x, y >= 0, x + y <= c, for c from 0 to 3."""
    return 1200 + 200 * p(min(c / 2, 1))


def price(c):
    return max(300 * (1 - c * c / 4), 0)


def bowl(x, y):
    """The height of the round field of radius 1."""
    return x * x + 2 * y * y - x


ROUND = [((.5, 0), None), ((1, 0), .5), ((-1, 0), 1.5), ((-.5, sqrt(3) / 2), 2), ((-.5, -sqrt(3) / 2), 2)]


def highest(c, n=60):
    """The highest place among the points of a fine net in the field x, y >= 0, x + y <= c."""
    step = F(1, n)
    net = [k * step for k in range(int(2 * n) + 1)]
    return max((h(x, y), x, y) for x in net for y in net if x + y <= c)


if __name__ == '__main__':
    assert highest(1) == (1475, F(1, 2), F(1, 2)) and h(0, 1) == h(1, 0) == 1400 and h(0, 0) == 1200
    assert highest(3) == (1600, 1, 1)
    assert arrow(F(1, 2), F(1, 2)) == (225, 225) and arrow(1, 1) == (0, 0) and arrow(F(3, 2), F(3, 2)) == (-375, -375)
    assert h(F(3, 2), F(3, 2)) == 1425 and h(1, 2) == h(2, 1) == 1200
    assert max(h(F(k, 60), 3 - F(k, 60)) for k in range(60, 121)) == 1425
    # x = y is the only level place on the third side: p'(x) = p'(y) with x + y = 3 gives x = y
    assert [k for k in range(60, 121) if arrow(F(k, 60), 0)[0] == arrow(3 - F(k, 60), 0)[0]] == [90]
    # a step of 10 metres outwards, 10 metres inwards
    assert round(best(1.01) - best(1), 2) == 2.24 and round(h(1.49, 1.49) - h(1.5, 1.5), 1) == 7.4
    assert h(-2, 1) == 1600 and -2 + 1 <= 1
    # the price is the slope of the best height
    for c in (.5, 1, 1.5, 2.5):
        assert isclose((best(c + 1e-5) - best(c - 1e-5)) / 2e-5, price(c), abs_tol=1e-2)
    assert [price(c) for c in (0, 1, 1.5, 2, 2.5)] == [300, 225, 131.25, 0, 0]
    assert best(1.5) == 1565.625 and best(2) == best(3) == 1600
    # the corner: the field 0 <= x, y <= 1/2 and the east fence moved by 10 metres
    assert max(h(F(i, 40), F(j, 40)) for i in range(21) for j in range(21)) == 1475
    assert round(h(.51, .5) - h(.5, .5), 2) == 2.23
    # the round field
    assert [bowl(*q) if q[1] == 0 else round(bowl(*q), 9) for q, _ in ROUND] == [-.25, 0, 2, 2.25, 2.25]
    for (x, y), number in ROUND:
        a, b = 2 * x - 1, 4 * y
        assert (a, b) == (0, 0) if number is None else isclose(a, 2 * number * x) and isclose(b, 2 * number * y, abs_tol=1e-12)
    edge = [bowl(cos(k * pi / 1800), sin(k * pi / 1800)) for k in range(3600)]
    assert isclose(max(edge), 2.25) and isclose(min(edge), 0, abs_tol=1e-12) and round(edge[300], 2) == .38
    print('ok')
