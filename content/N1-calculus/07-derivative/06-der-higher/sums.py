"""The numbers of N1 7.6: the slanted tea, the cork, the four starts of the sledge, the derivatives of 1/x."""
from fractions import Fraction as F
from math import cos, factorial, pi, sin


def start(k, t):
    """The way, the speed and the acceleration after t seconds at the letter box k = 1, 2, 3, 4. None where there is no number."""
    if k == 4:
        way, speed, acc = (t * t, 2 * t, 2) if t <= 0 else (t ** 3, 3 * t * t, 6 * t)
        return way, speed, None if t == 0 else acc
    if t < 0:
        return 0, 0, 0
    way, speed, acc = ((2 * t, 2, 0), (t * t, 2 * t, 2), (F(t) ** 3 / 3, t * t, 2 * t))[k - 1]
    if t == 0:
        return way, None if k == 1 else speed, None if k < 3 else acc
    return way, speed, acc


def slope_of_tea(a):
    return F(a) / 10


def quotient(k, order, h):
    """The difference quotient at 0 of the way (order 0) or of the speed (order 1)."""
    return (start(k, h)[order] - start(k, F(0))[order]) / h


if __name__ == '__main__':
    small = F(1, 1000)
    # the first start has a corner, the others have the speed 0 at 0
    assert (quotient(1, 0, -small), quotient(1, 0, small)) == (0, 2)
    for k in (2, 3, 4):
        assert abs(quotient(k, 0, -small)) <= small and abs(quotient(k, 0, small)) <= small
    # the second order at 0
    assert (quotient(2, 1, -small), quotient(2, 1, small)) == (0, 2)
    assert (quotient(3, 1, -small), quotient(3, 1, small)) == (0, small)
    assert (quotient(4, 1, -small), quotient(4, 1, small)) == (2, 3 * small)
    assert start(4, -2)[:2] == (4, -4) and [start(k, 2)[0] for k in (1, 2)] == [4, 4] and start(3, F(2))[0] == F(8, 3)
    # the tea in a cup of 8 centimetres: 0.8 centimetres up at the back, and as much down in front
    assert slope_of_tea(2) == F(1, 5) and slope_of_tea(2) * 4 == F(8, 10) and slope_of_tea(F(1, 5)) == F(1, 50)
    # the cork
    way, speed = (lambda t: F(t) ** 2 / 10), (lambda t: F(t) / 5)
    assert all(way(t + 1) - way(t) == (speed(t) + speed(t + 1)) / 2 and speed(t + 1) - speed(t) == F(1, 5) for t in range(10))
    # 1/x: the sign changes and the number gets one more factor
    c = 1
    for n in range(1, 8):
        c *= -n
        assert c == (-1) ** n * factorial(n)
    # (x^2 * x^3)'' = 20 x^3
    for x in (F(2), F(-1, 3)):
        assert 2 * x ** 3 + 2 * (2 * x) * (3 * x * x) + x * x * 6 * x == 20 * x ** 3
    # x^2 sin(1/x): the slope 2x sin(1/x) - cos(1/x) is near -1 and near 1 as close to 0 as you like
    slope = lambda x: 2 * x * sin(1 / x) - cos(1 / x)
    assert abs(slope(1 / (2000 * pi)) + 1) < .001 and abs(slope(1 / (2001 * pi)) - 1) < .001
    # x|x| has the derivative 2|x|
    f = lambda x: x * abs(x)
    assert all(abs((f(x + F(1, 10 ** 6)) - f(x)) * 10 ** 6 - 2 * abs(x)) < F(1, 10 ** 5) for x in (F(-1), F(0), F(1)))
    print('ok')
