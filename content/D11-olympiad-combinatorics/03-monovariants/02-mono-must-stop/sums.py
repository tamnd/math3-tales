"""The numbers of D11 3.2: seven marbles in two bowls, and the pushing pairs inside the bowls."""
from fractions import Fraction
from functools import cache
from itertools import combinations, product

NAMES = 'ABCDEFG'
PAIRS = 'AB AC AE BC BE CD CE CG DF EF FG'.split()
LEFT = 'ABCE'    # the other three lie in the right bowl
MOVES = 'FCECB'


def pushers(left, m, pairs=PAIRS):
    """How many marbles push m in its own bowl, and how many in the other one."""
    own = other = 0
    for p in pairs:
        if m in p:
            friend = p.replace(m, '')
            if (friend in left) == (m in left):
                own += 1
            else:
                other += 1
    return own, other


def restless(left, names=NAMES, pairs=PAIRS):
    return [m for m in names if pushers(left, m, pairs)[0] > pushers(left, m, pairs)[1]]


def inside(left, pairs=PAIRS):
    return [p for p in pairs if (p[0] in left) == (p[1] in left)]


def hop(left, m):
    return ''.join(sorted(set(left) ^ {m}))


RUN = [LEFT]
for _m in MOVES:
    RUN.append(hop(RUN[-1], _m))
INSIDE = [len(inside(b)) for b in RUN]
RESTLESS = [len(restless(b)) for b in RUN]
PUSHED = [pushers(b, m) for b, m in zip(RUN, MOVES, strict=False)]
BISCUIT = [Fraction(1, 2 ** n) for n in range(7)]


if __name__ == '__main__':
    assert all(m in restless(b) for b, m in zip(RUN, MOVES, strict=False))
    assert PUSHED == [(2, 1), (3, 2), (3, 1), (3, 2), (2, 1)]
    assert INSIDE == [8, 7, 6, 4, 3, 2] and RESTLESS == [5, 4, 3, 1, 2, 0]
    assert restless(LEFT) == list('ABCEF') and RUN[-1] == 'ACF' and inside(RUN[-1]) == ['AC', 'BE']
    assert len(PAIRS) == 11 and len(PAIRS) - INSIDE[-1] == 9

    def check(names, pairs):
        """Each start and each order of moves: the number falls by own - other, and at the end at least half of the pairs lie across."""
        @cache
        def longest(left):
            loud = restless(left, names, pairs)
            if not loud:
                assert 2 * len(inside(left, pairs)) <= len(pairs)
                return 0
            best = 0
            for m in loud:
                new = hop(left, m)
                own, other = pushers(left, m, pairs)
                assert len(inside(new, pairs)) == len(inside(left, pairs)) - (own - other)
                best = max(best, 1 + longest(new))
            assert best <= len(inside(left, pairs))
            return best
        for choice in product((0, 1), repeat=len(names)):
            longest(''.join(m for m, c in zip(names, choice, strict=True) if c))

    check(NAMES, PAIRS)
    all_pairs = [a + b for a, b in combinations('ABCD', 2)]
    for choice in product((0, 1), repeat=6):
        check('ABCD', [p for p, c in zip(all_pairs, choice, strict=True) if c])
    # another order from the same start ends with three pairs inside, and among all 128 ways the rest has 2, 3 or 4
    b = LEFT
    for m in 'ABF':
        assert m in restless(b)
        b = hop(b, m)
    assert not restless(b) and len(inside(b)) == 3
    every = [''.join(m for m, c in zip(NAMES, choice, strict=True) if c) for choice in product((0, 1), repeat=7)]
    assert {len(inside(w)) for w in every if not restless(w)} == {2, 3, 4} and min(len(inside(w)) for w in every) == 2
    # the fourth hop: C leaves D, E, G and comes to A, B
    assert set(inside(RUN[3])) - set(inside(RUN[4])) == {'CD', 'CE', 'CG'} and set(inside(RUN[4])) - set(inside(RUN[3])) == {'AC', 'BC'}
    # a wide gate: two marbles that push each other move together, and the number never falls
    left = 'AB'
    for _ in range(10):
        together = restless(left, 'AB', ['AB'])
        assert together == ['A', 'B'] and len(inside(left, ['AB'])) == 1
        for m in together:
            left = hop(left, m)
    # the biscuit: it always falls and it is never 0
    assert all(b > c > 0 for b, c in zip(BISCUIT, BISCUIT[1:], strict=False)) and BISCUIT[6] == Fraction(1, 64)
    assert sum(BISCUIT[1:]) < 1
    # the answer to question 2: a triangle of marbles cannot have all its pairs across
    assert min(len(inside(''.join(c), ['AB', 'AC', 'BC'])) for n in range(4) for c in combinations('ABC', n)) == 1
