"""D1 14.3: three colours. Each number of the tale is tested here."""
from itertools import combinations, product

CARDS = list(product((0, 1), repeat=4))  # the 16 place cards with four signs
LISTS = {  # the patterns: at which places two cards differ
    'red': [(1,), (2,), (3,), (4,), (1, 2, 3, 4)],
    'blue': [(3, 4), (2, 4), (2, 3, 4), (1, 3), (1, 3, 4)],
    'purple': [(2, 3), (1, 4), (1, 2), (1, 2, 4), (1, 2, 3)],
}


def pattern(x, y):
    """The places at which two cards differ."""
    return tuple(i + 1 for i in range(4) if x[i] != y[i])


def combine(p, q):
    """The places that stand in just one of two patterns."""
    return tuple(sorted(set(p) ^ set(q)))


def colour(x, y):
    return next(c for c, some in LISTS.items() if pattern(x, y) in some)


def enough(colours):
    """The bound of the split at one guest: 3 for one colour, then colours times (the last number less one), and two more."""
    return 3 if colours == 1 else colours * (enough(colours - 1) - 1) + 2


if __name__ == '__main__':
    assert len(CARDS) == 16 and 16 * 15 // 2 == 120 and sum(len(v) for v in LISTS.values()) == 15
    assert {p for v in LISTS.values() for p in v} == {pattern(CARDS[0], c) for c in CARDS[1:]}
    assert pattern((1, 0, 0, 1), (1, 1, 0, 0)) == (2, 4) and combine((2, 4), (3, 4)) == (2, 3)
    for some in LISTS.values():
        assert len(list(combinations(some, 2))) == 10 and not any(combine(p, q) in some for p, q in combinations(some, 2))
    assert not any(colour(x, y) == colour(y, z) == colour(x, z) for x, y, z in combinations(CARDS, 3))
    for x in CARDS:
        assert all(sum(colour(x, y) == c for y in CARDS if y != x) == 5 for c in LISTS)
    # the split: more than 5 lines of one colour out of 16, and more than 16 out of 65
    assert 3 * 5 < 16 and 4 * 16 < 65
    assert [enough(r) for r in (1, 2, 3, 4)] == [3, 6, 17, 66]
    assert 6 + 15 == 21  # the cell R(3,6) of the table of 14.2
    print('ok')
