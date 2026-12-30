"""The organ of 4.2: small products are tried set by set, and the two inspectors are tried on settings with many rods."""
from itertools import chain, combinations, product

SILENT, TARGET = 0, 1
SHORT_LIST = {1: .5, 3: .5, 6: .5}  # the rods that the kind inspector looks at, and how far each may be from the target
ROPE = .15  # the height to which the rope lifts all rods

CUPBOARD = ('HC', [set(), {'H'}, {'H', 'C'}])
SWITCH = ((0, 1), [set(), {0}, {1}, {0, 1}])


def product_opens(a, b):
    """All open sets of the product: the unions of the boxes U x V."""
    boxes = {frozenset(product(u, v)) for u in a[1] for v in b[1]} - {frozenset()}
    opens = {frozenset()}
    for box in boxes:
        opens |= {o | box for o in opens}
    return opens


def separations(points, opens):
    points = frozenset(points)
    return [o for o in opens if o and o != points and points - o in opens]


def alice(seen):
    """Alice passes the kind inspector: she moves only the rods of his list to the target."""
    return lambda n: TARGET if n in seen else SILENT


def gate(n):
    """The gate of the strict inspector at the rod n reaches from -1/n to 1/n, without the ends."""
    return 1 / n


def first_rod_out(t):
    n = 1
    while t < gate(n):
        n += 1
    return n


if __name__ == '__main__':
    four = list(product('HC', 'HC'))
    opens = product_opens(CUPBOARD, CUPBOARD)
    assert len(opens) == 6 and not separations(four, opens)
    assert all(('H', 'H') in o for o in opens if o)  # each open set with somebody in it has the place HH
    mixed = product_opens(CUPBOARD, SWITCH)
    assert len(mixed) == 9
    cuts = separations(product('HC', (0, 1)), mixed)
    assert len(cuts) == 2 and frozenset({('H', 0), ('C', 0)}) in cuts
    # the kind inspector: a setting of Alice with three moved rods is near the target
    setting = alice(SHORT_LIST)
    assert all(abs(setting(n) - TARGET) < r for n, r in SHORT_LIST.items())
    assert sum(setting(n) != SILENT for n in range(1, 10000)) == 3
    # any short list can be passed: some of the subsets of the first eight rods
    for seen in chain.from_iterable(combinations(range(1, 9), k) for k in range(9)):
        assert all(abs(alice(seen)(n) - TARGET) < 1e-9 for n in seen)
    # the strict inspector stops each such setting at the first rod that has not been moved
    assert abs(setting(2) - TARGET) >= .5
    # a ceiling M becomes at most M + 1 when each rod moves by less than 1, and back again
    assert all(abs(x + d) < 5 + 1 for x in range(-5, 6) for d in (-.999, .999))
    # the rope
    assert first_rod_out(ROPE) == 7 and first_rod_out(.01) == 100 and first_rod_out(.001) == 1000
    # A product of any family of connected spaces is connected, and the box topology fails: handbook 4.2.
    print('ok')
