"""The town of the birthday, its neighbourhoods and the walks of G1 1.3."""
from fractions import Fraction
from itertools import chain, combinations
from math import isqrt


def subsets(xs):
    xs = sorted(xs)
    return [frozenset(c) for c in chain.from_iterable(combinations(xs, k) for k in range(len(xs) + 1))]


def is_neighbourhood(opens, n, x):
    return any(x in u and u <= n for u in opens)


def topologies(points):
    """All lists on these points that obey the three laws."""
    full = frozenset(points)
    inner = [s for s in subsets(points) if s and s != full]
    for some in chain.from_iterable(combinations(inner, k) for k in range(len(inner) + 1)):
        opens = {frozenset(), full, *some}
        if all(a | b in opens and a & b in opens for a in opens for b in opens):
            yield opens


def limits(points, opens, again):
    """All limits of a walk that visits the houses of `again` for ever, and each other house only finitely often."""
    return {x for x in points if all(set(again) <= u for u in opens if x in u)}


HOUSES = ['library', 'bakery', 'post', 'henry'] + [f'house {i}' for i in range(5, 13)]
SMALL = frozenset(('library', 'bakery'))
TOWN = [frozenset(), SMALL, frozenset(HOUSES)]                                        # three districts for twelve houses
SETS = {'library bakery': True, 'library bakery post': True, 'library post': False, 'bakery post': False}
KEYS = [frozenset(), frozenset('1'), frozenset('01')]                                 # the town with the trumpeter
WALK = [Fraction(1, n) for n in range(1, 200)]                                        # 1, 1/2, 1/3 and so on
BACK = [Fraction(1) if n % 2 else Fraction(1, n // 2 + 1) for n in range(1, 200)]     # again and again back to 1
LEAVES = (2, 3, 8)                                                                    # a district round house 5 leaves out these


if __name__ == '__main__':
    assert len(HOUSES) == 12
    for words, answer in SETS.items():
        assert is_neighbourhood(TOWN, frozenset(words.split()), 'library') == answer, words
    assert is_neighbourhood(TOWN, frozenset(HOUSES), 'library')
    assert frozenset(('library', 'bakery', 'post')) not in TOWN
    # a set round Henry's house: only the whole town is a neighbourhood of it, and of each of the other nine
    for x in HOUSES[2:]:
        assert [n for n in subsets(HOUSES) if is_neighbourhood(TOWN, n, x)] == [frozenset(HOUSES)]
    # all lists on three points: open means neighbourhood of each point, the four rules, and the neighbourhoods give the list back
    count, systems = 0, set()
    for opens in topologies('ABC'):
        count += 1
        near = {x: [n for n in subsets('ABC') if is_neighbourhood(opens, n, x)] for x in 'ABC'}
        for m in subsets('ABC'):
            assert (m in opens) == all(m in near[x] for x in m)
        for x in 'ABC':
            assert frozenset('ABC') in near[x] and all(x in n for n in near[x])
            assert all(m in near[x] for n in near[x] for m in subsets('ABC') if n <= m)
            assert all(n & m in near[x] for n in near[x] for m in near[x])
            assert all(any(m <= n and all(m in near[y] for y in m) for m in near[x]) for n in near[x])
        systems.add(tuple(frozenset(near[x]) for x in 'ABC'))
    assert count == len(systems) == 29
    # walks on the road
    assert next(n for n, x in enumerate(WALK, 1) if x < Fraction(1, 100)) == 101
    assert BACK[:6] == [1, Fraction(1, 2), 1, Fraction(1, 3), 1, Fraction(1, 4)]
    root = [Fraction(isqrt(2 * 100 ** k), 10 ** k) for k in range(12)]
    assert [float(r) for r in root[:4]] == [1, 1.4, 1.41, 1.414]
    assert all(r * r < 2 < (r + Fraction(1, 10 ** k)) ** 2 for k, r in enumerate(root))
    # walks in small towns
    assert limits('01', KEYS, '1') == {'0', '1'} and limits('01', KEYS, '0') == {'0'} and limits('01', KEYS, '01') == {'0'}
    for k in (1, 2, 3):
        points = 'ABC'[:k]
        for again in subsets(points)[1:]:
            assert limits(points, [frozenset(), frozenset(points)], again) == set(points)
            assert limits(points, subsets(points), again) == (set(again) if len(again) == 1 else set())
    # a closed set keeps the limits of its walks: all lists on three points
    for opens in topologies('ABC'):
        for u in opens:
            shut = frozenset('ABC') - u
            assert all(limits('ABC', opens, a) <= shut for a in subsets(shut)[1:])
    # the street without end: from step 9 on the walk 1, 2, 3 is in the district that leaves out 2, 3 and 8
    walk = range(1, 1000)
    assert 5 not in LEAVES and max(i for i, h in enumerate(walk, 1) if h in LEAVES) == 8
    # 1, 2, 1, 3, 1, 4: the district that leaves out 1 is left again and again, so only house 1 is a limit
    zigzag = [1 if i % 2 else i // 2 + 1 for i in range(1, 1000)]
    assert zigzag[:6] == [1, 2, 1, 3, 1, 4] and zigzag[-2:].count(1) == 1
    # two registers become one: a, b, a, b and so on
    a, b = [3 * i for i in range(50)], [3 * i + 1 for i in range(50)]
    merged = [x for pair in zip(a, b, strict=True) for x in pair]
    assert set(merged) == set(a) | set(b)
    # Cocountable topology: handbook, proposition prop:tsp-cocountable-sequences. The numbers from 0 to 1 are uncountable (Cantor).
    print('the walks of 1.3 arrive where the tale says')
