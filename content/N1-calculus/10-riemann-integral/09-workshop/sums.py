"""The numbers of the workshop of Chapter 10: a pancake on squared paper, four posts, rice in a loaf tin, the puzzles and the water of the last page."""
import os
import sys
from fractions import Fraction as F
from itertools import combinations
from math import pi, sqrt

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from meadow import equal, inside, outside, whole


def squares(n):
    """The squares of a circle with a radius of n squares and its middle at a corner: wholly inside, and on the edge."""
    q = [(a, b) for a in range(n) for b in range(n)]
    full = sum((a + 1) ** 2 + (b + 1) ** 2 <= n * n for a, b in q)
    return 4 * full, 4 * (sum(a * a + b * b < n * n for a, b in q) - full)


def doubt(posts):
    return outside(posts) - inside(posts)


BEST = [0, 32, 53, 70, 86, 100]
GATE, FAR = [0, 1, 2, 3, 4, 100], [0, 96, 97, 98, 99, 100]

if __name__ == '__main__':
    # the pancake with a radius of 10 cm, in squares of 2, 1 and half a centimetre
    for n, full, edge, low, high in ((5, 60, 28, 240, 352), (10, 276, 68, 276, 344), (20, 1176, 148, 294, 331)):
        side = F(10, n)
        assert squares(n) == (full, edge) and full * side ** 2 == low < 100 * pi < high == (full + edge) * side ** 2
        assert edge <= 4 * (2 * n - 1)
    assert round(100 * pi, 1) == 314.2 and 352 - 240 == 112 and 344 - 276 == 68 and 331 - 294 == 37
    assert [(a, b) for a in range(1, 10) for b in range(1, 10) if a * a + b * b == 100] == [(6, 8), (8, 6)] and 19 - 2 == 17 == 68 // 4
    # the edge of a leaf, 60 cm long: at most four squares for each piece as long as a side
    assert 60 * 4 == 240 and 120 * 4 == 480 and 480 * F(1, 4) == F(240, 2)
    # four posts
    for p, low, high in (([0, 20, 40, 60, 80, 100], 4400, 6400), (BEST, 4512, 6333.9), (GATE, 2015.5, 11600.3), (FAR, 2380.3, 11235.5)):
        assert (round(float(inside(p)), 1), round(float(outside(p)), 1)) == (low, high), (float(inside(p)), float(outside(p)))
    small = {p: sum((b - a) * (b * b - a * a) for a, b in zip((0, *p), (*p, 100), strict=True)) for p in combinations(range(1, 100), 4)}
    assert min(small, key=small.get) == tuple(BEST[1:-1]) and max(small, key=small.get) == tuple(GATE[1:-1])
    assert [round(float(doubt(p)), 1) for p in (BEST, FAR, GATE)] == [1821.9, 8855.2, 9584.8]
    assert doubt(equal(6)) == F(5000, 3) and round(doubt(equal(6))) == 1667
    # the rice: the slope, the river and the step, in centimetres along 30 cm
    card = lambda x: 3 * (F(x) / 30) ** 2
    assert [card(x) for x in (0, 10, 20, 30)] == [0, F(1, 3), F(4, 3), 3]
    n = 3000
    assert abs(sum(card(F(30 * k, n)) * F(30, n) for k in range(1, n + 1)) - 30) < .05 and abs(card(F(173, 10)) - 1) < .003 and round(30 / sqrt(3), 1) == 17.3
    assert 30 * 10 * F(3, 2) == 450 and F(15 * 1 + 15 * 2, 30) == F(3, 2)
    # the puzzles
    sq = lambda x: F(x) ** 2
    assert (inside(equal(3, 0, 3), sq), outside(equal(3, 0, 3), sq)) == (5, 14)
    p = [F(0), F(1), F(2), F(5, 2), F(3)]
    assert (inside(p, sq), outside(p, sq)) == (F(49, 8), F(101, 8)) and (6.125, 12.625) == (49 / 8, 101 / 8)
    assert squares(100)[1] <= 4 * 199 == 796 and 796 * F(1, 100) == F('7.96') and squares(100)[1] == 4 * 199 - 4 * 4
    assert F(9, 2) - F(1, 2) == 4 and F(9, 2) + F(1, 2) == 5
    assert F(9, 3) == 3 and 2 * F(1) + 1 * F(7) == 9
    assert 100 * F(2, 100) == 2
    # the water of the last page has the numbers of the meadow
    assert whole(0, 100) == 5333 + F(1, 3) and 31 * 24 * 60 == 44640
    print('10.9: all sums right')
