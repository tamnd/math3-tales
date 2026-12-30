"""The numbers of G1 8.1: a tired ant, a box of cards, and all topologies on three points."""
from fractions import Fraction as F
from itertools import product

ANT = [F(1, 2**n) for n in range(12)]  # the distance to the sugar after n seconds, in metres
RESTLESS = [F(1) if n % 2 == 0 else F(1, 2 ** ((n + 1) // 2)) for n in range(10)]  # the ant that goes back to her start each time
RINGS = {F(1, 10): 4, F(1, 100): 7, F(1, 1000): 10}  # radius of the ring: the first second in which the tired ant is in it
LIST = [F(1), F(1, 2), F(1, 4), F(1, 8)]  # the first cards of Oliver's list
STAYS = [5, 3, 0, 0, 0, 0]  # a list that goes to the red card 0


def inside(walk, radius):
    return [n for n, x in enumerate(walk) if x < radius]


def topologies(n):
    """All topologies on the points 0 to n - 1. A set is a number whose bits are its points."""
    full, middle = 2**n - 1, range(1, 2**n - 1)
    for bits in product((0, 1), repeat=len(middle)):
        opens = {0, full} | {s for s, b in zip(middle, bits, strict=True) if b}
        if all(a & b in opens and a | b in opens for a in opens for b in opens):
            yield opens


def closure(opens, full, a):
    """The points of which each open neighbourhood meets a."""
    return {p for p in range(full.bit_length()) if all(u & a for u in opens if u >> p & 1)}


def goes(opens, x, p):
    """The list x, x, x, ... converges to p."""
    return all(u >> x & 1 for u in opens if u >> p & 1)


if __name__ == '__main__':
    for radius, first in RINGS.items():
        assert inside(ANT, radius) == list(range(first, 12))
    assert (ANT[4], ANT[7], ANT[10]) == (F(1, 16), F(1, 128), F(1, 1024))
    # the restless ant enters each ring and leaves it again
    assert RESTLESS[:6] == [1, F(1, 2), 1, F(1, 4), 1, F(1, 8)]
    assert inside(RESTLESS, F(1, 10)) == [7, 9] and RESTLESS[8] == 1
    # one crumb from each ring of radius 1/n: from number n on, all crumbs are in the ring of radius 1/n
    assert all(F(1, k) <= F(1, n) for n in range(1, 60) for k in range(n, 60))
    # each finite space is first countable, so lists find each closure. Here constant lists are enough, on all 29 topologies on three points
    count = 0
    for opens in topologies(3):
        count += 1
        for a in range(8):
            assert closure(opens, 7, a) == {p for p in range(3) if any(a >> x & 1 and goes(opens, x, p) for x in range(3))}
    assert count == 29
    # not checked by a program: the cocountable line and the space [0, omega_1]. They are the counterexamples of the handbook, section 8.1
    print('ok')
