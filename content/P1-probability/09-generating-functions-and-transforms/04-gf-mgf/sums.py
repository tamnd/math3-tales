"""The numbers of P1 9.4: a clock that is wrong, the bell of the archive, the hill, and a law with a thick tail."""
from fractions import Fraction as F
from math import exp, factorial, pi, sqrt

CLOCK = {F(-1): F(3, 10), F(1, 2): F(5, 10), F(2): F(2, 10)}


def area(f, a, b, n=20000):
    """Simpson's rule with n thin strips."""
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n)))


def moment(law, j):
    return sum(c * x ** j for x, c in law.items())


def bell(x):
    """The thickness of the waiting time at x hours; the mean is 3 hours."""
    return exp(-x / 3) / 3


def curve(t):
    """The moment generating function of the waiting time, for t below one third."""
    return 1 / (1 - 3 * t)


def hill(x):
    return exp(-x * x / 2) / sqrt(2 * pi)


if __name__ == '__main__':
    assert sum(CLOCK.values()) == 1 and moment(CLOCK, 1) == F(35, 100) and moment(CLOCK, 2) == F(1225, 1000)
    assert moment(CLOCK, 2) - moment(CLOCK, 1) ** 2 == F(11025, 10000) == F(105, 100) ** 2
    m = {t: sum(float(c) * exp(t * float(x)) for x, c in CLOCK.items()) for t in (-1e-3, 0, 1e-3)}
    assert abs((m[1e-3] - m[-1e-3]) / 2e-3 - .35) < 1e-5 and abs((m[1e-3] - 2 * m[0] + m[-1e-3]) / 1e-6 - 1.225) < 1e-4
    # the bell: the area by thin strips and the short form
    for t in (-1, 0, .1, 1 / 6):
        assert abs(area(lambda x, t=t: exp(t * x) * bell(x), 0, 200) - curve(t)) < 1e-6
    assert abs(curve(1 / 6) - 2) < 1e-12
    for j, want in ((1, 3), (2, 18), (3, 162), (4, 1944)):
        assert factorial(j) * 3 ** j == want and abs(area(lambda x, j=j: x ** j * bell(x), 0, 200) - want) < 1e-4
    assert 18 - 3 ** 2 == 9
    assert abs(sum((3 * .1) ** i for i in range(200)) - curve(.1)) < 1e-12
    # the hill
    for t in (.5, 1, 1.5):
        assert abs(area(lambda x, t=t: exp(t * x) * hill(x), -12, 14) - exp(t * t / 2)) < 1e-9
    assert abs(area(lambda x: x ** 4 * hill(x), -12, 12) - 3) < 1e-9 and F(24, 8) == 3 and round(exp(.5), 2) == 1.65
    # two waits: the thickness x e^(-x/3) / 9 from chapter 6
    for t in (0, .1):
        assert abs(area(lambda x, t=t: exp(t * x) * x * exp(-x / 3) / 9, 0, 250) - curve(t) ** 2) < 1e-6
    # the thick tail
    assert round(exp(.1) / 100, 3) == .011 and round(exp(1) / 1e4, 4) == .0003
    assert round(exp(10) / 1e6, 3) == .022 and round(exp(20) / 4e6) == 121 and round(exp(30) / 9e6, -5) == 1.2e6
    # the questions
    assert F(1, 2) * 1 + F(1, 2) * 1 == 1 and 3 * 2 == 6
