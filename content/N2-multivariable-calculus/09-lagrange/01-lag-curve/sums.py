"""The numbers of N2 9.1: the straight path beside the summit, the round path on the pass, and a path that only looks as if it stopped."""
from fractions import Fraction as F
from math import cos, isclose, pi, sin, sqrt


def p(t):
    return 3 * t - t ** 3


def h(x, y):
    """The height in metres on the map of the hut."""
    return 1200 + 100 * (p(x) + p(y))


def arrow(x, y):
    """The gradient of the height, in metres for a kilometre."""
    return 300 * (1 - x * x), 300 * (1 - y * y)


PLACES = [(F(k, 4), 1 - F(k, 4)) for k in range(5)]
HEIGHTS = [h(*q) for q in PLACES]
RISES = [arrow(*q)[0] - arrow(*q)[1] for q in PLACES]  # a step (1, -1): one metre east and one metre south, in millimetres
ROUND = sqrt(2)


def pass_height(x, y):
    """The ground on the pass, in metres above its middle. x and y count hundreds of metres."""
    return x * y


if __name__ == '__main__':
    assert HEIGHTS == [1400, F(145625, 100), 1475, F(145625, 100), 1400]
    assert RISES == [300, 150, 0, -150, -300]
    assert [arrow(*q) for q in PLACES] == [(300, 0), (F(28125, 100), F(13125, 100)), (225, 225), (F(13125, 100), F(28125, 100)), (0, 300)]
    for k in range(-40, 81):  # two forms of the height on the whole path, from one edge of the map to the other
        x = F(k, 40)
        assert h(x, 1 - x) == 1200 + 100 * (2 + 3 * x - 3 * x * x) == 1475 - 300 * (x - F(1, 2)) ** 2
    assert h(-1, 2) == h(2, -1) == 800
    # the rises again, with small steps of one metre (a thousandth of a kilometre) instead of a derivative
    for (x, y), rise in zip(PLACES, RISES, strict=True):
        step = F(1, 1000)
        assert abs((h(x + step, y - step) - h(x - step, y + step)) / 2 * 1000 - rise) < F(1, 1000)
    # the level places of the map: none of them lies on the path
    level = [(x, y) for x in (-1, 1) for y in (-1, 1)]
    assert all(arrow(x, y) == (0, 0) and x + y != 1 for x, y in level)
    # the round path: the walk in time and the lowest and the highest place
    for k in range(720):
        t = k * pi / 360
        x, y = ROUND * cos(t), ROUND * sin(t)
        assert isclose(x * x + y * y, 2) and isclose(pass_height(x, y), sin(2 * t), abs_tol=1e-12)
    assert pass_height(1, 1) == pass_height(-1, -1) == 1 and pass_height(-1, 1) == pass_height(1, -1) == -1
    assert all(2 - (x - y) ** 2 == 2 * x * y + (2 - x * x - y * y) for x in range(-3, 4) for y in range(-3, 4))
    # the gradients (y, x) of the height and (2x, 2y) of the circle
    assert (1, 1) == tuple(F(1, 2) * v for v in (2, 2)) and (1, -1) == tuple(F(-1, 2) * v for v in (-2, 2))
    assert 0 * 2 * ROUND + ROUND * 0 == 0  # at (sqrt 2, 0) the two arrows are square
    # the path y = x^3 and the height y
    assert [F(k, 2) ** 3 for k in (-1, 0, 1)] == [F(-1, 8), 0, F(1, 8)]
    assert arrow(F(1, 4), F(3, 4)) == (281.25, 131.25)
    print('ok')
