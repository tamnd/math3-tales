"""Sums for the workshop of A2 11: saucers and dice, tables from one pair or two, two lids, the puzzles."""
import math
from fractions import Fraction
from itertools import product

HONEST = ((2, 4), (3, 6))               # (2, 3) with (1, 2)
LIAR = ((2, 4), (4, 5))                 # one bean has moved
TARGETS = (((2, -1), (4, -2)), ((3, 1), (1, 1)), ((0, 2), (0, 3)), ((0, 1), (1, 0)), ((6, 4), (9, 6)))
ONE = (((1, 2), (2, -1)), None, ((2, 3), (0, 1)), None, ((2, 3), (3, 2)))
TWO = (None, (((1, 1), (1, 1)), ((1, 0), (2, 0))), None, (((1, 0), (0, 1)), ((0, 1), (1, 0))), None)
LIDS = ((4, 3), (4, 6), (5, 6), (6, 6), (6, 3))


def outer(u, v):
    return tuple(tuple(a * b for b in v) for a in u)


def plus(s, t):
    return tuple(tuple(a + b for a, b in zip(x, y, strict=True)) for x, y in zip(s, t, strict=True))


def cross(t):
    """The two products of the cross check."""
    return t[0][0] * t[1][1], t[0][1] * t[1][0]


def walk(m, n, start=(0, 0)):
    """The squares that a bean visits if it goes one row down and one column to the right at each beat."""
    out, q = [start], ((start[0] + 1) % m, (start[1] + 1) % n)
    while q != start:
        out.append(q)
        q = (q[0] + 1) % m, (q[1] + 1) % n
    return out


def rings(m, n):
    """All rings of the table of m rows and n columns."""
    left, out = set(product(range(m), range(n))), []
    while left:
        ring = walk(m, n, min(left))
        out.append(ring)
        left -= set(ring)
    return out


DICE = sum(p * s == q * r for p, q, r, s in product(range(1, 7), repeat=4))
WALK = walk(4, 6)
SECOND = walk(4, 6, (0, 1))
E6, B6 = range(6), (0, 1, 1, 1, 1, 0)
# the five pictures of 6 by 6 squares: 1 is black
PICTURES = (outer((0, 1, 1, 1, 0, 0), (0, 1, 1, 1, 1, 0)),
            tuple(tuple((i + j + 1) % 2 for j in E6) for i in E6),
            tuple(tuple(int(i in (2, 3) or j in (2, 3)) for j in E6) for i in E6),
            tuple(tuple(int(i in (0, 5) or j in (0, 5)) for j in E6) for i in E6),
            tuple(tuple(int(j <= i) for j in E6) for i in E6))
# strips that make the first four, added without any overlap
STRIPS = ((((0, 1, 1, 1, 0, 0), (0, 1, 1, 1, 1, 0)),),
          (((1, 0) * 3, (1, 0) * 3), ((0, 1) * 3, (0, 1) * 3)),
          (((0, 0, 1, 1, 0, 0), (1,) * 6), ((1, 1, 0, 0, 1, 1), (0, 0, 1, 1, 0, 0))),
          (((1, 0, 0, 0, 0, 1), (1,) * 6), (B6, (1, 0, 0, 0, 0, 1))))


def rank(t):
    rows, n = [[Fraction(a) for a in line] for line in t], 0
    for j in range(len(t[0])):
        k = next((i for i in range(n, len(rows)) if rows[i][j]), None)
        if k is None:
            continue
        rows[n], rows[k] = rows[k], rows[n]
        for i in range(n + 1, len(rows)):
            q = rows[i][j] / rows[n][j]
            rows[i] = [a - q * b for a, b in zip(rows[i], rows[n], strict=True)]
        n += 1
    return n


RANKS = tuple(rank(t) for t in PICTURES)

