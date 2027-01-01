"""The numbers of the workshop of N2 Chapter 7: the cards, the egg tray, the crisp, the puzzles and the next door."""
from fractions import Fraction as F
from itertools import product
from math import cos, isclose, log, pi, sin, sqrt

CARDS = (F(1, 20), F(1, 10), F(1, 5), F(1, 2), F(1))
TRAYS = ((2, 3), (2, 5), (5, 6))
AGAIN = [(a, b) for a in (-.5, .5) for b in (-.5, .5)]


def height(x, y):
    """The height over the well in metres."""
    return 5 * (x * x + 10 * y * y)


def walk(cards, x=F(4), y=F(1)):
    way = [(x, y)]
    for t in cards:
        x, y = x * (1 - t), y * (1 - 10 * t)
        way.append((x, y))
    return way


def tray(m, n):
    """Cups, passes between two neighbour cups, and peaks between four cups, counted one by one."""
    cups = list(product(range(m), range(n)))
    passes = [(a, b) for a in cups for b in cups if a < b and abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1]
    peaks = [(i, j) for i, j in cups if (i + 1, j + 1) in cups]
    return len(cups), len(passes), len(peaks)


def slopes(f, x, y, e=1e-5):
    return (f(x + e, y) - f(x - e, y)) / (2 * e), (f(x, y + e) - f(x, y - e)) / (2 * e)


def bends(f, x, y, e=1e-3):
    a = (f(x + e, y) - 2 * f(x, y) + f(x - e, y)) / e ** 2
    c = (f(x, y + e) - 2 * f(x, y) + f(x, y - e)) / e ** 2
    b = (f(x + e, y + e) - f(x + e, y - e) - f(x - e, y + e) + f(x - e, y - e)) / (4 * e * e)
    return a, b, c


