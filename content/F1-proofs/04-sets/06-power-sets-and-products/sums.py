"""The eight boxes for three hats of F1 4.6, the pairs, the two coats, and the pair of Kuratowski."""
from itertools import chain, combinations, product

HATS = ('top', 'straw', 'night')
COATS = ('grey', 'red')


def boxes(things):
    """All parts of a set, the small ones first."""
    return [frozenset(c) for c in chain.from_iterable(combinations(things, k) for k in range(len(things) + 1))]


def pair(a, b):
    """The ordered pair made of sets only."""
    return frozenset({frozenset({a}), frozenset({a, b})})


def read(p):
    """Read the first and the second entry of such a pair again."""
    first = next(iter(frozenset.intersection(*p)))
    rest = frozenset.union(*p) - {first}
    return first, next(iter(rest)) if rest else first


if __name__ == '__main__':
    eight = boxes(HATS)
    assert len(eight) == len(set(eight)) == 8 and [sum(len(b) == k for b in eight) for k in range(4)] == [1, 3, 3, 1]
    assert 3 + 3 + 1 == 7 and [len(boxes(range(n))) for n in range(5)] == [1, 2, 4, 8, 16]
    assert 2 ** 10 == 1024 and 2 ** 20 == 1048576 and 2 ** 8 == 256
    # one hat more: each old box, and each old box with the hat
    for n in range(6):
        old = boxes(range(n))
        assert set(boxes(range(n + 1))) == set(old) | {b | {n} for b in old} and not set(old) & {b | {n} for b in old}
    # a box of boxes: no hat is in it, but the box with one hat is
    assert 'top' not in eight and frozenset({'top'}) in eight and frozenset() in eight and frozenset(HATS) in eight
    assert boxes(()) == [frozenset()] and len(boxes(boxes(()))) == 2
    # the cube: each box has three neighbours
    assert sum(len(a ^ b) == 1 for a, b in combinations(eight, 2)) == 12 == 8 * 3 // 2
    # pairs
    assert len(set(product(HATS, HATS))) == 9 and ('straw', 'night') != ('night', 'straw')
    assert all(read(pair(a, b)) == (a, b) for a, b in product(range(5), repeat=2)) and pair(1, 1) == {frozenset({1})}
    assert len({pair(a, b) for a, b in product(range(5), repeat=2)}) == 25
    # hats and coats
    dress = set(product(HATS, COATS))
    assert len(dress) == 6 == 3 * 2 != 3 + 2 and not dress & set(product(COATS, HATS)) and not set(product(HATS, ()))
    # the questions at the end
    assert len(boxes(range(5))) == 32 and len(boxes(boxes((1,)))) == 4
    assert set(product((0, 1), repeat=2)) == {(0, 0), (0, 1), (1, 0), (1, 1)} and len(set(product((0, 1), repeat=3))) == 8
