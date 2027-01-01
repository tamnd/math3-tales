"""The numbers of tale 12.2: what the wind gives on a walk."""
from fractions import Fraction as Q
from math import cos, hypot, isclose, pi, sin, sqrt

STEADY = (2, 1)
WALKS = [(4, 0), (0, 4), (-4, 0), (-1, 2)]  # the walks of the first table
LONG = (4, 3)
PIECES = [1, 2, 4, 10]
TIMES = [Q(0), Q(1, 4), Q(1, 2), Q(3, 4), Q(1)]


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1]


def bent_wind(x, y):
    return y * y, x


def straight(t):
    return t, t


def parabola(t):
    return t, t * t


def straight_rate(t):
    """Wind times velocity on the straight path."""
    return dot(bent_wind(*straight(t)), (1, 1))


def bent_rate(t):
    """Wind times velocity on the path y = x squared."""
    return dot(bent_wind(*parabola(t)), (1, 2 * t))


def in_pieces(path, n, wind=bent_wind):
    """Cut the path in n pieces of equal time. Each piece counts as a straight step with the wind at its middle."""
    total = 0
    for k in range(n):
        a, b = path(Q(k, n)), path(Q(k + 1, n))
        total += dot(wind((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), (b[0] - a[0], b[1] - a[1]))
    return total


def simpson(f, a, b, n=2000):
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if k % 2 else 2) * f(a + k * h) for k in range(1, n)))


if __name__ == '__main__':
    assert [dot(STEADY, w) for w in WALKS] == [8, 4, -8, 0]
    assert dot(STEADY, LONG) == 11 == dot(STEADY, (4, 0)) + dot(STEADY, (0, 3))
    assert hypot(*LONG) == 5 and Q(dot(STEADY, LONG), 5) * 5 == 11
    assert round(hypot(*STEADY), 2) == 2.24
    assert round(dot(STEADY, LONG) / 5, 2) == 2.2
    # the straight path in pieces: 5/6 - 1/(12 n n)
    assert [float(in_pieces(straight, n)) for n in PIECES] == [0.75, 0.8125, 0.828125, 0.8325]
    assert all(in_pieces(straight, n) == Q(5, 6) - Q(1, 12 * n * n) for n in range(1, 40))
    assert dot(bent_wind(Q(1, 4), Q(1, 4)), (Q(1, 2), Q(1, 2))) == Q(5, 32) and dot(bent_wind(Q(3, 4), Q(3, 4)), (Q(1, 2), Q(1, 2))) == Q(21, 32)
    assert dot(bent_wind(0, 0), (1, 1)) == 0 and dot(bent_wind(1, 1), (1, 1)) == 2
    assert [straight_rate(t) for t in TIMES] == [0, Q(5, 16), Q(3, 4), Q(21, 16), 2]
    assert [round(float(bent_rate(t)), 2) for t in TIMES] == [0, 0.13, 0.56, 1.44, 3]
    assert isclose(simpson(straight_rate, 0, 1), 5 / 6) and isclose(simpson(bent_rate, 0, 1), 13 / 15)
    assert Q(1, 3) + Q(1, 2) == Q(5, 6) and Q(1, 5) + Q(2, 3) == Q(13, 15) and Q(13, 15) - Q(5, 6) == Q(1, 30)
    # the two pushes apart: to the north x dy, to the east y squared dx, at the same height the bent way lies at x = root of y
    assert isclose(simpson(lambda y: y, 0, 1), 1 / 2) and abs(simpson(sqrt, 0, 1) - 2 / 3) < 1e-4
    assert Q(2, 3) - Q(1, 2) == Q(1, 6) and Q(1, 3) - Q(1, 5) == Q(2, 15) and Q(1, 6) - Q(2, 15) == Q(1, 30)
    assert dot(STEADY, (Q(4, 5), Q(3, 5))) == Q(11, 5)
    assert abs(in_pieces(parabola, 400) - Q(13, 15)) < Q(1, 100000)
    assert round(5 / 6, 3) == 0.833 and round(13 / 15, 3) == 0.867
    # round the pole
    assert isclose(simpson(lambda t: dot((-sin(t), cos(t)), (-sin(t), cos(t))), 0, 2 * pi), 2 * pi)
    assert abs(simpson(lambda t: dot((cos(t), sin(t)), (-sin(t), cos(t))), 0, 2 * pi)) < 1e-12
    # the largest strength times the length
    assert isclose(hypot(*bent_wind(1, 1)) * sqrt(2), 2) and 5 / 6 < 2
    # the fence: by the map and unrolled
    assert isclose(simpson(lambda t: (1 + 2 * cos(t) * 2 * sin(t) / 4) * 2, 0, pi / 2), pi + 1)
    assert isclose(simpson(lambda s: 1 + sin(s) / 2, 0, pi), pi + 1)
    assert round(pi + 1, 2) == 4.14
    print('ok')
