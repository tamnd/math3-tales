"""The numbers of D11 4.1: eight heaps round a table, the endless bench and the floor of tiles."""
from fractions import Fraction
from itertools import product

STAIR = [1, 2, 3, 4, 5, 6, 7, 8]
HILL = [1, 2, 3, 4, 5, 4, 3, 2]
FLAT_HILL = [1, 2, 3, 4, 4, 4, 3, 2]
BENCH = list(range(-3, 6))          # a part of the endless bench
MOST = 12


def wanted(heaps):
    """What the rule asks of each chair: half of what the two neighbours have together."""
    n = len(heaps)
    return [Fraction(heaps[i - 1] + heaps[(i + 1) % n], 2) for i in range(n)]


def unhappy(heaps):
    """The chairs at which the rule fails, as (chair, sweets, wanted). Chairs count from 1."""
    return [(i + 1, h, w) for i, (h, w) in enumerate(zip(heaps, wanted(heaps), strict=True)) if h != w]


if __name__ == '__main__':
    half = Fraction(1, 2)
    assert unhappy(STAIR) == [(1, 1, 5), (8, 8, 4)]
    assert unhappy(HILL) == [(1, 1, 2), (5, 5, 4)]
    assert unhappy(FLAT_HILL) == [(1, 1, 2), (4, 4, 3 + half), (6, 4, 3 + half)]
    assert not unhappy([3] * 8) and sum([3] * 8) == 24
    assert all(unhappy(h) for h in (STAIR, HILL, FLAT_HILL))

    # all ways for eight chairs with 0 to 4 sweets, and for three to six chairs with 0 to 6 sweets
    for chairs, top in ((8, 4), (3, 6), (4, 6), (5, 6), (6, 6)):
        good = [h for h in product(range(top + 1), repeat=chairs) if not unhappy(h)]
        assert good == [(k,) * chairs for k in range(top + 1)]

    # two neighbours with 24 together, and nobody above 12
    assert [(a, 24 - a) for a in range(25) if a <= MOST and 24 - a <= MOST] == [(12, 12)]

    # the bench: each child has one more than the child on its left, and the rule holds everywhere
    assert all(2 * b == a + c for a, b, c in zip(BENCH, BENCH[1:], BENCH[2:], strict=False))
    # the same numbers on a floor, each tile carries the number of its column
    assert all(4 * x == (x - 1) + (x + 1) + x + x for x in range(-50, 50))

    # a row of eight chairs in which the two ends have no rule: with 0 to 4 sweets the most is always at an end too
    for h in product(range(4), repeat=6):
        if all(2 * h[i] == h[i - 1] + h[i + 1] for i in range(1, 5)):
            assert max(h) in (h[0], h[-1])

    # question 2: no finite bag of positive numbers, but one with debts
    def closed(bag):
        return all(any(a + b == c for a in bag - {c} for b in bag - {c}) for c in bag)
    for bits in range(1, 2 ** 12):
        assert not closed({k + 1 for k in range(12) if bits >> k & 1})
    assert closed({-2, -1, 1, 2})
