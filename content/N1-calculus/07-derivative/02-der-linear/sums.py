"""The numbers of N1 7.2: the tangent and its rival near ten seconds, the sieve, the corner, the slope from a pin."""
from fractions import Fraction as F
from math import sqrt


def way(t):
    return t * t / 10


def tangent(h):
    return 10 + 2 * h


def rival(h):
    """The line through the marks of 10 and 11 seconds."""
    return 10 + F(21, 10) * h


def sieve(area):
    """The estimate of the root by the tangent at 4."""
    return 2 + (area - 4) / 4


def pin(t):
    """The slope from the point of 10 seconds to the point of t seconds."""
    return 1 + t / 10


STEPS = [F(1), F(1, 2), F(1, 10), F(1, 100)]

if __name__ == '__main__':
    assert [way(10 + h) for h in STEPS] == [F(121, 10), F(11025, 1000), F(10201, 1000), F(1002001, 100000)]
    assert [tangent(h) for h in STEPS] == [12, 11, F(102, 10), F(1002, 100)]
    assert [way(10 + h) - tangent(h) for h in STEPS] == [F(1, 10), F(25, 1000), F(1, 1000), F(1, 100000)]
    assert [(way(10 + h) - tangent(h)) / h for h in STEPS] == [F(1, 10), F(1, 20), F(1, 100), F(1, 1000)]
    assert rival(1) == way(F(11)) and [rival(h) - way(10 + h) for h in STEPS] == [0, F(25, 1000), F(9, 1000), F(99, 100000)]
    assert [(rival(h) - way(10 + h)) / h for h in STEPS] == [0, F(1, 20), F(9, 100), F(99, 1000)]
    # a paddle is a third of a second in the water: an error of 1.1 cm at two thirds of a metre
    assert way(10 + F(1, 3)) - tangent(F(1, 3)) == F(1, 90) and round(100 / 90, 1) == 1.1
    assert [sieve(a) for a in (4.1, 4.4, 5, 9)] == [2.025, 2.1, 2.25, 3.25]
    assert [round(sqrt(a), 4) for a in (4.1, 4.4, 5, 9)] == [2.0248, 2.0976, 2.2361, 3.0]
    assert [round(sieve(a) - sqrt(a), 4) for a in (4.1, 4.4, 5, 9)] == [.0002, .0024, .0139, .25]
    assert .00015 < sieve(4.1) - sqrt(4.1) < .00016  # decimetres, so about 0.015 millimetres
    # the exact error of the root: h^2 / (4 (2 + root)^2)
    for h in (.1, .4, 1, 5, -.5):
        assert abs(sieve(4 + h) - sqrt(4 + h) - h * h / (4 * (2 + sqrt(4 + h)) ** 2)) < 1e-12
    for t in (F(0), F(4), F(7), F(13), F(21, 2)):
        assert way(t) - 10 == pin(t) * (t - 10)
    assert pin(10) == 2 and pin(F(4)) == F(14, 10) and pin(F(13)) == F(23, 10)
    # questions: 1.001^10, 1/1.02, the cube at 2
    assert round(1.001 ** 10, 7) == 1.0100451 and round(1 / 1.02, 5) == .98039
    assert abs(1 / 1.02 - .98 - .0004 / 1.02) < 1e-12
    for h in (F(1, 10), F(-1, 3)):
        assert (2 + h) ** 3 == 8 + 12 * h + 6 * h * h + h ** 3
    print('ok')
