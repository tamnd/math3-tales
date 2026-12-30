"""The two clocks of G1 6.4: stamps of slots, the notes of the representatives, one book for pairs, and products of small spaces."""
from fractions import Fraction as F
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations, product
from pathlib import Path

MOMENT = 3                                                       # the letter comes three hours after noon
OTHERS = (F(5, 2), F(29, 10), F(3), F(31, 10), F(7, 2))             # other moments, tested against its stamp


def in_stamp(x, moment, size=1):
    """Do the two clocks at this moment lie in the stamp [x, x+size) x [-x, -x+size)?"""
    return x <= moment < x + size, -x <= -moment < -x + size


# Two divisions of the moments, four representatives, and what each division notes about them.
GROUPS = {'A': (F(0), F(1)), 'B': (F(1, 2), F(3, 2))}            # each group is a closed interval of moments
SIZE = F(1, 10)
QS = ((F(3, 10), F(-2, 10)), (F(8, 10), F(-7, 10)), (F(13, 10), F(-12, 10)), (F(23, 10), F(-22, 10)))


def side(name, x):
    """The size of the stamp of the moment x in the fence of a division: half the way to the other group, but at most SIZE."""
    a, b = GROUPS[name]
    gap = min(x - a, b - x) if a <= x <= b else min(abs(x - a), abs(x - b))
    return min(SIZE, gap / 2) if gap else SIZE


def noted(name, q, steps=400):
    """Does the representative q lie in the district of the group, the union of the stamps of its moments?"""
    a, b = GROUPS[name]
    moments = [a + (b - a) * k / steps for k in range(steps + 1)]
    return any(x <= q[0] < x + side(name, x) and -x <= q[1] < -x + side(name, x) for x in moments)


NOTES = {name: [noted(name, q) for q in QS] for name in GROUPS}


def turn(m, n):
    """The number of the pair (page m, page n) on one list: diagonal by diagonal."""
    return (m + n - 2) * (m + n - 1) // 2 + n


def times(first, second, p, q):
    """The product topology of two finite spaces with p and q points: all unions of stamps."""
    points = list(product(range(p), range(q)))
    stamps = [frozenset(product(u, v)) for u in first for v in second]
    seen = {frozenset(), frozenset(points)}
    for s in stamps:
        seen |= {a | s for a in seen}
    return seen


def fog_street():
    """The sums of tale 6.2, with all topologies on a few points and the step of each."""
    spec = spec_from_file_location('fog', Path(__file__).resolve().parent.parent / '02-sax-t-axioms' / 'sums.py')
    fog = module_from_spec(spec)
    spec.loader.exec_module(fog)
    return fog


if __name__ == '__main__':
    fog = fog_street()
    step, topologies = fog.step, fog.topologies
    # The stamp of a moment holds this moment and no other.
    assert [all(in_stamp(MOMENT, m)) for m in OTHERS] == [False, False, True, False, False]
    assert [in_stamp(MOMENT, m) for m in OTHERS] == [(False, True), (False, True), (True, True), (True, False), (True, False)]
    assert not any(all(in_stamp(F(a, 7), F(b, 7))) for a in range(-30, 30) for b in range(-30, 30) if a != b)
    # The fences of the two divisions hold: stamps of the group and stamps of the rest never meet.
    for name, (a, b) in GROUPS.items():
        grid = [F(k, 40) for k in range(-40, 101)]
        for x, y in product(grid, grid):
            if (a <= x <= b) and not (a <= y <= b):
                r, s = side(name, x), side(name, y)
                assert max(x, y) >= min(x + r, y + s) or max(-x, -y) >= min(-x + r, -y + s)
    assert NOTES == {'A': [True, True, False, False], 'B': [False, True, True, False]}
    # The square around the first representative: the moment 0.25 is in A and not in B, and its stamps in both fences hold q.
    x = F(1, 4)
    assert all(x <= QS[0][0] < x + side(n, x) and -x <= QS[0][1] < -x + side(n, x) for n in 'AB')
    # One list for all pairs of pages.
    first = sorted(turn(m, n) for m in range(1, 41) for n in range(1, 41) if m + n <= 41)
    assert first == list(range(1, len(first) + 1)) and [turn(1, 1), turn(2, 1), turn(1, 2), turn(3, 1)] == [1, 2, 3, 4] and turn(3, 2) == 8
    # Products of all spaces with two points: T0 holds for the product exactly when it holds for both, and so does the full list.
    two = list(topologies(range(2)))
    for s, t in product(two, two):
        a, b, c = step(s), step(t), step(times(s, t, 2, 2))
        assert (c != 'none') == (a != 'none' and b != 'none') and (c == 'normal') == (a == b == 'normal')
    # There are more groups than members: no list of groups, one for each member, holds the group of those who are not in their own group.
    groups = [frozenset(c) for k in range(4) for c in combinations(range(3), k)]
    assert all(frozenset(i for i in range(3) if i not in g[i]) not in g for g in product(groups, repeat=3))
    # Infinite products, subspaces and the general lemma are prop:sax-products, thm:sax-jones, prop:sax-sorgenfrey-plane and prop:sax-moore-plane.
    print('ok')
