"""Facts of G1 12.6: the passports, the short road and the endless road, the strings between the chapters.

The passports rest on theorems of the handbook: thm:tych-tychonoff for the big cube, prop:fsp-comparison for the library,
and the chapters 4, 5, 6 and 10 for the rest.
"""
from fractions import Fraction as F
from itertools import chain, combinations

PASSPORTS = {  # One piece, compact, Hausdorff, metrizable.
    'segment': (1, 1, 1, 1), 'open road': (1, 0, 1, 1), 'ring': (1, 1, 1, 1), 'fractions': (0, 0, 1, 1),
    'two points': (1, 1, 0, 0), 'cube': (1, 1, 1, 0), 'library': (1, 0, 1, 1)}
TWO = [frozenset(), frozenset('b'), frozenset('ab')]  # The open sets of the place with the two points a and b.
STRINGS = [(3, 9), (5, 9), (8, 9), (9, 12), (5, 12), (5, 11), (6, 7), (7, 10), (10, 11), (11, 12), (4, 12)]


def stretch(x):
    """From the short road, all x with -1 < x < 1, to the endless road."""
    return x / (1 - abs(x))


def back(y):
    return y / (1 + abs(y))


STEPS = [F(0), F(1, 2), F(9, 10), F(99, 100), F(999, 1000)]
FAR = [stretch(x) for x in STEPS]


def pieces(nodes, edges):
    """The number of pieces of a finite chain of beads."""
    left, n = set(nodes), 0
    while left:
        n, todo = n + 1, [left.pop()]
        while todo:
            a = todo.pop()
            near = {b for e in edges if a in e for b in e} & left
            left -= near
            todo += near
    return n


def without(nodes, edges, p):
    return pieces([a for a in nodes if a != p], [e for e in edges if p not in e])


if __name__ == '__main__':
    whole = frozenset('ab')
    subsets = list(chain.from_iterable(combinations(TWO, r) for r in range(4)))
    assert all(frozenset().union(*s) in TWO for s in subsets) and all(a & b in TWO for a in TWO for b in TWO)
    assert not any(a and b and not a & b and a | b == whole for a in TWO for b in TWO)  # One piece.
    assert not any('a' in u and 'b' in v and not u & v for u in TWO for v in TWO)  # a and b cannot be kept apart.
    assert PASSPORTS['two points'] == (1, 1, 0, 0) and PASSPORTS['segment'] == PASSPORTS['ring']
    assert FAR == [0, 1, 9, 99, 999] and all(back(stretch(x)) == x and back(stretch(-x)) == -x for x in STEPS)
    assert all(stretch(F(k, 50)) < stretch(F(k + 1, 50)) for k in range(-49, 49))
    chain12, ring12 = [(i, i + 1) for i in range(11)], [(i, (i + 1) % 12) for i in range(12)]
    assert {without(range(12), chain12, p) for p in range(1, 11)} == {2} and {without(range(12), ring12, p) for p in range(12)} == {1}
    assert {a for a, b in STRINGS} | {b for a, b in STRINGS} == set(range(3, 13)) and all(a < b for a, b in STRINGS)
    assert {a for a, b in STRINGS if b == 9} == {3, 5, 8}  # Tychonoff needs products, compactness and sieves.
    print('ok')
