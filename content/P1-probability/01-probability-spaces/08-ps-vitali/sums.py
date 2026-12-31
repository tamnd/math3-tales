"""P1 1.8: a round corridor of length 1, families of nails, and copies of a red pattern."""
from fractions import Fraction as F
from itertools import product
from math import gcd, sqrt

STRETCH, TURN = (.7, .9), .25
NAILS, STEP, RED = 12, 3, (3, 10, 5)                     # the small corridor: twelve nails, turns by a quarter


def copies():
    """The red nails of the small corridor after each of its turns."""
    return [tuple((v + r) % NAILS for v in RED) for r in range(0, NAILS, STEP)]


def turned(a, b, r):
    """The stretch from a to b on the ring after a turn by r, as one or two stretches."""
    a, b = a + r, b + r
    if b <= 1:
        return [(a, b)]
    if a >= 1:
        return [(a - 1, b - 1)]
    return [(a, 1), (0, b - 1)]


def fractions(top):
    """The fractions from 0 up to below 1 in the order of the list."""
    return [F(p, q) for q in range(1, top + 1) for p in range(q) if gcd(p, q) == 1]


# A nail of the family of k*sqrt(2) is written as (k, f) with a fraction f from 0 up to below 1.
def place(nail):
    return (nail[0] * sqrt(2) + float(nail[1])) % 1


def turn(nail, r):
    return nail[0], (nail[1] + r) % 1


if __name__ == '__main__':
    parts = turned(*STRETCH, TURN)
    assert [tuple(round(v, 9) for v in p) for p in parts] == [(.95, 1), (0, .15)]
    assert abs(sum(b - a for a, b in parts) - .2) < 1e-9
    assert copies() == [(3, 10, 5), (6, 1, 8), (9, 4, 11), (0, 7, 2)]
    assert sorted(v for c in copies() for v in c) == list(range(NAILS))
    # any choice of one nail from each family does it, not only this one
    for red in product(*[range(f, NAILS, STEP) for f in range(STEP)]):
        assert sorted((v + r) % NAILS for v in red for r in range(0, NAILS, STEP)) == list(range(NAILS))
    # families
    assert F(5, 6) - F(1, 3) == F(1, 2) and F(1, 3) + F(1, 4) == F(7, 12)
    assert (round(sqrt(2) - 1, 4), round(sqrt(2) - 1 + .25, 4), round(sqrt(2) - 1.25, 4)) == (.4142, .6642, .1642)
    # the two halves of the reason, tried with exact numbers on eleven families
    red = {k: (k, F((7 * k) % 5, 5)) for k in range(-5, 6)}
    some = fractions(12)
    for k, f in product(red, some):
        nail = (k, f)
        way = (f - red[k][1]) % 1                         # from the red nail of the family forward to this one
        assert 0 <= way < 1 and turn(red[k], way) == nail
        hits = [(j, r) for j in red for r in {*some, way} if turn(red[j], r) == nail]
        assert hits == [(k, way)]
    # the box
    assert 1001 * F(1, 1000) > 1 and 11 * F(1, 10) > 1 and 5 * F(1, 4) > 1
    print('ok')
