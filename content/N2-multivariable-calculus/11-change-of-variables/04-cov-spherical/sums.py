"""The numbers of N2 11.4: volumes in pipe and globe coordinates, mean squared distances from the axis, and the race."""
from fractions import Fraction as F
from math import cos, pi, radians, sin, sqrt

RAMP = 3                                                     # metres from the start to the finish
SHARE = {'globe': F(2, 5), 'roller': F(1, 2), 'hoop': F(1)}  # the mean squared distance from the axis, divided by R^2
TILTS = (5, 30, 90)                                          # degrees down from the top, for the three blocks


def block(s, tilt, ds=1, dw=.1, dt=.1):
    """The three sides of a small block of the globe, in centimetres."""
    return ds, s * dw, s * sin(radians(tilt)) * dt


def when_globe_arrives(name):
    """How far a body has come when the globe has run the whole ramp. In the same time the ways are as 1/(1 + share)."""
    return RAMP * (1 + SHARE['globe']) / (1 + SHARE[name])


def mean(weight, value, ends, n=400):
    """The mean of value(...) for the factor weight(...) over a box of two letters, with the middles of n by n boxes."""
    (a, b), (c, d) = ends
    top = low = 0
    for i in range(n):
        p = a + (i + .5) * (b - a) / n
        for j in range(n):
            q = c + (j + .5) * (d - c) / n
            w = weight(p, q)
            low += w
            top += w * value(p, q)
    return top / low


if __name__ == '__main__':
    # a block at the distance 10 cm with the turns 1/10: its sides, and three volumes
    assert [round(block(10, w)[2], 2) for w in TILTS] == [.09, .5, 1.0] and block(10, 90)[:2] == (1, 1)
    # exact volume of the block at the belly, between 9.5 and 10.5 cm: close to 1 * 1 * 1
    exact = (10.5 ** 3 - 9.5 ** 3) / 3 * (cos(pi / 2 - .05) - cos(pi / 2 + .05)) * .1
    assert abs(exact - 1) < .002
    # the wrong globe without the sine is larger than the barrel round it, and the barrel is 3/2 of the globe
    assert round(2 * pi ** 2 / 3, 2) == 6.58 and round(2 * pi, 2) == 6.28 and round(4 * pi / 3, 2) == 4.19
    assert F(2) / F(4, 3) == F(3, 2)
    # the sum of the sine from 0 to pi is 2
    n = 1000
    assert abs(sum(sin((i + .5) * pi / n) for i in range(n)) * pi / n - 2) < 1e-5
    # the mean squared distance: roller by the integral 2 int r^3 = 1/2, and by counting
    assert 2 * F(1, 4) == SHARE['roller'] and abs(mean(lambda r, _: r, lambda r, _: r * r, ((0, 1), (0, 1))) - .5) < 1e-4
    # globe: 3/5 from the middle, two thirds of it from the axis, and directly with the cube of the sine
    assert F(1, 5) / F(1, 3) == F(3, 5) and F(3, 5) * F(2, 3) == SHARE['globe']
    assert abs(mean(lambda s, w: s * s * sin(w), lambda s, w: (s * sin(w)) ** 2, ((0, 1), (0, pi))) - .4) < 1e-4
    # the hollow globe: all wood at the distance 1 from the middle, so 2/3
    assert abs(mean(lambda s, w: sin(w), lambda s, w: sin(w) ** 2, ((0, 1), (0, pi))) - 2 / 3) < 1e-4
    # the blocks at the middle: the middle distance gives a quarter too little, for each size
    assert (F(1, 3) - F(1, 2) ** 2) / F(1, 3) == F(1, 4)
    # a roller of wood (0.7) with a core of lead (11.3) up to 3/10 of the radius is faster than the globe, one of lead alone is not
    core = lambda a: F(1, 2) * (F(7, 10) + F(106, 10) * a ** 4) / (F(7, 10) + F(106, 10) * a ** 2)
    assert core(F(3, 10)) < SHARE['globe'] and core(1) == SHARE['roller']
    # the race
    assert [when_globe_arrives(k) for k in SHARE] == [3, F(14, 5), F(21, 10)]
    assert [round(sqrt(1 + c), 2) for c in SHARE.values()] == [1.18, 1.22, 1.41]
    start = sqrt(2 * RAMP / (9.81 / 10))                     # a sledge without friction on a ramp of 1 in 10
    assert [round(start * sqrt(1 + c), 1) for c in SHARE.values()] == [2.9, 3.0, 3.5]
    # think about it: the cone of 30 degrees, and x^2 + y^2 <= z <= 1
    assert round(2 * pi / 3 * (1 - cos(pi / 6)), 3) == .281 and round((1 - cos(pi / 6)) / 2, 3) == .067
    assert 2 * (F(1, 2) - F(1, 4)) == F(1, 2)
    print('ok')
