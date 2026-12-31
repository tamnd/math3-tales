"""Every number of the workshop of Chapter 9 is calculated here."""
from fractions import Fraction as F
from math import ceil, cos, exp, factorial, pi, sin, sqrt
from math import floor as down

PLATE = 12  # the radius of the plate in cm
CANDLE = 2  # the radius of the candle in cm


def gap(x, r=PLATE):
    """How far the edge of a round plate is below the ruler at the distance x from the nail."""
    return r - sqrt(r * r - x * x)


def wave(n, x):
    """The copy of degree n of the sine with the nail at 0."""
    return sum((-1) ** (k // 2) * x**k / factorial(k) for k in range(1, n + 1, 2))


def reach(n, line=.025):
    """The first place, in cm on the paper, where the copy of the wave is wrong by the width of a pencil line."""
    x = 0
    while abs(sin(x) - wave(n, x)) < line:
        x += .001
    return CANDLE * x


def bell(x):
    return 1 / (1 + x * x)


def bell_copy(n, x):
    return sum((-1) ** (k // 2) * x**k for k in range(0, n + 1, 2))


def first(x, line=.01, most=400):
    """The first degree whose copy of the bell is wrong by less than line at x, or None."""
    return next((n for n in range(0, most, 2) if abs(bell(x) - bell_copy(n, x)) < line), None)


def horn_copy(n, x):
    return sum(x**k / factorial(k) for k in range(n + 1))


def brook(x):
    """The crooked side of the meadow, counted in the squares of one carriage."""
    return 4.6 + 1.4 * sin(.75 * x + .4)


def squares(width=10, m=1):
    """How many squares lie wholly in the meadow, and how many are needed to cover it. m squares per unit."""
    inside = outside = 0
    for i in range(width * m):
        ys = [m * brook((i + j / 200) / m) for j in range(201)]
        inside += down(min(ys))
        outside += ceil(max(ys))
    return inside, outside


if __name__ == '__main__':
    near = lambda a, b, d: abs(a - b) <= d
    # first experiment
    for x, g, c in ((2, 1.7, 1.7), (4, 6.9, 6.7), (6, 16.1, 15.0), (8, 30.6, 26.7), (12, 120, 60)):
        assert near(10 * gap(x), g, .05) and near(10 * x * x / 24, c, .05), x
        assert near(gap(x), x * x / 24 + gap(x) ** 2 / 24, 1e-9)
    assert near(16 / 1.4, 11.4, .05) and near((16 + .49) / 1.4, 11.8, .03)
    assert near(16 / 1.5, 10.7, .04) and near(16 / 1.3, 12.3, .01)
    # second experiment
    assert near(2 * pi * CANDLE, 12.6, .04)
    for s, true, t3, t5 in ((1, .96, .96, .96), (2, 1.68, 1.67, 1.68), (3, 1.99, 1.88, 2.00), (4, 1.82, 1.33, 1.87), (6, .28, -3, 1.05)):
        x = s / CANDLE
        assert near(2 * sin(x), true, .0051) and near(2 * wave(3, x), t3, .0051) and near(2 * wave(5, x), t5, .0051), s
    assert near(reach(3), 2.5, .06) and near(reach(5), 4.0, .05), (reach(3), reach(5))
    assert reach(1) < 1.2 and near(reach(1), 1.06, .02)
    # third experiment
    assert [first(x) for x in (.5, .8, .9, 1, 1.2)] == [6, 18, 38, None, None]
    assert [bell_copy(n, .5) for n in (0, 2, 4, 6)] == [1, .75, .8125, .796875] and bell(.5) == .8
    assert [bell_copy(n, 1) for n in (0, 2, 4, 6)] == [1, 0, 1, 0] and bell(1) == .5
    for n, v in ((0, 1), (2, -.44), (4, 1.63), (6, -1.35)):
        assert near(bell_copy(n, 1.2), v, .006)
    assert near(bell(1.2), .41, .001) and near(bell(.8), .61, .001) and near(bell(.9), .552, .001)
    for n, v in ((4, .85), (10, .40), (20, .61)):
        assert near(bell_copy(n, .9), v, .005)
    for n, x in ((4, .5), (10, .8), (6, 1.2), (20, 1.2)):
        assert near(abs(bell(x) - bell_copy(n, x)), x ** (n + 2) / (1 + x * x), 1e-9)
    assert near(bell_copy(20, 1.2), 23.04, .01) and near(bell_copy(20, .8), .614, .001) and bell_copy(20, 1) == 1
    assert near(bell_copy(4, .8), .77, .001) and near(bell_copy(10, .8), .568, .001) and near(bell_copy(10, 1.2), -3.24, .01)
    assert near(bell_copy(4, 1.2), 1.63, .005) and near(bell_copy(10, .5), .7998, .0001) and near(bell_copy(20, .5), .8, 1e-6)
    assert next(n for n in range(30) if abs(exp(1.2) - horn_copy(n, 1.2)) < .01) == 5
    assert next(n for n in range(30) if abs(exp(2) - horn_copy(n, 2)) < .01) == 7
    # the copies of the bell from the second nail at 1: 1/(1+x²) is the imaginary part of 1/(x-i)
    second = lambda n, x: sum(((-1) ** k * (x - 1) ** k / (1 - 1j) ** (k + 1)).imag for k in range(n + 1))
    assert near(second(60, 2), bell(2), 1e-6) and near(second(200, 2.3), bell(2.3), 1e-3) and abs(second(200, 2.6) - bell(2.6)) > 100
    assert abs(wave(3, 6) - sin(6)) > abs(wave(1, 6) - sin(6)) and near(wave(25, 6), sin(6), 1e-6)
    # puzzles
    p = lambda x: 1 - 3 * (x - 2) ** 2 + 2 * (x - 2) ** 3
    assert p(2) == 1 and p(4) == 5 and p(1.9) < 1 > p(2.1)
    assert near(1 - .01 / 2, .995, 1e-12) and 0 < cos(.1) - .995 < .0000042 and near(.1**4 / 24, .0000042, 1e-7)
    third = 10 * (1 + F(1, 300) - F(1, 90000))
    assert third == F(301, 30) - F(1, 9000) and near(float(third), 10.0332222, 3e-8)
    cap = 10 * F(10, 27) / 6 / 10**6
    assert 0 < 1010 ** (1 / 3) - float(third) < float(cap) < 7e-7
    small = .01
    assert near((cos(small) - 1 + small**2 / 2) / small**4, 1 / 24, 1e-3)
    assert near(1.1 / .9, 1.2222, 3e-5) and near(exp(.2), 1.2214, 3e-5)
    assert near((1.0005 / .9995 - exp(.001)) / .001**3, 1 / 12, 1e-3)
    # the door
    assert squares() == (40, 54), squares()
    assert squares(m=2)[0] / 4 > 40 and squares(m=2)[1] / 4 < 54
    print('ok', squares(m=2))
