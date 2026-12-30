"""The numbers of G1 10.1: three rulers for one city, the cities of two and three stones, and Arrow Street."""
from itertools import chain, combinations
from math import hypot

BAKERY, LIGHTHOUSE = (0, 0), (3, 4)
SHELF = ('one', 'two')


def crow(p, q=(0, 0)):
    return hypot(p[0] - q[0], p[1] - q[1])


def postman(p, q=(0, 0)):
    return abs(p[0] - q[0]) + abs(p[1] - q[1])


def crane(p, q=(0, 0)):
    return max(abs(p[0] - q[0]), abs(p[1] - q[1]))


def subsets(places):
    return [frozenset(c) for c in chain.from_iterable(combinations(places, k) for k in range(len(places) + 1))]


def is_topology(family, places):
    """A list of open sets has the empty set and the whole city, and with two sets also their union and their intersection."""
    whole = frozenset(places)
    return frozenset() in family and whole in family and all(a | b in family and a & b in family for a in family for b in family)


def topologies(places):
    middle = [s for s in subsets(places) if 0 < len(s) < len(places)]
    ends = {frozenset(), frozenset(places)}
    found = []
    for k in range(len(middle) + 1):
        for chosen in combinations(middle, k):
            family = ends | set(chosen)
            if is_topology(family, places):
                found.append(family)
    return found


def of_ruler(places, d):
    """The open sets of a ruler on a finite city: round each member some ball stays inside."""
    out = set()
    for s in subsets(places):
        if all(any({y for y in places if d(x, y) < r} <= s for r in radii(places, d)) for x in s):
            out.add(s)
    return out


def radii(places, d):
    """In a finite city half of the smallest distance is the smallest radius that one has to try."""
    gaps = sorted({d(x, y) for x in places for y in places if x != y})
    return [gaps[0] / 2, *gaps]


def hausdorff(family, places):
    return all(any(x in a and y in b and not a & b for a in family for b in family) for x in places for y in places if x != y)


if __name__ == '__main__':
    assert (crow(LIGHTHOUSE), postman(LIGHTHOUSE), crane(LIGHTHOUSE)) == (5, 7, 4)
    grid = [(a / 4, b / 4) for a in range(-12, 13) for b in range(-12, 13)]
    for p in grid:  # crane <= crow <= postman <= twice the crane
        assert crane(p) <= crow(p) + 1e-12 <= postman(p) + 2e-12 <= 2 * crane(p) + 3e-12
        for d in (crow, postman, crane):
            assert d(p) >= 0 and (d(p) == 0) == (p == (0, 0)) and d(p, (1, 2)) == d((1, 2), p)
            assert d(p, LIGHTHOUSE) <= d(p, (1, 2)) + d((1, 2), LIGHTHOUSE) + 1e-12
        if crane(p) < .5:  # the small ball of the crane is in the ball of the postman, which is in the ball of the crow, which is in the ball of the crane
            assert postman(p) < 1
        if postman(p) < 1:
            assert crow(p) < 1
        if crow(p) < 1:
            assert crane(p) < 1
    assert any(crane(p) < 1 and postman(p) >= 1 for p in grid)

    two, three = topologies('ab'), topologies('abc')
    assert len(two) == 4 and len(three) == 29
    # a ruler on two stones, for each distance r > 0, gives the list of all four sets
    for r in (1, .01, 1e-6):
        assert of_ruler('ab', lambda x, y, r=r: 0 if x == y else r) == set(subsets('ab'))
    # on three stones: each ruler with whole distances that keep the fourth promise gives the list of all eight sets
    for a in range(1, 6):
        for b in range(1, 6):
            for c in range(1, 6):
                if a <= b + c and b <= a + c and c <= a + b:
                    gap = {frozenset('ab'): a, frozenset('bc'): b, frozenset('ac'): c}
                    assert of_ruler('abc', lambda x, y, gap=gap: 0 if x == y else gap[frozenset((x, y))]) == set(subsets('abc'))
    # among the lists only the list of all subsets keeps the places apart
    assert [len(t) for t in two if hausdorff(t, 'ab')] == [4]
    assert [len(t) for t in three if hausdorff(t, 'abc')] == [8]
    # the distance min(d, 1) keeps the fourth promise
    line = [k / 4 for k in range(-12, 13)]
    assert all(min(abs(x - z), 1) <= min(abs(x - y), 1) + min(abs(y - z), 1) for x in line for y in line for z in line)
    # Arrow Street: x is the smallest number of [x, x + 1), so two different places need two different members of a basis (prop:sax-sorgenfrey).
    # That Arrow Street is normal and first countable is prop:sax-sorgenfrey, and that it has no ruler is ex:metz-not-metrizable.
    print('ok')
