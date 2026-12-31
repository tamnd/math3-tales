"""The numbers of N1 7.1: the cork on the channel, its averages near ten seconds, and the quotients of six functions."""
from fractions import Fraction as F
from math import sqrt


def way(t):
    """Metres from the gate after t seconds."""
    return F(t) ** 2 / 10 if not isinstance(t, float) else t * t / 10


def average(f, a, h):
    return (f(a + h) - f(a)) / h


STEPS = [F(1), F(1, 10), F(1, 100)]


def cube(x):
    return x ** 3


if __name__ == '__main__':
    assert [way(t) for t in (1, 2, 3, 5, 9, 10, 11, 12)] == [F(1, 10), F(4, 10), F(9, 10), F(25, 10), F(81, 10), 10, F(121, 10), F(144, 10)]
    assert average(way, F(10), F(-10)) == 1
    assert [average(way, F(10), -h) for h in STEPS] == [F(19, 10), F(199, 100), F(1999, 1000)]
    assert [average(way, F(10), h) for h in STEPS] == [F(21, 10), F(201, 100), F(2001, 1000)]
    assert [10 - way(10 - h) for h in STEPS] == [F(19, 10), F(199, 1000), F(1999, 100000)]
    # the quotients, exact, at many places
    for a in (F(1), F(3, 2), F(-2), F(7)):
        for h in (F(1, 3), F(-1, 7), F(1, 1000)):
            assert average(way, a, h) == a / 5 + h / 10
            assert average(lambda x: 3 * x, a, h) == 3
            assert average(lambda x: x * x, a, h) == 2 * a + h
            assert average(cube, a, h) == 3 * a * a + 3 * a * h + h * h
            assert average(lambda x: 1 / x, a, h) == -1 / (a * (a + h))
            if a > 0:
                assert abs(average(sqrt, float(a), float(h)) - 1 / (sqrt(a + h) + sqrt(a))) < 1e-9
    assert [average(cube, F(1), h) for h in STEPS[1:]] == [F(331, 100), F(30301, 10000)]
    assert [average(cube, F(1), -h) for h in STEPS[1:]] == [F(271, 100), F(29701, 10000)]
    # the tangent of the cube at 1 is 3x - 2, and it meets the curve again at -2
    assert 3 * -2 - 2 == cube(-2) == -8 and all(cube(x) - 3 * x + 2 == (x - 1) ** 2 * (x + 2) for x in (F(1, 3), -5, 4))
    # the tangent of the cork at 10
    assert 10 + 2 * (12 - 10) == 14 and way(12) - 14 == F(4, 10)
    # question 1: 5 t^2 at t = 2, question 3: slope 3 at both 1 and -1
    assert average(lambda t: 5 * t * t, F(2), F(1, 10)) == F(205, 10) and 3 * 1 == 3 * (-1) ** 2
    print('ok')
