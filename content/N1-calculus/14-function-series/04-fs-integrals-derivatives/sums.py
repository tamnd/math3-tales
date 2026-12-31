"""Every number of N1 14.4 that a reader can check: the tower of one kilogram, the blanket, the rolled pastry and the file marks.

Places are in metres, heights in centimetres. The wall is 5 cm thick, so one metre times one centimetre of it weighs one kilogram.
"""
from fractions import Fraction as F
from math import cos, exp, pi, sin, sqrt


def tower(n, x):
    """The height in centimetres on day n: a tent with the base from 0 to 1/n metres and its top at 1/(2n)."""
    x = F(x)
    if x * n >= 1:
        return F(0)
    return 4 * n * n * x if 2 * n * x <= 1 else 4 * n - 4 * n * n * x


def area(f, a, b, steps=2000):
    """The rule of the middle points."""
    h = (b - a) / steps
    return h * sum(f(a + (k + .5) * h) for k in range(steps))


if __name__ == '__main__':
    # the tower: 100 square centimetres, 5 cm thick, 2 grams for each cubic centimetre
    assert 100 * 5 * 2 == 1000
    for n in (1, 2, 5, 10, 50):
        assert F(1, 2) * F(1, n) * tower(n, F(1, 2 * n)) == 1 and tower(n, F(1, 2 * n)) == 2 * n
    assert [float(tower(n, F(3, 10))) for n in (1, 2, 3, 4, 10, 50)] == [1.2, 3.2, 1.2, 0, 0, 0]
    # the gorge: plan 1, the models at most 2/n more
    for n in (1, 10, 100):
        w = area(lambda x, n=n: sqrt(x * x + 1 / n**2), -1, 1)
        assert 0 < w - 1 < 2 / n
    assert round(area(lambda x: sqrt(x * x + .01), -1, 1), 3) == 1.035
    # the scraped board: heights x**n in metres, so 100 x**n centimetres, and 100/(n+1) kilograms
    assert abs(area(lambda x: 100 * x, 0, 1) - 50) < 1e-9
    assert all(abs(area(lambda x, n=n: x**n, 0, 1) - 1 / (n + 1)) < 1e-4 for n in (1, 5, 20, 100))
    # the bell from 0 to 1/2
    copy = F(1, 2) - F(1, 24) + F(1, 320)
    assert round(float(copy), 4) == .4615 and round(area(lambda x: exp(-x * x), 0, .5), 4) == .4613
    assert round(.5**6 / 6, 4) == .0026 and round(.5**7 / 6, 4) == .0013
    assert all(0 <= 1 - (k / 100)**2 + (k / 100)**4 / 2 - exp(-(k / 100)**2) <= .5**6 / 6 for k in range(51))
    # the pastry
    assert all(n * F(1, n) == 1 for n in (1, 10, 100))
    # the file marks: slope cos(n x) of sin(n x)/n
    for n in (1, 5, 20):
        assert abs((sin(n * 1e-7) / n) / 1e-7 - 1) < 1e-6
    assert [round(cos(n * pi / 2)) for n in (1, 2, 3, 4)] == [0, -1, 0, 1]
    # the questions
    assert area(lambda x: 5 * x**4, 0, 1) - 1 < 1e-5
    print('ok')