if __name__ == '__main__':
    assert height(4, 1) == 130
    for t in CARDS:
        x, y = walk([t] * 10)[-1]
        print('ten times', t, float(x), float(y), round(float(height(x, y)), 1))
    assert [round(float(height(*walk([t] * 10)[-1])), 1) for t in CARDS[:3]] == [28.7, 9.7, 50.9]
    assert round(float(height(*walk([F(2, 11)] * 10)[-1])), 1) == 2.3
    a, b = walk([CARDS[1], CARDS[4]]), walk([CARDS[4], CARDS[1]])
    assert a == [(4, 1), (F(18, 5), 0), (0, 0)] and b == [(4, 1), (0, -9), (0, 0)]
    assert round(float(height(*a[1])), 1) == 64.8 and height(*b[1]) == 4050
    ways = {n: sum(walk(c)[-1] == (0, 0) for c in product(CARDS, repeat=n)) for n in (1, 2, 3)}
    assert ways[1] == 0 and ways[2] == 2, ways
    assert [5 * z for z in (1, 4, 9, 16, 25)] == [5, 20, 45, 80, 125] and round(float(height(1, 0))) == 5    # the lines of the map
    assert all((walk(c)[-1] == (0, 0)) == (CARDS[1] in c and CARDS[4] in c) for c in product(CARDS, repeat=4))

    assert [tray(*t) for t in TRAYS] == [(6, 7, 2), (10, 13, 4), (30, 49, 20)]
    assert all(c - p + q == 1 for c, p, q in (tray(m, n) for m in range(1, 7) for n in range(1, 8)))

    def q(u):
        return cos(u) ** 2 - sin(u) ** 2                            # the crisp x^2 - y^2 on the circle of radius 1
    signs = [q(2 * pi * (k + .5) / 720) > 0 for k in range(720)]
    assert sum(signs[k] != signs[k - 1] for k in range(720)) == 4 and isclose(q(pi / 4), 0, abs_tol=1e-12)

    # puzzle 1
    forms = [(1, 2, 1), (3, 1, 1), (-1, F(1, 2), -1)]
    assert [a * c - b * b for a, b, c in forms] == [-3, 2, F(3, 4)]
    assert 1 - 4 + 1 == -2
    # puzzle 2
    def f2(x, y): return x ** 3 - 3 * x + y * y
    assert f2(1, 0) == -2 and f2(-1, 0) == 2 and f2(-3, 0) == -18
    assert all(max(map(abs, slopes(f2, x, 0))) < 1e-4 for x in (1, -1))
    # puzzle 3
    ring = [1 + sin(2 * pi * k / 1000) / 2 for k in range(1000)]
    assert max(ring) == 1.5 and min(ring) == .5
    for k in range(50):
        u = 2 * pi * k / 50
        assert isclose(cos(u) ** 2 + cos(u) * sin(u) + sin(u) ** 2, 1 + sin(2 * u) / 2)
    # puzzle 4
    poles = {(0, 0): 1, (1, 0): 2, (0, 1): 2, (1, 1): 5}
    miss = {p: z - (F(1, 2) + 2 * p[0] + 2 * p[1]) for p, z in poles.items()}
    assert list(miss.values()) == [F(1, 2), F(-1, 2), F(-1, 2), F(1, 2)] and sum(v * v for v in miss.values()) == 1
    assert sum(miss.values()) == sum(v * p[0] for p, v in miss.items()) == sum(v * p[1] for p, v in miss.items()) == 0
    for heights in product(range(3), repeat=4):                     # any four poles: the misses are a multiple of (1, -1, -1, 1)
        m = F(heights[0] - heights[1] - heights[2] + heights[3], 4)
        rest = [h - v for h, v in zip(heights, (m, -m, -m, m), strict=True)]
        assert rest[1] - rest[0] == rest[3] - rest[2]               # what is left is a board
    # puzzle 5
    def f5(x, y): return x ** 4 + y ** 4 - 4 * x * y
    assert f5(1, 1) == f5(-1, -1) == -2
    assert [round(v, 2) for v in bends(f5, 1, 1)] == [12, -4, 12] and 144 - 16 == 128
    for i, j in product(range(-20, 21), repeat=2):
        x, y = F(i, 10), F(j, 10)
        assert f5(x, y) == (x * x - 1) ** 2 + (y * y - 1) ** 2 + 2 * (x - y) ** 2 - 2
    # puzzle 6
    def box(x, y): return x * y + 64 / x + 64 / y
    assert box(4, 4) == 48 and max(map(abs, slopes(box, 4, 4))) < 1e-6 and [round(v, 2) for v in bends(box, 4, 4)] == [2, 1, 2]
    assert min(box(i / 20, j / 20) for i in range(1, 400) for j in range(1, 400)) == 48
    # puzzle 7
    def f7(x, y, z): return x * x + 2 * y * y + 3 * z * z + 2 * x * y + 2 * y * z - 2 * z
    h = F(1, 2)
    assert f7(h, -h, h) == -h
    for x, y, z in product(range(-3, 4), repeat=3):
        assert f7(x, y, z) == (x + y) ** 2 + (y + z) ** 2 + 2 * (z - h) ** 2 - h
    # puzzle 9
    def f9(x, y): return (1 - x) ** 2 + 100 * (y - x * x) ** 2
    assert f9(1, 1) == 0 and [round(v) for v in bends(f9, 1, 1, 1e-4)] == [802, -400, 200] and 802 * 200 - 400 ** 2 == 400
    big = 501 + sqrt(501 ** 2 - 400)
    small = 400 / big
    assert round(big, 1) == 1001.6 and round(small, 1) == .4 and round(2 / big, 4) == .002
    print('best factor', (big - small) / (big + small), 'halve after', log(2) / -log((big - small) / (big + small)))

    # the next door
    for x, y in AGAIN:
        assert (300 * (1 - x * x), 300 * (1 - y * y)) == (225, 225)
    assert round(300 * (1 - .1 ** 2)) == 297
    print('workshop: all sums agree')
