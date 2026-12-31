"""The numbers of P1 7.6: three ways to lay a straw on a round table of radius 1, rings, and kites round a peg."""
import random
from math import acos, asin, cos, exp, hypot, pi, sin, sqrt

THROWS = 300


def rim(g):
    """Oliver: two points on the edge. Returns both points."""
    a, b = 2 * pi * g.random(), 2 * pi * g.random()
    return (cos(a), sin(a)), (cos(b), sin(b))


def across(d, turn):
    """The straw at the distance d from the centre, at right angles to the direction turn."""
    h = sqrt(max(0, 1 - d * d))
    c, s = cos(turn), sin(turn)
    return (d * c - h * s, d * s + h * c), (d * c + h * s, d * s - h * c)


def radius(g):
    """Alice: a direction and a place on this radius."""
    turn = 2 * pi * g.random()
    return across(g.random(), turn)


def lentil(g):
    """The kite maker: a lentil on the table, the straw has its middle there."""
    while True:
        x, y = 2 * g.random() - 1, 2 * g.random() - 1
        if x * x + y * y < 1:
            break
    d = hypot(x, y)
    return across(d, acos(x / d) if y >= 0 else -acos(x / d))


WAYS = {'rim': rim, 'radius': radius, 'lentil': lentil}


def length(straw):
    (a, b), (c, d) = straw
    return hypot(a - c, b - d)


def count(way, n=THROWS, seed=3):
    g = random.Random(seed)
    return sum(length(WAYS[way](g)) > sqrt(3) for _ in range(n))


COUNTS = {w: count(w) for w in WAYS}
BELOW = {'rim': lambda d: 2 / pi * asin(d), 'radius': lambda d: d, 'lentil': lambda d: d * d}   # chance that the distance is at most d
DENSITY = {'rim': lambda d: 2 / (pi * sqrt(1 - d * d)), 'radius': lambda d: 1, 'lentil': lambda d: 2 * d}


def landings(n=200, seed=8):
    """The kites of the picture: both errors are normal and independent."""
    g = random.Random(seed)
    return [(g.gauss(0, 1), g.gauss(0, 1)) for _ in range(n)]


def peg(r):
    return r * exp(-r * r / 2)


def peg_below(r):
    return 1 - exp(-r * r / 2)


if __name__ == '__main__':
    assert COUNTS == {'rim': 97, 'radius': 155, 'lentil': 75}
    assert [round(BELOW[w](.5), 9) for w in WAYS] == [round(1 / 3, 9), .5, .25]
    assert abs(2 * sqrt(1 - .25) - sqrt(3)) < 1e-12
    assert abs(asin(.5) - pi / 6) < 1e-12 and abs(2 / pi * asin(1) - 1) < 1e-12
    for w in WAYS:
        assert abs(count(w, 60_000, 9) / 60_000 - BELOW[w](.5)) < .008
        for d in (.2, .5, .8):
            assert abs((BELOW[w](d + 1e-6) - BELOW[w](d - 1e-6)) / 2e-6 - DENSITY[w](d)) < 1e-6
    # rings of width 0.1: the area is (outer^2 - inner^2) * pi
    assert abs(.1 ** 2 - .01) < 1e-12 and abs(.6 ** 2 - .5 ** 2 - .11) < 1e-12 and abs((.6 ** 2 - .5 ** 2) / 2 - .55 * .1) < 1e-12
    # kites round a peg
    assert [round(peg_below(r), 2) for r in (.1, 1, 2)] == [0, .39, .86] and round(peg_below(.1), 3) == .005
    assert round(peg_below(1.05) - peg_below(.95), 3) == .061 and round(peg_below(1.1) - peg_below(1), 3) == .060
    assert max(range(1, 400), key=lambda k: peg(k / 100)) == 100
    far = [hypot(*p) for p in landings()]
    ends = ((0, .5), (.5, 1), (1, 1.5), (1.5, 2), (2, 99))
    assert [sum(a < d <= b for d in far) for a, b in ends] == [22, 59, 56, 36, 27]
    assert [round(200 * (peg_below(b) - peg_below(a))) for a, b in ends] == [24, 55, 56, 38, 27]
    assert sum(d <= .1 for d in far) == 1 and sum(d > 1 for d in far) == 119
    g = random.Random(76)
    n, far, right, both = 200_000, 0, 0, 0
    for _ in range(n):
        x, y = g.gauss(0, 1), g.gauss(0, 1)
        a, b = hypot(x, y) > 1, x > abs(y)
        far, right, both = far + a, right + b, both + (a and b)
    assert abs(far / n - exp(-.5)) < .004 and abs(both / n - far / n * right / n) < .003
    # the first question: length at most 1 means a distance of at least sqrt(3)/2
    q = sqrt(3) / 2
    assert [round(1 - BELOW[w](q), 3) for w in WAYS] == [.333, .134, .25]
    print('ok')
