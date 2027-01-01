"""The numbers of tale 4.5: the walk east and then north at the hut, the slopes beside a post, and the ripples on the pond."""
import os
import sys
from fractions import Fraction as F
from math import cos, hypot, pi, sin

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from mountain import arrow, height

# one post at each crossing of the kilometre lines, and one in the middle of each square
POSTS = [(x, y) for x in range(-2, 3) for y in range(-2, 3)] + [(F(2 * x + 1, 2), F(2 * y + 1, 2)) for x in range(-2, 2) for y in range(-2, 2)]


def board(h, k):
    """The board at the hut."""
    return 1200 + 300 * h + 300 * k


def near(d):
    """Within the distance d of the hut: the smallest slope, the largest gap of the two slopes, the bound for gap divided by distance."""
    low = 300 * (1 - d * d)
    return low, 300 - low, 2 * (300 - low)


NEAR = [(d, *near(d)) for d in (F(1, 10), F(1, 100), F(1, 1000))]


def beside(y):
    """The slope to the east of the first model at (0, y)."""
    return 1 / y


def pond(x, y=0.0):
    r = hypot(x, y)
    return r * r * sin(1 / r) if r else 0.0


def pond_slope(x):
    """The slope to the east at (x, 0), for x not 0. At 0 it is 0."""
    return 2 * x * sin(1 / x) - cos(1 / x)


DOWN = [1 / (2 * pi * n) for n in (1, 2, 10)]
UP = [1 / ((2 * n - 1) * pi) for n in (2, 3, 11)]

if __name__ == '__main__':
    t = F(1, 10)
    assert len(POSTS) == 41 == len(set(POSTS)) and (0, 0) in POSTS
    assert sum(2 in (abs(x), abs(y)) for x, y in POSTS) == 16
    assert [height(0, 0), height(t, 0), height(t, t)] == [1200, F('1229.9'), F('1259.8')]
    assert board(t, t) == 1260 and board(t, t) - height(t, t) == F('0.2')
    assert round(.2 / hypot(.1, .1), 2) == 1.41
    assert [[float(q) for q in row] for row in NEAR] == [[.1, 297, 3, 6], [.01, 299.97, .03, .06], [.001, 299.9997, .0003, .0006]]
    # the bound holds on all ways: many steps in the round place
    for d, _, _, most in NEAR:
        for i in range(36):
            for s in (1, .5, .1):
                h, k = float(d) * s * cos(pi * i / 18), float(d) * s * sin(pi * i / 18)
                assert abs(height(h, k) - board(h, k)) / hypot(h, k) <= float(most) + 1e-7
    # the place with the slope of the whole leg (mean value theorem): 300 (1 - q^2) = 299 for q^2 = 1/300
    q = (1 / 300) ** .5
    assert 0 < q < .1 and abs(arrow(q, 0)[0] - 299) < 1e-9 and round(q, 3) == .058
    # the first model beside its middle
    assert [beside(y) for y in (t, F(1, 100), F(1, 1000))] == [10, 100, 1000]
    for y in (.1, .01):
        e = 1e-7
        assert abs((e * y / (e * e + y * y) + e * y / (e * e + y * y)) / (2 * e) - 1 / y) < 1e-3
    # the pond: the gap is at most the square of the distance, and the slopes go on jumping
    assert all(abs(pond(.001 * i, .0007 * i)) <= hypot(.001 * i, .0007 * i) ** 2 for i in range(1, 300))
    assert [round(x, 4) for x in DOWN] == [.1592, .0796, .0159] and [round(x, 4) for x in UP] == [.1061, .0637, .0152]
    for x, want in [(x, -1) for x in DOWN] + [(x, 1) for x in UP]:
        e = 1e-7
        assert abs(pond_slope(x) - want) < 1e-12 and abs((pond(x + e) - pond(x - e)) / 2 / e - want) < 1e-4
    # the question: sin(x^2 y) + e^(x - y) at (0, 0)
    from math import exp
    f = lambda x, y: sin(x * x * y) + exp(x - y)
    e = 1e-6
    assert abs((f(e, 0) - f(-e, 0)) / 2 / e - 1) < 1e-9 and abs((f(0, e) - f(0, -e)) / 2 / e + 1) < 1e-9