if __name__ == '__main__':
    assert outer((2, 3), (1, 2)) == HONEST and cross(HONEST) == (12, 12) and cross(LIAR) == (10, 16)
    assert sum(map(sum, HONEST)) == sum(map(sum, LIAR)) == 15
    # one bean moved: between saucers of one row or column it always shows; on a diagonal it hides only if the giver has one bean more
    for t in {outer(u, v) for u in product(range(1, 5), repeat=2) for v in product(range(1, 5), repeat=2)}:
        flat = (*t[0], *t[1])
        for a, b in product(range(4), repeat=2):
            if a != b:
                new = list(flat)
                new[a] -= 1
                new[b] += 1
                hides = new[0] * new[3] == new[1] * new[2]
                assert hides == (a + b == 3 and flat[a] == flat[b] + 1)
    assert outer((1, 1), (2, 1)) == ((2, 1), (2, 1)) and outer((1, 2), (1, 1)) == ((1, 1), (2, 2))
    # four dice
    assert DICE == 86 and 6 ** 4 == 1296 and round(1296 / 86) == 15 and round(60 * DICE / 1296) == 4
    both = sum(1 for p, q, r, s in product(range(1, 7), repeat=4) if p * s == q * r and (p, q) == (r, s))
    assert both == 36
    # the targets of the play
    for t, one, two in zip(TARGETS, ONE, TWO, strict=True):
        found = {outer(u, v) for u in product(range(-3, 4), repeat=2) for v in product(range(-3, 4), repeat=2)}
        assert (t in found) == (one is not None) == (cross(t)[0] == cross(t)[1])
        assert outer(*one) == t if one else plus(outer(*two[0]), outer(*two[1])) == t
    # the lids
    for m, n in LIDS:
        every = rings(m, n)
        assert len(every) == math.gcd(m, n) and all(len(r) == math.lcm(m, n) for r in every)
    assert [(m * n, math.lcm(m, n), math.gcd(m, n)) for m, n in LIDS] == [(12, 12, 1), (24, 12, 2), (30, 30, 1), (36, 6, 6), (18, 6, 3)]
    assert all((i + j) % 2 == 0 for i, j in WALK) and len(WALK) == 12 == len(SECOND) and not set(WALK) & set(SECOND)
    # the pictures
    assert RANKS == (1, 2, 2, 2, 6)
    for t, strips in zip(PICTURES, STRIPS, strict=False):
        total = ((0,) * 6,) * 6
        for u, v in strips:
            total = plus(total, outer(u, v))
        assert total == t and len(strips) == rank(t)
    assert 6 * 6 == 36 and 6 + 6 == 12 and 100 * 100 == 10000 and 2 * (100 + 100) == 400
    # puzzles
    assert 24 * 3 / 2 == 36
    assert 6 * 6 == 9 * 4 and all(0 * k == 5 * 0 for k in range(9))
    nine = ((1, 2, 3), (4, 5, 6), (7, 8, 9))
    assert plus(outer((1, 1, 1), (1, 2, 3)), outer((0, 1, 2), (3, 3, 3))) == nine and 1 * 5 != 2 * 4
    assert 10 * 10 == 100 and 10 + 10 - 1 == 19
    assert math.lcm(4, 6, 10) == 60 and 4 * 6 * 10 == 240
    tie = outer((5, 5), (1, -1))                    # columns are multiples of the arrow (5, 5), the gauge is x - y
    assert tie == ((5, -5), (5, -5)) and tie[0][0] + tie[1][1] == 0
    assert all(sum(a * b for a, b in zip(line, col, strict=True)) == 0 for line in tie for col in zip(*tie, strict=True))
    assert 3 + 3 == 6 and 3 * 3 + 1 * 1 == 10 and abs((3 + 1j) * (3 - 1j) - 10) < 1e-12
    assert (2 * 4, 3 * 1, (2 + 3) * (4 + 1)) == (8, 3, 25) and 800 + 10 * (25 - 8 - 3) + 3 == 23 * 41 == 943
    print('ok')
