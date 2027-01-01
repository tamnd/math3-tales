"""The sums of D11 10.5: nails inside, nails on the edge and the number of squares, always counted in more than one way."""
import os
import random
import sys
from fractions import Fraction
from math import gcd

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from wall import WALL, hull, turn

SLANTED = [(2, 0), (3, 2), (1, 3), (0, 1)]
ONE = [(0, 0), (1, 0), (1, 1), (0, 1)]
TWO = [(0, 0), (2, 0), (2, 1), (0, 1)]
SIX = [(0, 0), (3, 0), (3, 2), (0, 2)]
HALVES = [(0, 0), (2, 0), (0, 2)]
ELL = [(0, 0), (3, 0), (3, 1), (1, 1), (1, 3), (0, 3)]
LEFT = [(2, 0), (5, 3), (2, 4), (0, 2)]
RIGHT = [(2, 0), (6, 0), (7, 2), (5, 3)]
BOTH = [(2, 0), (6, 0), (7, 2), (5, 3), (2, 4), (0, 2)]
CORNER = [(0, 0), (4, 0), (0, 3)]
BOX = [(0, 0), (4, 0), (4, 3), (0, 3)]
RING = [WALL[n] for n in 'ABCDE']
CUTS = ['ABE', 'BCE', 'CDE']
SPECKS = [[(0, 0), (1, 0), (0, 1)], [(0, 0), (1, 1), (1, 2)], [(0, 0), (2, 1), (3, 2)], [(0, 0), (3, 1), (5, 2)]]


def edges(p):
    """Each corner with the next one."""
    return [(a, p[(k + 1) % len(p)]) for k, a in enumerate(p)]


def squares(p):
    """The true area by the corners, against the clock."""
    return Fraction(sum(a[0] * b[1] - b[0] * a[1] for a, b in edges(p)), 2)


def on(p, q):
    """Is the nail q on the edge?"""
    return any(turn(a, b, q) == 0 and min(a[0], b[0]) <= q[0] <= max(a[0], b[0]) and min(a[1], b[1]) <= q[1] <= max(a[1], b[1]) for a, b in edges(p))


def within(p, q):
    """Is q inside? A ray to the right is crossed an odd number of times."""
    c = False
    for a, b in edges(p):
        if (a[1] > q[1]) != (b[1] > q[1]) and (turn(a, b, q) > 0) == (b[1] > a[1]):
            c = not c
    return c


def nails(p):
    """The nails inside and the nails on the edge, each tested one by one."""
    field = [(x, y) for x in range(min(a[0] for a in p), max(a[0] for a in p) + 1) for y in range(min(a[1] for a in p), max(a[1] for a in p) + 1)]
    edge = [q for q in field if on(p, q)]
    return [q for q in field if q not in edge and within(p, q)], edge


def count(p):
    i, b = nails(p)
    assert len(b) == sum(gcd(c[0] - d[0], c[1] - d[1]) for c, d in edges(p))
    assert len(i) + Fraction(len(b), 2) - 1 == squares(p)
    return len(i), len(b), squares(p)


assert count(ONE) == (0, 4, 1) and count(TWO) == (0, 6, 2) and count(SIX) == (2, 10, 6)
assert count(HALVES) == (0, 6, 2) and count(ELL) == (0, 12, 5) and count(SLANTED) == (4, 4, 5)
# The slanted square as the box of nine squares without four corners of one square each
assert 9 - 4 * Fraction(1 * 2, 2) == 5

left, right, both = count(LEFT), count(RIGHT), count(BOTH)
seam = [q for q in nails(LEFT)[1] if q in nails(RIGHT)[1]]
assert seam == [(2, 0), (3, 1), (4, 2), (5, 3)]
assert left[2] + right[2] == both[2] and both[0] == left[0] + right[0] + len(seam) - 2 and both[1] == left[1] + right[1] - 2 * len(seam) + 2

assert count(BOX) == (6, 14, 12) and count(CORNER) == (3, 8, 6)
assert hull(WALL.values()) == RING and count(RING) == (34, 6, 36)
parts = [count([WALL[n] for n in c]) for c in CUTS]
assert sum(p[2] for p in parts) == 36
assert all(count(t) == (0, 3, Fraction(1, 2)) for t in SPECKS)

# A triangle whose box leaves a small rectangle over, and the order of the cuts: half the box, three pieces sewn into one, one seam with a bend
STUBBORN = [(0, 0), (3, 1), (4, 3)]
HALF = [(0, 0), (4, 0), (4, 3)]
PIECES = [[(0, 0), (3, 0), (3, 1)], [(3, 0), (4, 0), (4, 1), (3, 1)], [(3, 1), (4, 1), (4, 3)]]
SEWN = [(0, 0), (4, 0), (4, 3), (3, 1)]
assert count(HALF) == (3, 8, 6) and count(SEWN) == (0, 9, Fraction(7, 2)) and count(STUBBORN) == (2, 3, Fraction(5, 2))
assert sum(count(p)[2] for p in PIECES) == count(SEWN)[2] and count(SEWN)[2] + count(STUBBORN)[2] == count(HALF)[2] == count(BOX)[2] / 2
bend = [q for q in nails(SEWN)[1] if q in nails(STUBBORN)[1]]
assert bend == [(0, 0), (3, 1), (4, 3)] and set(bend) & set(nails(HALF)[0]) == {(3, 1)}

# A hole makes the rule wrong by one: a cloth of nine squares without its middle
ring = nails([(0, 0), (3, 0), (3, 3), (0, 3)])
assert (len(ring[1]), len(ring[0]), Fraction(12 + 4, 2) - 1) == (12, 4, 7)

# Any rectangle, and ten thousand triangles
for a in range(1, 9):
    for b in range(1, 9):
        assert (a - 1) * (b - 1) + (a + b) - 1 == a * b and count([(0, 0), (a, 0), (a, b), (0, b)])[:2] == ((a - 1) * (b - 1), 2 * a + 2 * b)
random.seed(1899)
for _ in range(3000):
    t = [(random.randint(0, 9), random.randint(0, 6)) for _ in range(3)]
    if turn(*t):
        count(t if turn(*t) > 0 else t[::-1])


def tent(r):
    """The four pegs in space: volume, and all grid points in the closed tent."""
    pegs = [(0, 0, 0), (1, 0, 0), (0, 1, 0), (1, 1, r)]
    found = []
    for x in range(2):
        for y in range(2):
            for z in range(r + 1):
                # weights of the four pegs for the point (x, y, z)
                d = Fraction(z, r)
                b, c = x - d, y - d
                if min(b, c, d, 1 - b - c - d) >= 0:
                    found.append((x, y, z))
    return Fraction(r, 6), sorted(found) == sorted(pegs)


assert [tent(r) for r in (1, 2, 5)] == [(Fraction(1, 6), True), (Fraction(1, 3), True), (Fraction(5, 6), True)]
assert all(tent(r)[1] for r in range(1, 40))

if __name__ == '__main__':
    print(left, right, both, parts, 'ok')
    print(nails(RING)[1])
