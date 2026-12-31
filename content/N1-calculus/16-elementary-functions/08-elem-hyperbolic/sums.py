"""The numbers of N1 16.8: the chain between two hooks, the painted parabola and the place for the lamp."""
from math import acosh, asinh, cosh, e, exp, log, sinh, sqrt

HOOK = cosh(2)
SPREAD = (HOOK - 1) / 4
LAMP = log(2 + sqrt(3))


def painted(x):
    """The parabola with its lowest point at 1 metre and through the two hooks."""
    return 1 + SPREAD * x * x


def even(x):
    """Tap 1 forward and backward, the mean."""
    return (exp(x) + exp(-x)) / 2


def odd(x):
    return (exp(x) - exp(-x)) / 2


if __name__ == '__main__':
    assert [round(cosh(x / 2), 2) for x in range(5)] == [1, 1.13, 1.54, 2.35, 3.76]
    assert [round(painted(x / 2), 2) for x in range(5)] == [1, 1.17, 1.69, 2.55, 3.76]
    assert round(SPREAD, 4) == .6905 and round(painted(1) - cosh(1), 2) == .15 and round(painted(1.5) - cosh(1.5), 2) == .20
    assert [round(exp(x / 2), 4) for x in range(5)] == [1, 1.6487, 2.7183, 4.4817, 7.3891]
    assert [round(exp(-x / 2), 4) for x in range(5)] == [1, .6065, .3679, .2231, .1353]
    assert [round(even(x / 2), 4) for x in range(5)] == [1, 1.1276, 1.5431, 2.3524, 3.7622]
    assert [round(odd(x / 2), 4) for x in range(5)] == [0, .5211, 1.1752, 2.1293, 3.6269]
    assert round(1 + 1 / 2 + 1 / 24 + 1 / 720, 4) == 1.5431
    assert round(1.5431**2 - 1.1752**2, 3) == 1 and round(1.5431**2, 3) == 2.381 and round(1.1752**2, 3) == 1.381
    assert round(cosh(10)) == 11013 and round(e**10 / 2) == 11013
    assert round(2 + sqrt(3), 3) == 3.732 and round(2 - sqrt(3), 3) == .268 and round(LAMP, 3) == 1.317 and abs(LAMP - acosh(2)) < 1e-12
    assert abs((2 + sqrt(3)) * (2 - sqrt(3)) - 1) < 1e-12
    assert round(asinh(1), 4) == round(log(1 + sqrt(2)), 4) == .8814
    assert abs(cosh(log(2)) - 5 / 4) < 1e-12 and abs(sinh(log(2)) - 3 / 4) < 1e-12 and round(log(2), 3) == .693
    assert all(cosh(k / 100) < painted(k / 100) for k in range(1, 200)) and cosh(3) > painted(3)
    assert abs(cosh(3) - (4 * cosh(1)**3 - 3 * cosh(1))) < 1e-9
