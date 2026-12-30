"""The numbers of the workshop of G1 Chapter 11: the game with six threads, posts on a dial, squares cut from paper, and the puzzles."""
from fractions import Fraction as F
from itertools import product
from math import atan, cos, degrees, pi, radians, sin

WAYS = {'left': (-1, 0), 'right': (1, 0), 'up': (0, 1), 'down': (0, -1)}
# A thread has the direction of its shortest way from the centre in degrees, and its distance from the centre in radii.
THREADS = ((0, 0), (90, 0), (45, 0), (0, .5), (45, .3), (270, .25))
START = 40  # centimetres


def gap(thread, way):
    """How far the new centre is from the thread, in radii. The new centre is half a radius away from the old one."""
    turn, far = thread
    x, y = WAYS[way]
    return abs(x / 2 * cos(radians(turn)) + y / 2 * sin(radians(turn)) - far)


def safe(thread, way, size):
    """The new disc, with its edge, has to lie inside the old one and must not touch the thread."""
    return gap(thread, way) > size + 1e-9 and .5 + size < 1 - 1e-9


SAFE = [[way for way in WAYS if safe(thread, way, .25)] for thread in THREADS]
RADII = [START / 4**n for n in range(len(THREADS) + 1)]

POST = 3  # centimetres from post to post, from the pin to the road, and from the pin to the dial
DIAL = {n: (degrees(atan(n)), 10 * POST * atan(1 / n)) for n in (1, 2, 3, 5, 9, 100)}


def squares(a, b):
    """Cut the largest square from a sheet a by b, again and again. The list has the side and the number of the squares."""
    out = []
    while b:
        out.append((b, a // b))
        a, b = b, a % b
    return out


def climb(x):
    return 1 / (x * (1 - x))


def blocks(houses):
    """All ways to put the houses into blocks."""
    if not houses:
        return [[]]
    first, *rest = houses
    return [new for old in blocks(rest) for new in ([[[first], *old]] + [[*old[:i], [first, *old[i]], *old[i + 1:]] for i in range(len(old))])]


POWERS = {x: [x**n for n in (1, 10, 100, 1000)] for x in (.5, .9, .99, .999, 1)}


if __name__ == '__main__':
    # the game
    assert SAFE == [['left', 'right'], ['up', 'down'], ['left', 'right', 'up', 'down'], ['left', 'up', 'down'], ['left', 'down'], ['up']]
    assert not any(safe(t, w, .5) for t, w in product(THREADS, WAYS))  # half as large: it always touches the edge
    assert all(any(safe((turn, k / 20), w, .25) for w in WAYS) for turn in range(0, 360, 5) for k in range(21))  # a safe way for each straight thread
    assert [round(r, 4) for r in RADII] == [40, 10, 2.5, .625, .1562, .0391, .0098]

    # why one of four directions is safe: the four centres make a square, and in each direction it is wider than the strip of 1/2
    assert all(max(abs(cos(radians(a))), abs(sin(radians(a)))) >= .5**.5 - 1e-9 for a in range(91))
    assert round(.5**.5, 1) == .7 and (8 * .5, round(8 * .3, 1), 8 * .25) == (4, 2.4, 2)

    # the dial
    assert 9 < 30 * atan(1 / 3) < 10  # the mark of post 3 is in the last ten millimetres
    assert {n: (round(a, 1), round(m, 1)) for n, (a, m) in DIAL.items()} == {
        1: (45.0, 23.6), 2: (63.4, 13.9), 3: (71.6, 9.7), 5: (78.7, 5.9), 9: (83.7, 3.3), 100: (89.4, .3)}
    assert round(10 * POST * pi / 2) == 47

    # the paper
    assert squares(297, 210) == [(210, 1), (87, 2), (36, 2), (15, 2), (6, 2), (3, 2)]
    assert F(297, 210) == F(99, 70) and 99**2 - 2 * 70**2 == 1

    # the puzzles
    assert round(climb(.1) - climb(.5) + .4, 2) == 7.51
    assert 1 / (3 + F(1, 7)) == F(7, 22)
    x = (5**.5 - 1) / 2
    assert abs(1 / x - (1 + x)) < 1e-12 and round(x, 3) == .618
    assert len(blocks([1, 2, 3])) == 5 and len(blocks([1, 2, 3, 4])) == 15
    walk = [sum(5**k for k in range(n)) for n in range(1, 6)]
    assert walk == [1, 6, 31, 156, 781] and all(4 * w + 1 == 5**(n + 1) for n, w in enumerate(walk))
    assert all(abs(a**.5 - b**.5)**2 <= abs(a - b) + 1e-12 for a, b in product([k / 50 for k in range(51)], repeat=2))

    # the next door
    assert [round(v, 5) for v in POWERS[.9]] == [.9, .34868, .00003, 0]
    assert [round(v, 3) for v in POWERS[.99]] == [.99, .904, .366, 0] and [round(v, 2) for v in POWERS[.999]] == [1.0, .99, .9, .37]
    print('ok')
