"""The sets of G1 8.3: the ant and the sheets, sieves on three stones, a house with three rooms and one machine."""
from fractions import Fraction as F
from itertools import combinations, product

ANT = [F(1, 2**n) for n in range(40)]  # the place of the tired ant after n seconds, the sugar is at 0
STONES = ('a', 'b', 'c')
SHEETS = [frozenset(s) for k in range(4) for s in combinations(STONES, k)]  # the eight sets of three stones
ROOMS = [frozenset(), frozenset('a'), frozenset('ab'), frozenset('abc')]  # the open sets of the house
JUMPER = [F(1) if n % 2 == 0 else F(1, 2 ** ((n + 1) // 2)) for n in range(40)]  # the forgetful ant


def is_filter(kept, full=frozenset(STONES)):
    return (full in kept and frozenset() not in kept and all(a & b in kept for a in kept for b in kept)
            and all(b in kept for a in kept for b in SHEETS if b >= a))


def built(*base):
    """All sheets that contain a set of the base."""
    return frozenset(s for s in SHEETS if any(s >= b for b in base))


def filters():
    return [frozenset(k) for bits in product((0, 1), repeat=8) if is_filter(k := {s for s, b in zip(SHEETS, bits, strict=True) if b})]


def neighbourhoods(p):
    return built(*[u for u in ROOMS if p in u])


def limits(kept):
    return {p for p in STONES if neighbourhoods(p) <= kept}


def clusters(kept):
    return {p for p in STONES if all(n & a for n in neighbourhoods(p) for a in kept)}


def stays(inside, walk):
    """In the end for good: the last thirty places are all in the set."""
    return all(inside(x) for x in walk[-30:])


if __name__ == '__main__':
    # the sheets that Victor holds over the walk of the ant
    assert stays(lambda x: 0 <= x <= 1, ANT) and stays(lambda x: abs(x) < F(1, 10), ANT) and stays(lambda x: 0 < x < F(1, 10), ANT)
    assert not stays(lambda x: x == 0, ANT) and not stays(lambda x: x > F(1, 4), ANT)
    even = set(ANT[::2])
    assert not stays(lambda x: x in even, ANT) and not stays(lambda x: x not in even, ANT)
    # there are seven sieves on three stones, and "two stones or more" is not one of them
    assert len(filters()) == 7 and all(k == built(*[min(k, key=len)]) for k in filters())
    big = {s for s in SHEETS if len(s) >= 2}
    assert not is_filter(big) and frozenset('ab') & frozenset('bc') == {'b'}
    assert is_filter(built(frozenset('ab'))) and len(built(frozenset('ab'))) == 2
    assert not is_filter(built(frozenset('a'), frozenset('b')))
    # with the empty sheet everything is kept
    assert built(frozenset()) == frozenset(SHEETS)
    # the house: open sets, and where three sieves go
    assert all(u | v in ROOMS and u & v in ROOMS for u in ROOMS for v in ROOMS)
    assert [len(neighbourhoods(p)) for p in STONES] == [4, 2, 1]
    assert limits(built(frozenset('a'))) == {'a', 'b', 'c'} and limits(built(frozenset('b'))) == {'b', 'c'} and limits(built(frozenset('abc'))) == {'c'}
    # cluster points are the limits of the finer sieves, checked for each sieve on the house
    for k in filters():
        assert clusters(k) == set().union(*(limits(g) for g in filters() if g >= k))
    assert clusters(built(frozenset('abc'))) == {'a', 'b', 'c'}
    # the forgetful ant: each kept sheet has the 1 and comes near 0
    assert JUMPER[-2] == 1 and JUMPER[-1] < F(1, 10**6)
    # the machine 1/x: all inputs beyond 10 give results in the ring of radius 1/10
    assert all(0 < F(1, x) < F(1, 10) for x in range(11, 500))
    print('ok')
