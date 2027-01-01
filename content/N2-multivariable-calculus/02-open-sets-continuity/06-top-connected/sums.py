"""The numbers of N2 2.6: the thistles, the half circle round them, the heights on the way, the brook and the temperatures on the fence."""
from fractions import Fraction as F
from math import cos, hypot, pi, sin, sqrt

THISTLES, ROUND, BROOK = 20, 50, 10
TIMES = [0, .25, .5, .75, 1]


def slope(x, y):
    """The height of the round meadow, as in tale 2.5."""
    return (.6 * x + .8 * y) / 10


def way(t):
    """The sheep of the west walks round the north side."""
    return -ROUND * cos(pi * t), ROUND * sin(pi * t)


def south(t):
    return -ROUND * cos(pi * t), -ROUND * sin(pi * t)


def straight(t, a=(-50, 0), b=(50, 0)):
    return (1 - t) * a[0] + t * b[0], (1 - t) * a[1] + t * b[1]


if __name__ == '__main__':
    table = [(round(way(t)[0], 1) + 0, round(way(t)[1], 1) + 0, round(slope(*way(t)), 2)) for t in TIMES]
    assert table == [(-50, 0, -3), (-35.4, 35.4, .71), (0, 50, 4), (35.4, 35.4, 4.95), (50, 0, 3)]
    assert all(abs(hypot(*way(k / 200)) - 50) < 1e-9 for k in range(201))
    # the straight way is among the thistles from t = 0.3 to t = 0.7
    assert straight(.5) == (0, 0) and all((hypot(*straight(k / 10)) > THISTLES) == (k < 3 or k > 7) for k in range(11))
    # height 0 on both ways, in whole numbers, and a part of the circle is enough for the way
    assert hypot(-40, 30) == ROUND == hypot(40, -30) and F(6 * -40 + 8 * 30, 100) == 0 == F(6 * 40 - 8 * 30, 100)
    assert min(slope(*south(k / 1000)) for k in range(1001)) < -4.99
    # the example of Stevin
    assert 324 ** 3 == 300 * 324 + 33915024 and [x ** 3 > 300 * x + 33915024 for x in (100, 200, 300, 400, 1000)] == [False, False, False, True, True]
    # the swinging curve takes 1 and -1 as near to the post as you like
    for k in range(1, 50):
        assert round(sin(1 / (1 / (2 * pi * k + pi / 2))), 9) == 1 and round(sin(1 / (1 / (2 * pi * k - pi / 2))), 9) == -1
    # a round meadow is convex
    for a, b in (((60, 80), (-100, 0)), ((0, 100), (99, 1)), ((-30, 40), (64, -48))):
        assert all(hypot(*straight(k / 20, a, b)) <= 100 + 1e-9 for k in range(21))
    # the temperatures on the fence
    a, b = 7, 4
    assert a - b == 3 and b - a == -3
    warm = [5 + 2 * cos(k * pi / 180) + sin(k * pi / 60) for k in range(360)]
    gap = [warm[k] - warm[(k + 180) % 360] for k in range(360)]
    assert any(gap[k] * gap[(k + 1) % 360] <= 0 for k in range(360)) and all(abs(gap[k] + gap[(k + 180) % 360]) < 1e-9 for k in range(360))
    assert round(50 * sqrt(.5), 1) == 35.4
    print('ok')
