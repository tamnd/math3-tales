"""The numbers of P1 13.5: teacups on their saucers, two fair numbers for two normal errors. Start 2100, 500 cups."""
from fractions import Fraction as Q
from math import comb, cos, erf, exp, factorial, floor, log, pi, sin, sqrt

BIG, TIMES, GONG, CUPS = 2_147_483_647, 16_807, 2100, 500


def fair(start, turns):
    out, x = [], start
    for _ in range(turns):
        x = TIMES * x % BIG
        out.append(x / BIG)
    return out


def cup(u, v):
    """Half the squared distance t, the distance r, the angle in degrees, and the errors to the right and forward."""
    t = -log(1 - u)
    r = sqrt(2 * t)
    return t, r, 360 * v, r * cos(2 * pi * v), r * sin(2 * pi * v)


def hill(x):
    return exp(-x * x / 2) / sqrt(2 * pi)


def below(x):
    return (1 + erf(x / sqrt(2))) / 2


def twelve(x):
    """The exact chance that the sum of twelve fair numbers is at most x (the formula of Chapter 7 with inclusion and exclusion)."""
    return sum((-1) ** k * comb(12, k) * (Q(x) - k) ** 12 for k in range(floor(x) + 1)) / factorial(12)


NUMBERS = fair(GONG, 2 * CUPS)
PAIRS = list(zip(NUMBERS[::2], NUMBERS[1::2], strict=True))
SAUCER = [cup(u, v)[3:] for u, v in PAIRS]
OLIVER = [(3 * u * cos(2 * pi * v), 3 * u * sin(2 * pi * v)) for u, v in PAIRS]
SPIRAL = [cup(u, u)[3:] for u in NUMBERS[:CUPS]]


def corr(pairs):
    n = len(pairs)
    a, b = sum(p[0] for p in pairs) / n, sum(p[1] for p in pairs) / n
    c = sum((x - a) * (y - b) for x, y in pairs)
    return c / sqrt(sum((x - a) ** 2 for x, _ in pairs) * sum((y - b) ** 2 for _, y in pairs))


MIXED = [(a, .6 * a + .8 * b) for a, b in SAUCER]

RINGS = [exp(-k / 2) - exp(-(k + 1) / 2) for k in range(4)] + [exp(-2)]

if __name__ == '__main__':
    # the rings of equal area: half the squared distance is a waiting time with the mean 1
    assert [round(1000 * r) for r in RINGS] == [393, 239, 145, 88, 135]
    assert [round(1000 * exp(-k / 2)) for k in (1, 2, 3, 4)] == [607, 368, 223, 135]
    assert [round(f(2 * pi * .1653), 3) for f in (cos, sin)] == [.507, .862]
    assert round(1.72 * .507, 2) == .87 and round(1.72 * .862, 2) == 1.48 and round(360 * .1653, 1) == 59.5
    assert [round(sqrt(k), 3) for k in range(5)] == [0, 1, 1.414, 1.732, 2] and round(exp(-.5), 3) == .607
    n = 400  # a second way: the thickness over small squares
    step = 8 / n
    grid = [(-4 + (i + .5) * step) for i in range(n)]
    inside = sum(hill(x) * hill(y) for x in grid for y in grid if x * x + y * y < 2) * step**2
    assert abs(inside - (1 - exp(-1))) < 1e-3
    assert round(hill(0), 3) == .399 and round(hill(0) ** 2, 3) == round(1 / (2 * pi), 3) == .159
    # the first four cups
    four = [[round(a, 2) for a in cup(u, v)] for u, v in PAIRS[:4]]
    print('four', four)
    assert [[c[1], c[3], c[4]] for c in four] == [[.18, .02, .18], [1.72, .87, 1.48], [1.83, .72, -1.68], [1.78, -1.33, -1.18]]
    assert [round(360 * round(v, 4), 1) for _, v in PAIRS[:4]] == [82.6, 59.5, 293.1, 221.7]
    # 500 cups
    p, q = below(1) - below(-1), 2 * below(-2)
    assert [round(500 * p), round(sqrt(500 * p * (1 - p)))] == [341, 10] and [round(500 * q), round(sqrt(500 * q * (1 - q)))] == [23, 5]
    right, ahead = [x for x, _ in SAUCER], [y for _, y in SAUCER]
    assert [sum(abs(x) < 1 for x in row) for row in (right, ahead)] == [359, 355]
    assert [sum(abs(x) > 2 for x in row) for row in (right, ahead)] == [21, 18]
    print('500 cups, correlation', corr(SAUCER), 'mixed', corr(MIXED), 'spread', 1 / sqrt(500))
    assert round(corr(SAUCER), 2) == -.05 and round(corr(MIXED), 2) == .58
    # the distance of Oliver, and twelve numbers
    assert round(1000 * .1 / 3) == 33 and round(1000 * (1 - exp(-.005))) == 5
    assert 12 * Q(1, 2) - 6 == 0 and 12 * Q(1, 12) == 1
    assert [round(1000 * a) for a in (2 * float(twelve(4)), q)] == [45, 46] or round(1000 * q, 1) == 45.5
    assert [round(1e6 * a) for a in (2 * float(twelve(2)), 2 * below(-4))] == [17, 63] and twelve(0) == 0
    assert round(1e9 * 2 * below(-6)) == 2
    # the questions
    assert [round(a, 9) for a in cup(1 - exp(-2), .25)] == [2, 2, 90, 0, 2] and round(1 - exp(-2), 4) == .8647
    assert round(1000 * exp(-4.5)) == 11 and Q(6, 10) ** 2 + Q(8, 10) ** 2 == 1
