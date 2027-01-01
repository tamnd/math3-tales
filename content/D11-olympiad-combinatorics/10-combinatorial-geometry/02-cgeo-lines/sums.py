"""The numbers of D11 10.2: boards with iron and copper nails, and the fewest straight cuts that part the two kinds."""
import os
import sys
from itertools import combinations, product

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from wall import WALL, general, hull, turn

# each board: the iron nails, then the copper nails, with their places
RING = (dict(B=WALL['B'], D=WALL['D']), dict(A=WALL['A'], C=WALL['C'], E=WALL['E']))
INSIDE = (dict(F=WALL['F'], G=WALL['G']), dict(A=WALL['A'], C=WALL['C'], D=WALL['D']))
ODD = (dict(B=WALL['B'], D=WALL['D'], G=WALL['G']), dict(A=WALL['A'], C=WALL['C'], E=WALL['E'], F=WALL['F']))
COPPER_RIM = (dict(G=(7, 3), H=(6, 2), J=(5, 2)), dict(A=(0, 1), C=(9, 1), D=(7, 6), F=(4, 3)))

# the cuts of the pictures, each through two places that are no nails
CORNER_CUTS = [((0, .5), (9, .5)), ((2, 7.7), (7, 5.2))]
FOUR_CUTS = [((4, 3.35), (7, 3.6)), ((4, 2.65), (7, 2.4)), ((4, 3.6), (7, 3.35)), ((4, 2.4), (7, 2.65))]   # above and below F, above and below G
FIRST_CUTS = [((0, .5), (9, .5)), ((0, 1.5), (9, 1.5))]   # the first cut for ODD and for COPPER_RIM
HALF = .42   # half the width of a drawn lane


def beside(p, q, d=HALF):
    """The two cuts of a lane: parallels to the line p q on both sides of it."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    long = (dx * dx + dy * dy) ** .5
    return [((p[0] - e * dy / long, p[1] + e * dx / long), (q[0] - e * dy / long, q[1] + e * dx / long)) for e in (d, -d)]


def away(cut, p):
    """How far the nail p is from the whole cut, in squares."""
    (x, y), (u, v) = cut
    return abs(turn(*cut, p)) / ((u - x) ** 2 + (v - y) ** 2) ** .5


def parted(iron, copper, cuts):
    """No cut comes nearer than a third of a square to a nail, so no drawn cut meets a drawn nail.

    For each iron and each copper nail one of the cuts goes between them."""
    assert all(away(c, p) > 1 / 3 for c in cuts for p in [*iron, *copper])
    return all(any(turn(*c, i) * turn(*c, k) < 0 for c in cuts) for i in iron for k in copper)


def sides(points):
    """All ways in which one cut that goes through no point can part the points: each cut can be moved until it nearly touches two of them."""
    found = set()
    for p, q in combinations(points, 2):
        left = {r for r in points if r not in (p, q) and turn(p, q, r) > 0}
        for a, b in product((0, 1), repeat=2):
            one = frozenset(left | ({p} if a else set()) | ({q} if b else set()))
            found.add(min(one, frozenset(points) - one, key=sorted))
    return found


def fewest(iron, copper):
    """The smallest number of cuts so that each iron point is parted from each copper point by one of them."""
    need = set(product(iron, copper))
    parts = {frozenset((i, c) for i, c in need if (i in one) != (c in one)) for one in sides([*iron, *copper])}
    parts = [p for p in parts if not any(p < q for q in parts)]
    for k in range(len(iron) * 2 + 1):
        if any(set().union(*t) >= need for t in combinations(parts, k)):
            return k


def changes(iron, copper):
    """How often the kind changes along the tight string."""
    rim = hull([*iron, *copper])
    return sum((rim[k] in iron) != (rim[k - 1] in iron) for k in range(len(rim)))


def lane(p, q, points, width):
    """The points that lie between two cuts beside the line p q, each at the given distance (in squares) from it."""
    long = ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** .5
    return {r for r in points if abs(turn(p, q, r)) / long < width}


if __name__ == '__main__':
    for name, (iron, copper) in dict(ring=RING, inside=INSIDE, odd=ODD, rim=COPPER_RIM).items():
        i, c = list(iron.values()), list(copper.values())
        assert general(i + c)
        print(name, 'changes', changes(i, c), 'fewest cuts', fewest(i, c))
    i, c = (list(x.values()) for x in RING)
    assert changes(i, c) == 4 and fewest(i, c) == 2
    assert lane(WALL['B'], WALL['D'], i + c, .5) == set(i)
    assert [n for n in 'AEC' if turn(WALL['B'], WALL['D'], WALL[n]) > 0] == ['A', 'E']
    i, c = (list(x.values()) for x in INSIDE)
    assert changes(i, c) == 0 and fewest(i, c) == 2 and lane(WALL['F'], WALL['G'], i + c, .5) == set(i)
    assert not any(one in (frozenset({p}), frozenset({*i, *c} - {p})) for one in sides(i + c) for p in i)  # no cut frees F alone or G alone
    assert not any((p in one) != (c[0] in one) and len({x in one for x in c}) == 1 for one in sides(i + c) for p in i)
    i, c = (list(x.values()) for x in ODD)
    assert fewest(i, c) <= 3 and WALL['B'] in hull(i + c) and lane(WALL['D'], WALL['G'], i + c, .5) == {WALL['D'], WALL['G']}
    i, c = (list(x.values()) for x in COPPER_RIM)
    assert changes(i, c) == 0 and fewest(i, c) <= 3 and lane((7, 6), (4, 3), i + c, .5) == {(7, 6), (4, 3)}
    # the cuts that are drawn
    for (iron, copper), cuts in ((RING, CORNER_CUTS), (RING, beside(WALL['B'], WALL['D'])), (INSIDE, FOUR_CUTS), (INSIDE, beside(WALL['F'], WALL['G'])),
                                 (ODD, FIRST_CUTS[:1] + beside(WALL['D'], WALL['G'])), (COPPER_RIM, FIRST_CUTS[1:] + beside((4, 3), (7, 6)))):
        assert parted(iron.values(), copper.values(), cuts), cuts
    # two of the four cuts run above both iron nails and two below
    assert [sum(turn(*c, WALL[n]) < 0 for c in FOUR_CUTS) for n in 'FG'] == [2, 2] and all(turn(*c, WALL['F']) * turn(*c, WALL['G']) > 0 for c in FOUR_CUTS)
    assert not parted(RING[0].values(), RING[1].values(), CORNER_CUTS[:1])
    # all boards of five nails on sixteen places, and all ways to choose two iron ones
    count = {}
    for five in combinations(product(range(4), repeat=2), 5):
        if general(five):
            for i in combinations(five, 2):
                c = [p for p in five if p not in i]
                k = fewest(i, c)
                count[k] = count.get(k, 0) + 1
                assert 2 * k >= changes(i, c)
    print('five nails on a 4 by 4 field:', count)
    assert max(count) == 2
    # nails on a ring, in turn except at one place: 2n changes and n cuts
    ring = [(0, 0), (4, -3), (9, -4), (14, -3), (18, 0), (20, 5), (18, 10), (9, 13), (2, 9)]
    for n in (1, 2, 3, 4):
        rim = ring[:2 * n + 1]
        assert general(rim) and len(hull(rim)) == len(rim)
        i, c = rim[1::2], rim[::2]
        assert (len(i), len(c), changes(i, c), fewest(i, c)) == (n, n + 1, 2 * n, n)
    print('ok')
