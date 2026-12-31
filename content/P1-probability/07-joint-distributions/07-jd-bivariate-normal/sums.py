"""The numbers of P1 7.7: a thousand pairs of father and son, the best line, the recipe with two independent numbers, and a coin that turns a sign."""
import random
from fractions import Fraction as Q
from math import erf, exp, pi, sqrt

MEAN, SD, RHO = 175, 7, .5
ROWS = (161, 168, 175, 182, 189)        # the middles of the groups, two centimetres on each side


def pairs(n=1000, seed=934, r=RHO):
    """The list in the drawer: means 175, standard deviations 7 and correlation r exactly, made from two independent normal numbers."""
    g = random.Random(seed)
    x, z = [g.gauss(0, 1) for _ in range(n)], [g.gauss(0, 1) for _ in range(n)]

    def tidy(v):
        m = sum(v) / n
        s = sqrt(sum((a - m) ** 2 for a in v) / n)
        return [(a - m) / s for a in v]
    x = tidy(x)
    k = sum(a * b for a, b in zip(x, z, strict=True)) / n
    z = tidy([b - k * a for a, b in zip(x, z, strict=True)])
    return [(MEAN + SD * a, MEAN + SD * (r * a + sqrt(1 - r * r) * b)) for a, b in zip(x, z, strict=True)]


def group(points, middle):
    """How many first numbers lie within 2 of the middle, and the mean of the second numbers that belong to them."""
    v = [y for x, y in points if abs(x - middle) <= 2]
    return len(v), round(sum(v) / len(v), 1)


def square(t, r=RHO):
    """The mean square error of the rule 'guess t times the deviation', in units of the variance."""
    return t * t - 2 * r * t + 1


def phi(t):
    return exp(-t * t / 2) / sqrt(2 * pi)


def below(t):
    return (1 + erf(t / sqrt(2))) / 2


def density(x, y, r):
    s = 1 - r * r
    return exp(-(x * x - 2 * r * x * y + y * y) / (2 * s)) / (2 * pi * sqrt(s))


def coin(n=300, seed=5):
    """A normal number, and the same number with the sign of a coin."""
    g = random.Random(seed)
    v = [(g.gauss(0, 1), g.choice((1, -1))) for _ in range(n)]
    return [(x, s * x) for x, s in v]


if __name__ == '__main__':
    p = pairs()
    back = [(y, x) for x, y in p]
    assert [group(p, m) for m in ROWS] == [(33, 168.0), (138, 171.8), (243, 174.7), (142, 178.2), (34, 182.1)]
    assert group(back, 189) == (35, 182.4)
    assert (sum(x > 189 for x, _ in p), sum(y > 189 for _, y in p)) == (22, 21)
    assert (sum(y > x for x, y in p), sum(y > x + 7 for x, y in p)) == (494, 161)
    strip = [(x, y) for x, y in p if 187 <= x <= 191]
    assert sum(y < x for x, y in strip) == 31 and sum(x < 189 for x, y in p if y > 189) == 16
    # the three rules, on the list itself and by the formula
    for t, value in ((1, 49), (.5, 36.75), (0, 49)):
        assert abs(sum((MEAN + t * (x - MEAN) - y) ** 2 for x, y in p) / 1000 - value) < 1e-9 and 49 * square(t) == value
    assert round(sqrt(36.75), 1) == 6.1 and round(sqrt(36.75), 2) == round(7 * sqrt(.75), 2) == 6.06
    assert all(abs(square(t / 10, r) - ((t / 10 - r) ** 2 + 1 - r * r)) < 1e-12 for t in range(-20, 21) for r in (-.6, 0, .5))
    # the density is the product of the hill of x and the narrower hill round r x
    for r in (-.6, 0, .5, .8):
        s = sqrt(1 - r * r)
        for x, y in ((0, 0), (1, 2), (-1.5, .3)):
            assert abs(density(x, y, r) - phi(x) * phi((y - r * x) / s) / s) < 1e-12 and abs(density(x, y, r) - density(y, x, r)) < 1e-12
        assert abs(sum(density(k / 50, .7, r) for k in range(-500, 501)) / 50 - phi(.7)) < 1e-9     # the edge is normal
    # the difference of son and father
    assert 49 + 49 - 2 * Q(1, 2) * 49 == 49 and round(1 - below(1), 2) == .16
    assert round(1 - below(7 / sqrt(36.75)), 2) == .12 and round(7 / sqrt(36.75), 2) == 1.15
    # two winds with the standard deviations 3 and 4
    assert 3 ** 2 + 4 ** 2 == 5 ** 2 and Q(3, 5) ** 2 + Q(4, 5) ** 2 == 1
    # the first question
    assert abs(1 + 2 * .6 + 1 - 3.2) < 1e-12 and round(2 / sqrt(3.2), 2) == 1.12 and round(1 - below(2 / sqrt(3.2)), 2) == .13
    # the coin
    c = coin(100_000, 7)
    assert abs(sum(x * y for x, y in c) / 1e5) < .02 and abs(sum(x + y == 0 for x, y in c) / 1e5 - .5) < .005
    print('ok')
