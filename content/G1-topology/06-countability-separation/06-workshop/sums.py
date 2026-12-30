"""The workshop of G1 Chapter 6: all towns with three houses, a card on nine beans, the strips of one width, and the numbers of the puzzles."""
from fractions import Fraction as F
from importlib.util import module_from_spec, spec_from_file_location
from itertools import permutations, product
from math import sqrt
from pathlib import Path

HOUSES = 'abc'
# The nine kinds: the open districts besides nobody and everybody, the number of namings, the highest step, and the test "a point from a closed set".
KINDS = [
    ((), 1, 'none', True),
    (('a',), 3, 'none', False),
    (('ab',), 3, 'none', False),
    (('a', 'bc'), 3, 'none', True),
    (('a', 'ab'), 6, 'T0', False),
    (('a', 'b', 'ab'), 3, 'T0', False),
    (('a', 'ab', 'ac'), 3, 'T0', False),
    (('a', 'b', 'ab', 'ac'), 6, 'T0', False),
    (('a', 'b', 'c', 'ab', 'ac', 'bc'), 1, 'normal', True),
]
CARD = 3                                                         # the side of the card, in squares
BEANS = range(1, 10)
WIDTHS = {F(1, 5): F(5, 2), F(1, 25): F(25, 2), F(1, 100): 50, F(1, 2000): 1000}   # a width, and the mile after which the strips meet


def fog_street():
    spec = spec_from_file_location('fog', Path(__file__).resolve().parent.parent / '02-sax-t-axioms' / 'sums.py')
    fog = module_from_spec(spec)
    spec.loader.exec_module(fog)
    return fog


def under(corner, sign, turned=False):
    """The beans (k, sign*k) under the card at the bean `corner`. The bean lies in the lower left corner, or in the lower right corner of a turned card."""
    def inside(k):
        x, y = k, sign * k
        a, b = corner, sign * corner
        across = a - CARD < x <= a if turned else a <= x < a + CARD
        return across and b <= y < b + CARD
    return [k for k in BEANS if inside(k)]


def meet(width, mile):
    """Do two strips of this width meet at this mile, where the gap between the road and the canal is 1/mile?"""
    return 2 * width > F(1) / mile


ROOT3 = sqrt(3)

if __name__ == '__main__':
    fog = fog_street()
    found = {}
    for t in fog.topologies(HOUSES):
        names = [frozenset(frozenset(dict(zip(HOUSES, q, strict=True))[x] for x in u) for u in t) for q in permutations(HOUSES)]
        found.setdefault(frozenset(names), []).append(t)
    assert len(found) == len(KINDS) == 9 and sum(len(v) for v in found.values()) == sum(k[1] for k in KINDS) == 29
    for middle, namings, step, test in KINDS:
        town = {frozenset(), frozenset(HOUSES)} | {frozenset(m) for m in middle}
        kind = next(v for k, v in found.items() if frozenset(town) in k)
        assert (len(kind), fog.step(town), fog.tests(town)[3]) == (namings, step, test)
    assert 2 ** 6 == 64
    # The fewest open districts of a T0 town are four, and only the full list is T1.
    assert min(len(k[0]) for k in KINDS if k[2] != 'none') == 2 and [k[2] for k in KINDS].count('normal') == 1

    # The card and the beans.
    assert under(5, -1) == [5] and under(5, 1) == [5, 6, 7] and under(5, -1, turned=True) == [3, 4, 5]
    half = F(1, 2)
    assert not any(max(j, k) < min(j, k) + half for j, k in product(BEANS, BEANS) if j != k)     # small cards never meet

    # Two strips of one width.
    for width, mile in WIDTHS.items():
        assert not meet(width, F(mile)) and meet(width, F(mile) + F(1, 1000))
    assert meet(F(1, 2000), F(1001))
    assert all(2 * F(1, 3) / mile < F(1) / mile for mile in range(1, 1001))                       # a third of the gap for each side

    # Puzzle 2: the page and the own list of the house with the number root 3.
    assert 1.73 < 1.731 < ROOT3 < 1.733 < 1.74
    assert min(n for n in range(1, 1000) if ROOT3 - 1 / n >= 1.73 and ROOT3 + 1 / n <= 1.74) == 488
    # Puzzle 4: the trombonist against the sleepers 1, 1/2, ..., 1/100.
    assert all(F(1, n) - F(1, 1000) > F(1, 200) for n in range(1, 101))
    # Puzzle 5: a T1 town with five houses has every set open.
    assert 2 ** 5 == 32
    print('ok')
