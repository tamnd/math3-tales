"""The towns of G1 1.1: every list of districts on up to four houses is tried. A district is a frozenset of houses."""
from fractions import Fraction as F
from itertools import chain, combinations

HOUSES = 'ABCD'


def subsets(xs):
    xs = sorted(xs)
    return [frozenset(c) for c in chain.from_iterable(combinations(xs, k) for k in range(len(xs) + 1))]


def lawful(points, family):
    """The three laws. For finitely many districts, unions of two are enough."""
    family = set(family)
    return {frozenset(), frozenset(points)} <= family and all(u | v in family and u & v in family for u in family for v in family)


def town(*words):
    """town('', 'AB') is the list with the empty district and {A, B}."""
    return {frozenset(w) for w in words}


def generated(points, family):
    """The smallest lawful list that has the family."""
    family = set(family) | {frozenset(), frozenset(points)}
    while True:
        more = family | {op for u in family for v in family for op in (u | v, u & v)}
        if more == family:
            return family
        family = more


def count(n):
    """The number of lawful lists on n houses. Sets are bit patterns, so n = 4 takes a second."""
    full, size, found = (1 << n) - 1, 1 << n, 0
    for family in range(1 << size):
        if not (family & 1 and family >> full & 1):
            continue
        members = [s for s in range(size) if family >> s & 1]
        found += all(family >> (u | v) & 1 and family >> (u & v) & 1 for u in members for v in members)
    return found


SHOP = town('', 'AB', 'CD', 'ABCD')                       # the town on the rubber map
WISH = town('', 'A', 'B', 'ABCD')                         # Oliver's first list
BETTER = town('', 'AB', 'BC', 'ABCD')                     # his second list
REPAIRED = generated(HOUSES, BETTER)
COUNTS = {1: (4, 1), 2: (16, 4), 3: (256, 29), 4: (65536, 355)}   # houses: (lists, lawful lists)
REST = dict(A=0, B=2, C=5)                                # the map in thumbs: at rest and pulled
PULLED = dict(A=0, B=5, C=8)

if __name__ == '__main__':
    assert lawful(HOUSES, SHOP) and lawful(HOUSES, subsets(HOUSES)) and lawful(HOUSES, town('', 'ABCD'))
    assert len(subsets(HOUSES)) == 16
    assert not lawful(HOUSES, WISH) and frozenset('AB') not in WISH
    assert not lawful(HOUSES, BETTER)
    assert REPAIRED == town('', 'B', 'AB', 'BC', 'ABC', 'ABCD') and len(REPAIRED) == 6
    for n, (lists, good) in COUNTS.items():
        assert 2 ** 2 ** n == lists and count(n) == good

    # B is nearer to A on the map at rest and nearer to C on the pulled map
    assert abs(REST['B'] - REST['A']) == 2 and abs(REST['C'] - REST['B']) == 3
    assert abs(PULLED['B'] - PULLED['A']) == 5 and abs(PULLED['C'] - PULLED['B']) == 3

    # two houses, 0 with no district without 1
    lawful2 = [set(f) for f in chain.from_iterable(combinations(subsets('01'), k) for k in range(5)) if lawful('01', f)]
    assert len(lawful2) == 4 and town('', '1', '01') in lawful2 and town('', '0', '01') in lawful2

    # a ruler on finitely many houses: half of the smallest distance gives each house a district for itself, so 354 lists have no ruler
    assert COUNTS[4][1] - 1 == 354

    # the lamps at the post 0: lamp n lights from -1/n to 1/n, ends not included. The place 0.01 is dark under lamp 100
    lit = lambda n, x: -F(1, n) < x < F(1, n)
    assert lit(99, F(1, 100)) and not lit(100, F(1, 100)) and all(lit(n, 0) for n in range(1, 1000))

    # rooms on the line
    assert 0 < F(8, 10) < F(9, 10) < F(95, 100) < 1 and 0 < F(98, 100) < F(99, 100) < F(995, 1000) < 1

    # the street without end: a district is known by the houses that it leaves out. Union and overlap leave out finitely many
    u, v = {3, 5}, {1}
    assert u | v == {1, 3, 5} and u & v == set()

    # the questions
    assert generated('ABC', town('AB', 'AC')) == town('', 'A', 'AB', 'AC', 'ABC')
    print('the towns of 1.1 obey the laws')
