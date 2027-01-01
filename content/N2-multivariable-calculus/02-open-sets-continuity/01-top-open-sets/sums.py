"""The numbers of N2 2.1: a round meadow of radius 100 steps, the room of each sheep, and the goat on the fence."""
from fractions import Fraction as F
from math import cos, pi, sin, sqrt
from random import Random

RADIUS = 100
SHEEP = [(-30, 40), (64, -48), (-57, -76), (F('79.2'), F('59.4'))]  # steps to the east, steps to the north
ROPES = [40, 15, 4, F(1, 2)]
GOAT, STRANGER = (60, 80), (75, 100)
RINGS = [10, 1, F(1, 10)]
CIRCLES = [F(1, k) for k in range(1, 9)]


def root(q):
    """The exact square root of a fraction that is a square."""
    q = F(q)
    a, b = round(sqrt(q.numerator)), round(sqrt(q.denominator))
    assert a * a == q.numerator and b * b == q.denominator
    return F(a, b)


def length(p):
    return root(F(p[0]) ** 2 + F(p[1]) ** 2)


FAR = [length(p) for p in SHEEP]
ROOM = [RADIUS - d for d in FAR]


def beside(ring):
    """Two places on the straight line from the middle post through the goat, half a ring before her and half a ring behind her."""
    return [tuple(c * (1 + s * F(ring) / 2 / RADIUS) for c in GOAT) for s in (-1, 1)]


def leaves(d):
    """The number of the first circle 1, 1/2, 1/3 ... whose open disc does not contain a place at distance d."""
    k = 1
    while d < F(1, k):
        k += 1
    return k


if __name__ == '__main__':
    assert FAR == [50, 80, 95, 99] and ROOM == [50, 20, 5, 1] and all(r < m for r, m in zip(ROPES, ROOM, strict=True))
    # a second way: walk round each sheep at the end of the rope and look at the greatest distance to the middle post
    for p, r, d in zip(SHEEP, ROPES, FAR, strict=True):
        walk = [sqrt((p[0] + r * cos(2 * pi * i / 3600)) ** 2 + (p[1] + r * sin(2 * pi * i / 3600)) ** 2) for i in range(3600)]
        assert max(walk) <= d + r + 1e-9 < RADIUS and max(walk) > d + r - .01
    # a rope of 10 steps is too long for sheep 3, and a sheep at 99.9 has less room than the half step of sheep 4
    assert 95 + 10 > RADIUS > F('99.9') + F(1, 20) and F('99.9') + F(1, 2) > RADIUS
    # the triangle inequality for places taken by chance
    chance = Random(21)
    for _ in range(2000):
        a, b = ([chance.uniform(-150, 150) for _ in range(2)] for _ in range(2))
        assert sqrt(b[0] ** 2 + b[1] ** 2) <= sqrt(a[0] ** 2 + a[1] ** 2) + sqrt((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) + 1e-9
    # the goat stands on the line, and each ring round her has a place inside and a place outside
    assert length(GOAT) == RADIUS and length(STRANGER) == 125
    assert [beside(r) for r in RINGS[:2]] == [[(57, 76), (63, 84)], [(F('59.7'), F('79.6')), (F('60.3'), F('80.4'))]]
    for r in RINGS:
        near, far = beside(r)
        assert (length(near), length(far)) == (RADIUS - F(r) / 2, RADIUS + F(r) / 2)
        assert all(root(sum((F(u) - v) ** 2 for u, v in zip(q, GOAT, strict=True))) == F(r) / 2 for q in (near, far))
    # the circles 1, 1/2, 1/3 ... : a place 0.3 steps from the post is lost at the fourth
    assert leaves(F('0.3')) == 4 and F(1, 4) < F('0.3') < F(1, 3) and leaves(F('0.01')) == 100
    # the closed discs with radius 1 - 1/k: a place at 0.99 is in from k = 100 on, a place at 1 never
    assert next(k for k in range(1, 1000) if F('0.99') <= 1 - F(1, k)) == 100 and all(1 - F(1, k) < 1 for k in range(1, 1000))
    # square ropes: a square with the side 2r contains the disc of radius r and lies in the disc of radius 1.5 r
    assert sqrt(2) < 1.5
    # think about it: the place (0.6, 0.8) x 1/2 in the disc of radius 1 without its middle
    assert length((F(3, 10), F(4, 10))) == F(1, 2) == min(F(1, 2), 1 - F(1, 2))
    print('ok')
