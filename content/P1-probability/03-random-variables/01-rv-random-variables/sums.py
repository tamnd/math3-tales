"""The numbers of P1 3.1: eight stories at the noon ferry, and the rules that turn them into numbers."""
from fractions import Fraction
from itertools import product

NAMES = ('W', 'P', 'G')  # washerwoman, piano tuner, woman with the two geese
FEET = {'W': 2, 'P': 2, 'G': 6}  # the woman with the geese has two feet, and her geese have four
STORIES = [(), ('W',), ('P',), ('G',), ('W', 'P'), ('W', 'G'), ('P', 'G'), ('W', 'P', 'G')]
EIGHTH = Fraction(1, 8)


def heads(story):
    return len(story)


def feet(story):
    return sum(FEET[who] for who in story)


def chance(test):
    return EIGHTH * sum(1 for story in STORIES if test(story))


def flag(story):
    """1 if the flag is up, 0 if it is down."""
    return heads(story) % 2


if __name__ == '__main__':
    assert {frozenset(s) for s in STORIES} == {frozenset(n for n, on in zip(NAMES, row, strict=False) if on) for row in product((0, 1), repeat=3)}
    assert [heads(s) for s in STORIES] == [0, 1, 1, 1, 2, 2, 2, 3]
    assert [feet(s) for s in STORIES] == [0, 2, 2, 6, 4, 8, 8, 10]
    assert [chance(lambda s, k=k: heads(s) == k) for k in range(4)] == [EIGHTH, 3 * EIGHTH, 3 * EIGHTH, EIGHTH]
    assert chance(lambda s: heads(s) <= 1) == Fraction(1, 2) and chance(lambda s: heads(s) >= 1) == Fraction(7, 8)
    assert chance(lambda s: feet(s) <= 4) == Fraction(1, 2) and chance(lambda s: feet(s) > 6) == Fraction(3, 8)
    # the same through the product of three halves
    half = Fraction(1, 2)
    assert sum(half**3 for row in product((0, 1), repeat=3) if sum(row) == 2) == Fraction(3, 8)
    # exactly 2 is "at most 2" without "at most 1"
    assert {s for s in STORIES if heads(s) == 2} == {s for s in STORIES if heads(s) <= 2} - {s for s in STORIES if heads(s) <= 1}
    # with the flag alone one can speak of four bags, and "at most one" is none of them
    up, down = {s for s in STORIES if flag(s)}, {s for s in STORIES if not flag(s)}
    bags = [set(), up, down, up | down]
    assert {s for s in STORIES if heads(s) <= 1} not in bags and len(up) == len(down) == 4
    assert all({s for s in STORIES if flag(s) <= x} in bags for x in (-1, 0, .5, 1, 2))
    assert {heads(s) for s in down} == {0, 2} and {heads(s) for s in up} == {1, 3}
    # the larger of noon and evening is at most x when both are
    assert all((max(a, b) <= x) == (a <= x and b <= x) for a in range(4) for b in range(4) for x in range(4))
    # the difference of two counts of Think about it, question 3: tuner and washerwoman with 1 or 0
    assert chance(lambda s: ('W' in s) == ('P' in s)) == half
    print('ok')
