"""The numbers of G1 5.3: the aisle, the windows, the fourteen rugs, the parts of the plane and the shadows.

The theorems are tcpt-lem-tube, tcpt-thm-finite-products, tcpt-thm-heine-borel-rn and tcpt-prop-projection-closed.
"""
from fractions import Fraction as F
from itertools import chain, combinations, product

HEIGHTS = (1, 2, 10, 20, 100)
LADDER = F(1, 20)  # half of 10 cm, in metres
COLUMN = F(1, 2)
WINDOWS = [(F(-1, 10), F(2, 5), F(1, 5)), (F(3, 10), F(3, 4), F(2, 25)), (F(3, 5), F(11, 10), F(3, 20))]  # from, to, room on each side
STRIPS = [(F(-1, 10), F(3, 10), 3), (F(1, 5), F(11, 20), 5), (F(1, 2), F(4, 5), 2), (F(7, 10), F(11, 10), 4)]


def room(y):
    """The room on each side of the white line at the height y, in metres."""
    return F(1) / y


def covered(intervals, lo=F(0), hi=F(1)):
    at = lo
    while True:
        far = max((b for a, b in intervals if a < at < b), default=None)
        if far is None or far > hi:
            return far is not None
        at = far


def topologies(points):
    parts = [frozenset(c) for c in chain.from_iterable(combinations(points, k) for k in range(len(points) + 1))]
    inner = [p for p in parts if 0 < len(p) < len(points)]
    for choice in chain.from_iterable(combinations(inner, k) for k in range(len(inner) + 1)):
        t = {frozenset(), frozenset(points), *choice}
        if all(u | v in t and u & v in t for u in t for v in t):
            yield t


if __name__ == '__main__':
    assert [100 * room(y) for y in HEIGHTS] == [100, 50, 10, 5, 1] and room(20) == LADDER
    assert [1 / (w / 2) for w in (F(1, 100), F(1, 1000), F(4, 100))] == [200, 2000, 50] and 100 * room(8) == F(25, 2)
    # the windows cover the column, and the narrowest gives the strip
    least = min(w for _, _, w in WINDOWS)
    assert covered([(a, b) for a, b, _ in WINDOWS]) and least == F(2, 25) and (COLUMN - least, COLUMN + least) == (F(21, 50), F(29, 50))
    # the strips cover the floor, and there are 14 rugs
    assert covered([(a, b) for a, b, _ in STRIPS]) and sum(n for _, _, n in STRIPS) == 14 and max(n for _, _, n in STRIPS) == 5
    # the tube lemma on all pairs of small worlds: an open set that contains a column contains U x Y
    for t, s in product(topologies('ab'), topologies('cde')):
        boxes = [frozenset(product(u, v)) for u in t for v in s]
        opens = {frozenset()}
        for box in boxes:
            opens |= {o | box for o in opens}
        for x in 'ab':
            column = frozenset(product(x, 'cde'))
            assert all(any(x in u and frozenset(product(u, 'cde')) <= w for u in t) for w in opens if column <= w)
    # the parts of the plane: the curve xy = 1 leaves each square, its shadow has the hole 0, the oval lies in a square, the last set has the axis
    assert all(max(F(1, n), n) > n - 1 and F(1, n) * n == 1 for n in range(1, 100))
    grid = [(F(i, 10), F(j, 10)) for i in range(-60, 61) for j in range(-60, 61)]
    assert all(abs(x) <= 2 and abs(y) <= 1 for x, y in grid if x * x + 4 * y * y <= 4) and all(0 - 4 * y * y <= 4 for y in range(-1000, 1000))
    # with a ceiling at 3 the curve xy = 1 ends at x = 1/3, and the shadow is closed: x >= 1/3
    assert F(1) / F(1, 3) == 3
    print('ok')
