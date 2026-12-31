"""The numbers of N1 12.3. The figures use the same functions."""
from math import cos, cosh, exp, isclose, pi, sin, sinh, sqrt, tan

STEPS = (0, .4, .8, 1.2, pi / 2)


def lid(x):
    return sqrt(max(0, 1 - x * x))


def handle(t):
    return sin(t) ** 2 * cos(t) ** 3


def pump(x):
    return exp(x) * sin(x)


def area(f, a, b, n=20000):
    h = (b - a) / n
    return h * sum(f(a + (k + .5) * h) for k in range(n))


if __name__ == '__main__':
    assert [(round(sin(t), 2), round(cos(t), 2)) for t in STEPS] == [(0, 1), (.39, .92), (.72, .70), (.93, .36), (1, 0)]
    for t in STEPS:
        assert isclose(lid(sin(t)), cos(t), abs_tol=1e-9)
    # a short step on the rim: from 0.7 to 0.71
    assert round(cos(.7), 3) == .765 and round(sin(.71) - sin(.7), 4) == .0076 and round(.01 * cos(.7), 4) == .0076
    assert isclose(area(lid, 0, 1), pi / 4, abs_tol=1e-5) and round(pi / 4, 3) == .785
    assert isclose(area(lambda t: cos(t) ** 2, 0, pi / 2), pi / 4) and isclose(area(lambda t: sin(t) ** 2, 0, pi / 2), pi / 4)
    half = pi / 12 + sqrt(3) / 8
    assert round(half, 3) == .478 and isclose(area(lid, 0, .5), half, rel_tol=1e-6)
    for t in (.3, 1.1, 2.5):
        assert isclose(cos(t) ** 2, (1 + cos(2 * t)) / 2) and isclose(sin(t) ** 2, (1 - cos(2 * t)) / 2)
        assert isclose(1 + tan(t) ** 2, 1 / cos(t) ** 2) and isclose(cosh(t) ** 2 - 1, sinh(t) ** 2)
    # past the end
    assert isclose(area(lambda t: cos(t) ** 2, 0, pi), pi / 2) and round(pi / 2, 2) == 1.57
    assert abs(area(lambda t: abs(cos(t)) * cos(t), 0, pi)) < 1e-9
    # the handle
    assert isclose(area(handle, 0, pi / 2), 2 / 15, rel_tol=1e-6) and round(2 / 15, 3) == .133 and isclose(1 / 3 - 1 / 5, 2 / 15)
    # the ladder
    assert isclose(area(lambda x: 1 / (1 + x * x) ** 2, 0, 1), pi / 8 + 1 / 4, rel_tol=1e-6) and round(pi / 8 + .25, 3) == .643
    # the pump
    assert round(cosh(1), 3) == 1.543 and round(sinh(1), 3) == 1.175 and round(1.543 ** 2, 3) == 2.381 and round(1.175 ** 2, 3) == 1.381
    assert isclose(area(lambda x: exp(x) * cos(x), 0, pi), -exp(pi) - 1 + area(pump, 0, pi), rel_tol=1e-6)
    assert isclose(area(pump, 0, pi), (exp(pi) + 1) / 2, rel_tol=1e-6) and round((exp(pi) + 1) / 2, 2) == 12.07 and round(exp(pi) + 1, 2) == 24.14
    # Think about it
    assert isclose(area(lambda t: sin(t) ** 3, 0, pi), 4 / 3, rel_tol=1e-6)
    assert abs(area(lambda t: sin(2 * t) * sin(3 * t), 0, pi)) < 1e-9
    assert isclose(area(lambda x: 3 * lid(x / 2), 0, 2), 6 * pi / 4, abs_tol=1e-4)
    print('ok')
