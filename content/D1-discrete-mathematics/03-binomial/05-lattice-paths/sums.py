"""The numbers of tale 3.5."""
from fractions import Fraction
from itertools import combinations
from math import comb

READING = 'RRLRLLRLRR'


def ways(yes, no):
    """All orders of the votes: R for a yes, L for a no."""
    n = yes + no
    return [''.join('L' if i in c else 'R' for i in range(n)) for c in combinations(range(n), no)]


def leads(way):
    out = [0]
    for hop in way:
        out.append(out[-1] + (1 if hop == 'R' else -1))
    return out


def ahead(way):
    return min(leads(way)[1:]) > 0


def fold(way):
    """Swap left and right up to the first tie."""
    t = leads(way).index(0, 1)
    return ''.join('RL'[h == 'R'] for h in way[:t]) + way[t:]


def never(yes, no):
    return [w for w in ways(yes, no) if min(leads(w)) >= 0]


GROUPS = {'no': [w for w in ways(3, 2) if w[0] == 'L'], 'tie': [w for w in ways(3, 2) if w[0] == 'R' and not ahead(w)],
          'good': [w for w in ways(3, 2) if ahead(w)]}
FIVE = never(3, 3)
FOUR_ONE = ways(4, 1)

if __name__ == '__main__':
    assert {k: len(v) for k, v in GROUPS.items()} == {'no': 4, 'tie': 4, 'good': 2} and sorted(GROUPS['good']) == ['RRLRL', 'RRRLL']
    assert sorted(map(fold, GROUPS['tie'])) == GROUPS['no']
    assert leads(READING) == [0, 1, 2, 1, 2, 1, 0, 1, 0, 1, 2] and fold(READING) == 'LLRLRRRLRR' and READING in ways(6, 4)
    for a in range(1, 8):
        for b in range(a):
            w = ways(a, b)
            good, first, tie = [x for x in w if ahead(x)], [x for x in w if x[0] == 'L'], [x for x in w if x[0] == 'R' and not ahead(x)]
            assert sorted(map(fold, tie)) == sorted(first) and all(fold(fold(x)) == x for x in tie)
            assert Fraction(len(good), len(w)) == Fraction(a - b, a + b) and Fraction(len(first), len(w)) == Fraction(b, a + b)
        for b in range(a + 1):
            assert len(never(a, b)) == sum(map(ahead, ways(a + 1, b))) == Fraction(a - b + 1, a + 1) * comb(a + b, b)
            assert len(never(a, b)) == comb(a + b, b) - (comb(a + b, b - 1) if b else 0)
    assert [ahead(w) for w in FOUR_ONE] == [False, False, True, True, True] and Fraction(4 - 1, 4 + 1) == Fraction(3, 5)
    assert [n for n, lead in enumerate(leads(READING)) if n and lead == 0] == [6, 8]
    assert len(ways(6, 4)) == 210 and comb(9, 3) == 84 and sum(map(ahead, ways(6, 4))) == 42 == 210 - 84 - 84
    assert len(never(6, 4)) == 90 and Fraction(90, 210) == Fraction(3, 7)
    assert [len(never(n, n)) for n in range(1, 6)] == [1, 2, 5, 14, 42] and [comb(2 * n, n) for n in range(1, 6)] == [2, 6, 20, 70, 252]
    assert sorted(FIVE) == ['RLRLRL', 'RLRRLL', 'RRLLRL', 'RRLRLL', 'RRRLLL'] and comb(7, 3) == 35
    assert all(len(never(n, n)) == comb(2 * n, n) // (n + 1) for n in range(1, 8))
    print('ok')
