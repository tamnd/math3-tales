"""The numbers of tale 2.3: a strip that is bent to a circle, a small room and an endless line, and a lamp on a hoop."""
from fractions import Fraction as F
from itertools import permutations
from math import cos, isclose, pi, sin

SEAM = (10, 1, -1, -10)   # degrees from the seam
ROOM = (F(0), F(1, 2), F(9, 10), F(99, 100), F(999, 1000))


def bend(t):
    """The strip [0, 1) goes once round the circle."""
    return cos(2 * pi * t), sin(2 * pi * t)


def unbend(degrees):
    """The place on the strip from which the point of the circle comes, for an angle in degrees from the seam."""
    return F(degrees % 360, 360)


def grow(x):
    return x / (1 - abs(x))


def shrink(y):
    return F(y) / (1 + abs(F(y)))


def cross(u, v):
    """The lamp at (0, 1) sends a ray through (u, v) of the hoop, and the ray crosses the line v = 0 here."""
    return u / (1 - v)


def hoop(t):
    t = F(t)
    return 2 * t / (t * t + 1), (t * t - 1) / (t * t + 1)


def same(one, two, points):
    """Two lists of open sets on the same points are homeomorphic if a bijection carries one onto the other."""
    return any({frozenset(m[p] for p in u) for u in one} == two for m in (dict(zip(points, q, strict=True)) for q in permutations(points)))


if __name__ == '__main__':
    assert [round(float(unbend(d)), 4) for d in SEAM] == [.0278, .0028, .9972, .9722]
    assert all(isclose(a, b, abs_tol=1e-9) for d in SEAM for a, b in zip(bend(unbend(d)), (cos(d * pi / 180), sin(d * pi / 180)), strict=True))
    assert len({tuple(round(c, 6) for c in bend(k / 1000)) for k in range(1000)}) == 1000
    assert bend(0) == (1, 0) and isclose(bend(.25)[1], 1)
    assert [grow(x) for x in ROOM] == [0, 1, 9, 99, 999]
    assert all(shrink(grow(x)) == x and shrink(grow(-x)) == -x for x in ROOM)
    assert all(grow(shrink(y)) == y and abs(shrink(y)) < 1 for y in range(-2000, 2001))
    assert [hoop(t) for t in range(4)] == [(0, -1), (1, 0), (F(4, 5), F(3, 5)), (F(3, 5), F(4, 5))]
    assert all(u * u + v * v == 1 and v != 1 and cross(u, v) == t for t in range(-50, 51) for u, v in [hoop(t)])
    # the smallest map that is continuous, one to one and onto, and has a torn way back: two rooms, first with all sets, then with {}, {1}, {0, 1}
    every = {frozenset(), frozenset({0}), frozenset({1}), frozenset({0, 1})}
    lamp = {frozenset(), frozenset({1}), frozenset({0, 1})}
    assert lamp <= every and not every <= lamp and not same(every, lamp, (0, 1))
    assert same(lamp, {frozenset(), frozenset({0}), frozenset({0, 1})}, (0, 1))
    # question 2 and the number of pieces: "a homeomorphism keeps the pieces that are left" is made exact in Chapter 4 of the handbook (cut points).
    # question 1: x / (1 - x) from (0, 1) to (0, infinity), and y / (1 + y) back
    assert all((F(k, 100) / (1 - F(k, 100))) / (1 + F(k, 100) / (1 - F(k, 100))) == F(k, 100) for k in range(1, 100))
    print('ok')
