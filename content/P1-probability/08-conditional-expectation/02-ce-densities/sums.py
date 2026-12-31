"""The numbers of P1 8.2: a cluster of blossom that weighs 3.2 grams wet. The roof over the pairs (wet, dry) is f = 3y/32 for 0 < y < x < 4."""
from fractions import Fraction as F
from random import Random

X = F(16, 5)
START, MANY = 8, 400


def book(start=START, many=MANY):
    """Clusters of the model, wet and dry, to a thousandth of a gram. The start fixes the chances of the machine."""
    r = Random(start)
    pairs = []
    for _ in range(many):
        x = 4 * r.random() ** (1 / 3)
        pairs.append((round(x, 3), round(x * r.random() ** .5, 3)))
    return pairs


def f(x, y):
    return F(3, 32) * y if 0 < y < x < 4 else F(0)


def wet(x):
    """The area of the slice at x: the density of the wet weight."""
    return F(3, 64) * x * x


def strip_mean(a, b):
    """The mean dry weight of all clusters between a and b grams, from the model."""
    return (b ** 4 - a ** 4) / (2 * (b ** 3 - a ** 3))


def g(x):
    return F(2, 3) * x


def inside(a, b):
    return [y for x, y in book() if a <= x < b]


STRIPS = [(F(27, 10), F(37, 10)), (F(3), F(34, 10)), (F(31, 10), F(33, 10)), (F(319, 100), F(321, 100))]

if __name__ == '__main__':
    pairs = book()
    near = sorted(pairs, key=lambda p: abs(p[0] - 3.2))
    assert all(x != 3.2 for x, _ in pairs)
    assert near[:3] == [(3.196, 2.668), (3.192, 2.021), (3.209, 2.428)]
    rows = [(len(inside(a, b)), round(sum(inside(a, b)) / len(inside(a, b)), 2), round(float(strip_mean(a, b)), 3)) for a, b in STRIPS]
    assert rows == [(207, 2.22, 2.168), (77, 2.19, 2.139), (40, 2.27, 2.135), (3, 2.37, 2.133)]
    # the slice at 3.2: a triangle of the height 0.3 and the area 0.48
    assert f(X, X - F(1, 10 ** 9)) < F(3, 10) and F(3, 32) * X == F(3, 10)
    assert wet(X) == F(3, 10) * X / 2 == F(48, 100)
    assert F(3, 10) / wet(X) == F(5, 8) == 2 / X
    # the balance point, with thin boards
    n = 4000
    boards = [((k + .5) * 3.2 / n) for k in range(n)]
    total = sum(y * 2 * y / 3.2 ** 2 * 3.2 / n for y in boards)
    assert abs(total - float(g(X))) < 1e-6 and round(float(g(X)), 2) == 2.13
    # the table of the slices: edge, area, edge after the division, balance point
    rows = [tuple(round(float(v), 3) for v in (F(3, 32) * x, wet(x), 2 / x, g(x))) for x in (F(1, 2), F(1), F(2), X)]
    assert rows == [(.047, .012, 4, .333), (.094, .047, 2, .667), (.188, .188, 1, 1.333), (.3, .48, .625, 2.133)]
    # chances from the slice, and the width of the strip that goes away
    assert wet(X) - F(3, 32) * F(24, 10) ** 2 / 2 == F(21, 100) and F(21, 100) / F(48, 100) == F(7, 16)
    assert 1 - (F(24, 10) / X) ** 2 == F(7, 16)
    # the light cluster has a slice that is higher than 1
    assert 2 / F(1, 2) == 4 and g(F(1, 2)) == F(1, 3)
    # the slice in the other direction is level: from y to 4
    y = F(213, 100)
    assert round(float((y + 4) / 2), 2) in (3.06, 3.07) and round(1 / float(4 - y), 2) == .53
    # think about it
    assert g(F(3)) == 2 and (F(2) + 4) / 2 == 3 and 1 - (F(15, 10) / 3) ** 2 == F(3, 4)
    # all under the roof has the volume 1, and the mean of the best guesses is the mean of the dry weights
    m = sum(float(wet(x)) * float(g(x)) * .004 for x in ((k + F(1, 2)) * F(4, 1000) for k in range(1000)))
    assert abs(m - 2) < 1e-4
    print('8.2: all right')
