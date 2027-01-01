"""The numbers of tale 10.7: grain on the map of a lake, the usual mistake of a throw, nets of middle points, and many directions."""
import random
from math import atan2, cos, e, exp, hypot, isclose, pi, sin, sqrt

WIDE, HIGH = 4, 3  # the map in kilometres
MIDDLE = (1.95, 1.62)
WAVES = [(1, .16, .9), (2, .24, 2.2), (3, .13, .4), (5, .07, 1.1), (7, .045, 2.6)]
SEED = 1  # the first seed that was tried


def shore(w):
    """The distance of the shore from the middle in the direction w, before the lake is stretched 1.25 times to the east."""
    return 1.0994 * (1 + sum(a * cos(k * w + p) for k, a, p in WAVES))


def edge(n=400):
    """Points of the shore, in kilometres."""
    return [(MIDDLE[0] + 1.25 * shore(w) * cos(w), MIDDLE[1] + shore(w) * sin(w)) for w in (2 * pi * k / n for k in range(n))]


def wet(x, y):
    u, v = (x - MIDDLE[0]) / 1.25, y - MIDDLE[1]
    return hypot(u, v) <= shore(atan2(v, u))


def throw(r, n):
    """n grains that fall evenly on the map."""
    return [(WIDE * r.random(), HIGH * r.random()) for _ in range(n)]


def oliver(n=100):
    """n grains from a hand that is held low over the middle of the map: most of them fall close to it."""
    r, spots = random.Random(SEED), []
    while len(spots) < n:
        x, y = r.gauss(2, .7), r.gauss(1.5, .6)
        if 0 <= x <= WIDE and 0 <= y <= HIGH:
            spots.append((x, y))
    return spots


def lakes():
    """The five throws of the tale, one after the other from the same seed."""
    r = random.Random(SEED)
    return [(n, throw(r, n)) for n in (100, 100, 400, 1600, 6400)]


def area(n, hits):
    return WIDE * HIGH * hits / n


def usual(n):
    """The usual mistake of n grains in square kilometres, for a lake of 5 square kilometres on a map of 12."""
    return sqrt(35 / n)


def net(nx, ny):
    """How many middle points of a net lie on the lake."""
    return sum(wet((i + .5) * WIDE / nx, (j + .5) * HIGH / ny) for i in range(nx) for j in range(ny))


def middles(k):
    """Litres of snow in the blue room, height exp(x + y) decimetres, from k by k middle points."""
    return 100 * sum(exp((i + .5) / k + (j + .5) / k) for i in range(k) for j in range(k)) / k**2


BLUE_ROOM = 100 * (e - 1)**2
SPREAD = 100 * sqrt(((e * e - 1) / 2)**2 - (e - 1)**4)  # the usual distance of one measured height from the mean, in litres

if __name__ == '__main__':
    points = edge(20000)
    assert all(0 < x < WIDE and 0 < y < HIGH for x, y in points)
    exact = abs(sum(a * d - b * c for (a, b), (c, d) in zip(points, points[1:] + points[:1], strict=True))) / 2
    assert round(exact, 2) == 5.00 and abs(area(4000000 // 16, net(500, 500)) - 5) < .01
    hits = [(n, sum(wet(*s) for s in spots)) for n, spots in lakes()]
    assert hits == [(100, 40), (100, 38), (400, 172), (1600, 672), (6400, 2668)]
    assert [round(area(*h), 2) for h in hits] == [4.8, 4.56, 5.16, 5.04, 5.0]
    # one grain says 12 or 0, and the lake has 5
    assert (5 * 7**2 + 7 * 5**2) / 12 == 35 and round(sqrt(35), 1) == 5.9
    assert [round(usual(n), 2) for n in (100, 400, 1600, 6400)] == [.59, .3, .15, .07]
    assert 5 * 7 * 7 - 7 * 7 * 5 == 0 == 5 * -5 * 7 + 7 * 5 * 5
    # the grains alone: the share p instead of 5/12
    assert round(12 * sqrt(.4 * .6 / 100), 2) == .59
    assert all(isclose(p * (12 * (1 - p))**2 + (1 - p) * (12 * p)**2, 144 * p * (1 - p)) for p in (.4, .38, 5 / 12))
    # Figure 2: nine of the first twenty throws lie outside the band
    r = random.Random(7)
    assert sum(abs(area(100, sum(wet(*s) for s in throw(r, 100))) - 5) > usual(100) for _ in range(20)) == 9
    # twenty throws of each size: about two thirds lie within one usual mistake
    near = [abs(area(n, sum(wet(*s) for s in throw(r, n))) - 5) < usual(n) for r in (random.Random(s) for s in range(100, 200)) for n in (100, 400)]
    assert 120 < sum(near) < 150
    assert sum(wet(*s) for s in oliver()) == 85 and area(100, 85) == 10.2
    # the net on the lake
    assert net(12, 9) == 44 and round(area(108, 44), 2) == 4.89
    # the blue room
    assert round(BLUE_ROOM, 1) == 295.2
    assert [round(BLUE_ROOM - middles(k), 2) for k in (2, 4, 8, 16, 32)] == [6.07, 1.53, .38, .1, .02]
    assert [round(SPREAD / k, 1) for k in (2, 4, 8, 16, 32)] == [61.0, 30.5, 15.2, 7.6, 3.8]
    grid = [100 * exp((i + .5) / 400 + (j + .5) / 400) for i in range(400) for j in range(400)]
    mean = sum(grid) / len(grid)
    assert isclose(sqrt(sum((g - mean)**2 for g in grid) / len(grid)), SPREAD, rel_tol=1e-3)
    # the fullest of ten rooms: a hundred winters, and the exact mean 10/11
    r = random.Random(SEED)
    full = [max(r.random() for _ in range(10)) for _ in range(100)]
    mean = sum(full) / 100
    assert round(mean, 2) == .91 == round(10 / 11, 2) and round(sqrt(sum((h - mean)**2 for h in full) / 100) / 10, 2) == .01
    # many directions
    assert [2**n for n in (1, 2, 3, 10, 20)] == [2, 4, 8, 1024, 1048576]
    assert [2**(n // 2) for n in (2, 4, 10, 20)] == [2, 4, 32, 1024]
    # the puzzles
    for k, right in ((1, .5), (2, .625)):
        assert sum(((i + .5) / k)**2 + ((j + .5) / k)**2 for i in range(k) for j in range(k)) / k**2 == right
    assert isclose((2 / 3 - .5) / (2 / 3 - .625), 4)
    print('ok')
