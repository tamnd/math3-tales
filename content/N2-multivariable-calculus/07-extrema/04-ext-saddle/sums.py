"""The numbers of N2 7.4: twins with the same bends, the saddle for a monkey, and the ground behind the stable."""
from fractions import Fraction as F
from math import cos, isclose, pi, sin


def hollow(x, y):
    return x ** 2 + y ** 4


def through(x, y):
    return x ** 2 - y ** 4


def horse(x, y):
    return x ** 2 - y ** 2


def monkey(x, y):
    return x ** 3 - 3 * x * y ** 2


def stable(x, y):
    """The ground behind the stable. Way and height in hundreds of metres."""
    return (y - x ** 2) * (y - 2 * x ** 2)


def bends(f, e=1e-3):
    """The three second derivatives at (0, 0) by small steps."""
    east, north = ((f(u, v) - 2 * f(0, 0) + f(-u, -v)) / e ** 2 for u, v in ((e, 0), (0, e)))
    return (east, (f(e, e) - f(e, -e) - f(-e, e) + f(-e, -e)) / (4 * e ** 2), north)


if __name__ == '__main__':
    for f, want in ((hollow, (2, 0, 0)), (through, (2, 0, 0)), (horse, (2, 0, -2)), (monkey, (0, 0, 0)), (stable, (0, 0, 2))):
        assert all(abs(a - b) < 1e-4 for a, b in zip(bends(f), want, strict=True))
        assert f(0, 0) == 0 and abs(f(1e-6, 0)) < 1e-11 and abs(f(0, 1e-6)) < 1e-11
    h = F(1, 2)
    assert [hollow(h, 0), hollow(0, h), hollow(h, h)] == [F('0.25'), F('0.0625'), F('0.3125')]
    assert [through(h, 0), through(0, h), through(h, h)] == [F('0.25'), F('-0.0625'), F('0.1875')]
    # the saddle for a monkey on the circle with the radius 1
    for k, want in enumerate((1, 0, -1, 0, 1, 0, -1, 0, 1, 0, -1, 0)):
        u = k * pi / 6
        assert abs(monkey(cos(u), sin(u)) - want) < 1e-12 and abs(cos(3 * u) - want) < 1e-12
    for k in range(50):
        u, r = k * .13, 1 + k / 20
        assert isclose(monkey(r * cos(u), r * sin(u)), r ** 3 * cos(3 * u), abs_tol=1e-9)
    assert F(1, 8) - 3 * F(1, 2) * F(3, 4) == -1
    # the ground behind the stable
    t = F(1, 10)
    assert stable(t, t) == F('0.0072') and stable(0, t) == F('0.01') and stable(t, 0) == F('0.0002') and stable(t, 3 * t * t / 2) == F('-0.000025')
    for m in (F(1), F(1, 10), F(1, 100), F(-1, 3)):
        edge = abs(m) / 2
        for k in range(1, 40):
            x = edge * k / 40
            assert stable(x, m * x) > 0 and stable(-x, -m * x) > 0
            assert stable(x, m * x) == x * x * (m - x) * (m - 2 * x)
        s = 1 if m > 0 else -1
        assert stable(s * edge, m * s * edge) == 0 and stable(s * edge * F(11, 10), m * s * edge * F(11, 10)) < 0
    for x in (t, h, F(1), F(-1, 7)):
        assert stable(x, 3 * x * x / 2) == -x ** 4 / 4
    assert stable(h, F(3, 8)) * 100 == F('-1.5625') and stable(F(1), F(3, 2)) * 100 == -25
    # multiplied out, with the slopes and the bends of the text
    for x, y in ((t, h), (F(-2, 3), F(1, 4)), (F(3), F(5, 2))):
        assert stable(x, y) == y * y - 3 * x * x * y + 2 * x ** 4
        e = F(1, 1000)
        assert abs((stable(x + e, y) - stable(x - e, y)) / (2 * e) - (-6 * x * y + 8 * x ** 3)) < F(1, 1000)
        assert (stable(x, y + e) - stable(x, y - e)) / (2 * e) == 2 * y - 3 * x * x
        assert abs((stable(x + e, y) - 2 * stable(x, y) + stable(x - e, y)) / e ** 2 - (-6 * y + 24 * x * x)) < F(1, 1000)
    # the questions
    assert all((x ** 4 - y ** 4 > 0) == (abs(x) > abs(y)) for x in range(-3, 4) for y in range(-3, 4))
    print('ok')
