"""The numbers of P1 7.2: the table of the kites, its edges, two price lists, and two ribbons on a cord."""
import random
from fractions import Fraction as Q

# TABLE[pull][height - 1]
TRUE = {3: (1, 8, 21), 2: (9, 23, 13), 1: (17, 6, 2)}
OLIVER = {3: (8, 11, 11), 2: (12, 17, 16), 1: (7, 9, 9)}
TRADED = {3: (3, 8, 19), 2: (9, 23, 13), 1: (15, 6, 4)}
PULLS, HEIGHTS = (3, 2, 1), (1, 2, 3)


def edges(t):
    return tuple(sum(t[p]) for p in PULLS), tuple(sum(t[p][h - 1] for p in PULLS) for h in HEIGHTS)


def mean(t, g):
    return Q(sum(t[p][h - 1] * g(h, p) for p in PULLS for h in HEIGHTS), 100)


def fits():
    """How many tables of whole numbers have the same edges."""
    (r3, r2, r1), (c1, c2, c3) = edges(TRUE)
    n = 0
    for a in range(min(r1, c1) + 1):
        for b in range(min(r1 - a, c2) + 1):
            for c in range(min(r2, c1 - a) + 1):
                for d in range(min(r2 - c, c2 - b) + 1):
                    top = r3 - (c1 - a - c) - (c2 - b - d)
                    n += top >= 0 and (r1 - a - b) + (r2 - c - d) + top == c3
    return n


def filled(block):
    """The whole table from the edges and the four cells with height 1, 2 and pull 1, 2."""
    (r3, r2, r1), (c1, c2, _) = edges(TRUE)
    (a, b), (c, d) = block
    top = (c1 - a - c, c2 - b - d)
    return {3: (*top, r3 - sum(top)), 2: (c, d, r2 - c - d), 1: (a, b, r1 - a - b)}


def cord(event, n=200_000, seed=7):
    """The share of n pairs of ribbons for which event(left, right) holds."""
    r = random.Random(seed)
    return sum(event(*sorted((r.random(), r.random()))) for _ in range(n)) / n


def strip_sum(low, high, a, b, n=2000):
    """Thickness 2 added up over x from a to b and y from low(x) to high(x), with thin boards."""
    w = (b - a) / n
    return sum(2 * max(high(x) - low(x), 0) * w for x in (a + (i + .5) * w for i in range(n)))


if __name__ == '__main__':
    assert edges(TRUE) == edges(OLIVER) == edges(TRADED) == ((30, 45, 25), (27, 37, 36))
    assert TRUE[2][2] + TRUE[1][2] == 15 and OLIVER[2][2] + OLIVER[1][2] == 25
    assert filled(((17, 6), (9, 23))) == TRUE and 17 + 6 + 9 + 23 == 55
    assert fits() == 129440
    assert mean(TRUE, lambda x, y: x) == Q(209, 100) == Q(27 + 2 * 37 + 3 * 36, 100)
    assert mean(TRUE, lambda x, y: y) == Q(205, 100) == Q(25 + 2 * 45 + 3 * 30, 100)
    for t in (TRUE, OLIVER, TRADED):
        assert mean(t, lambda x, y: x + y) == Q(414, 100)
    assert [mean(t, lambda x, y: x * y) for t in (TRUE, OLIVER)] == [Q(463, 100), Q(429, 100)]
    assert [k * v for k, v in ((3, 1), (6, 8), (9, 21), (2, 9), (4, 23), (6, 13), (1, 17), (2, 6), (3, 2))] == [3, 48, 189, 18, 92, 78, 17, 12, 6]
    # the cord: thickness 2 on the triangle 0 < x < y < 1, and the three questions
    assert abs(strip_sum(lambda x: x, lambda x: 1, 0, 1) - 1) < 1e-6
    assert abs(strip_sum(lambda x: 2 * x, lambda x: 1, 0, .5) - Q(1, 2)) < 1e-6 and 2 * Q(1, 2) * Q(1, 2) * 1 == Q(1, 2)
    assert abs(strip_sum(lambda x: x + .5, lambda x: 1, 0, .5) - Q(1, 4)) < 1e-6 and 2 * Q(1, 2) * Q(1, 2) ** 2 == Q(1, 4)
    assert abs(cord(lambda x, y: y > 2 * x) - .5) < .005 and abs(cord(lambda x, y: y - x > .5) - .25) < .005
    # the left ribbon in the first half: the area under 2(1 - x) from 0 to 1/2
    assert (2 + 1) * Q(1, 2) / 2 == Q(3, 4) and abs(cord(lambda x, y: x < .5) - .75) < .005
    print('ok')
