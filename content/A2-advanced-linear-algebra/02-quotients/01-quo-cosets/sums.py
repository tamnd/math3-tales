"""The numbers of A2 2.1: places on the floor of the gallery, and the slats that their light reaches."""
from fractions import Fraction as Q
from itertools import product

LIGHT = (2, 1)
BUCKETS = [(1, 1), (3, 2), (5, 3)]
CAT, STOOL, NAIL = (2, 2), (0, 2), (0, 0)
NEAR = [Q(0), Q(3, 5), Q(6, 5)]          # three shadows for the rule "less than one slat apart"
TWO = [(0, 0, 0, 0), (1, 1, 0, 0), (0, 0, 1, 1), (1, 1, 1, 1)]


def slat(p):
    return 2 * p[1] - p[0]


def minus(p, q):
    return tuple(a - b for a, b in zip(p, q, strict=True))


def plus(p, q):
    return tuple(a + b for a, b in zip(p, q, strict=True))


def along(t):
    return (t * LIGHT[0], t * LIGHT[1])


if __name__ == '__main__':
    assert [slat(p) for p in BUCKETS] == [1, 1, 1]
    assert (slat(CAT), slat(STOOL), slat(NAIL)) == (2, 4, 0)
    # the light from (1, 1) reaches the blind x = 0 at the height 1/2, and slat n is at n/2
    assert minus((1, 1), along(Q(1, 2))) == (0, Q(1, 2))
    for x, y in product(range(-4, 9), repeat=2):
        assert minus((x, y), along(Q(x, 2))) == (0, Q(slat((x, y)), 2))
    assert minus(BUCKETS[1], BUCKETS[0]) == (2, 1) and minus(BUCKETS[2], BUCKETS[0]) == (4, 2) == along(2)
    assert [plus((1, 1), along(t)) for t in (-1, 0, Q(1, 2), 1)] == [(-1, 0), (1, 1), (2, Q(3, 2)), (3, 2)]
    # one slat exactly when the difference is a multiple of (2, 1), tried on 6561 pairs
    grid = list(product(range(-4, 5), repeat=2))
    for p, q in product(grid, repeat=2):
        d = minus(p, q)
        assert (slat(p) == slat(q)) == (d == along(d[1]))
    assert slat(CAT) != slat(BUCKETS[0]) and minus(CAT, BUCKETS[0]) == (1, 1) and slat((1, 1)) == 1
    # "less than one slat apart" does not hand on
    assert NEAR[1] - NEAR[0] < 1 and NEAR[2] - NEAR[1] < 1 and NEAR[2] - NEAR[0] > 1
    # a line that is not a subspace
    assert plus((1, 1), (3, 2)) == (4, 3) and slat((4, 3)) == 2 and slat((0, 0)) != 1
    # three sacks
    assert sum((1, 1, 1)) == sum((3, 0, 0)) == 3 and minus((3, 0, 0), (1, 1, 1)) == (2, -1, -1) and sum((2, -1, -1)) == 0
    # questions: W = multiples of (1, 2)
    assert minus((5, 5), (3, 1)) == (2, 4) and minus((4, 4), (3, 1)) == (1, 3)
    # the four switches: 16 lists fall into 4 cosets of 4
    cosets = {frozenset(tuple((a + b) % 2 for a, b in zip(v, w, strict=True)) for w in TWO) for v in product(range(2), repeat=4)}
    assert len(cosets) == 4 and all(len(c) == 4 for c in cosets) and sum(map(len, cosets)) == 16
    assert frozenset({(1, 0, 0, 0), (0, 1, 0, 0), (1, 0, 1, 1), (0, 1, 1, 1)}) in cosets
    print('ok')
