"""The numbers of D11 4.5: the hooks on the wall, the six ways to tie them, the repair of a crossing, and the coils of rope."""
from itertools import combinations, permutations
from math import dist

RED = {1: (3, 3), 2: (9, 6), 3: (6, 3)}
BLUE = {'A': (9, 2), 'B': (0, 2), 'C': (5, 5)}
FOUR_RED = [(11, 2), (10, 7), (12, 6), (9, 3)]             # four hooks of each colour, where a repair adds a crossing
FOUR_BLUE = [(2, 5), (3, 3), (11, 4), (10, 0)]


def side(p, q, r):
    return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])


def cross(p, q, r, s):
    return side(p, q, r) * side(p, q, s) < 0 and side(r, s, p) * side(r, s, q) < 0


def three_in_line(points):
    return any(side(p, q, r) == 0 for p, q, r in combinations(points, 3))


def crossings(way, red, blue):
    """The pairs of reds whose strings cross. A way gives one blue for each red, in the order of the reds."""
    reds = list(red)
    return [(r, s) for (i, r), (j, s) in combinations(enumerate(reds), 2) if cross(red[r], blue[way[i]], red[s], blue[way[j]])]


def length(way, red, blue):
    return sum(dist(red[r], blue[b]) for r, b in zip(red, way, strict=True))


def repair(way, pair, red):
    """The two reds of the pair change their blues."""
    i, j = (list(red).index(r) for r in pair)
    new = list(way)
    new[i], new[j] = new[j], new[i]
    return tuple(new)


def ways():
    return [(''.join(w), length(w, RED, BLUE), crossings(w, RED, BLUE)) for w in permutations('ABC')]


if __name__ == '__main__':
    assert not three_in_line([*RED.values(), *BLUE.values()])
    found = {w: (round(x, 2), c) for w, x, c in ways()}
    assert found == {'ABC': (18.17, [(2, 3)]), 'ACB': (16.29, [(1, 3)]), 'BAC': (9.40, []), 'BCA': (10.45, []), 'CAB': (12.91, []), 'CBA': (15.84, [(1, 2)])}
    assert min(found, key=found.get) == 'BAC'
    # the repair of Oliver, and that the string becomes shorter each time
    assert repair(tuple('ABC'), (2, 3), RED) == tuple('ACB') and repair(tuple('ACB'), (1, 3), RED) == tuple('BCA')
    for w, x, c in ways():
        assert all(length(repair(tuple(w), p, RED), RED, BLUE) < x for p in c)
    four = dict(enumerate(FOUR_RED)), dict(enumerate(FOUR_BLUE))
    assert not three_in_line(FOUR_RED + FOUR_BLUE)
    before, after = (1, 2, 3, 0), (3, 2, 1, 0)
    assert len(crossings(before, *four)) == 1 and repair(before, crossings(before, *four)[0], four[0]) == after and len(crossings(after, *four)) == 2
    assert (round(length(before, *four), 2), round(length(after, *four), 2)) == (24.83, 22.17)
    # the coils: 1, 2 and 3 kilograms on the heights 1, 2 and 3
    totals = {w: sum(a * b for a, b in zip(w, (1, 2, 3), strict=True)) for w in permutations((1, 2, 3))}
    assert totals == {(1, 2, 3): 14, (1, 3, 2): 13, (2, 1, 3): 13, (2, 3, 1): 11, (3, 1, 2): 11, (3, 2, 1): 10}
    # three hooks and the two blues on one line: a crossing is no longer a crossing, and the exchange saves nothing
    assert dist((0, 0), (2, 0)) + dist((1, 0), (3, 0)) == dist((0, 0), (3, 0)) + dist((1, 0), (2, 0)) == 4
