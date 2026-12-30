"""The tiles of G1 1.4: a square floor of round tiles, the towns counted by their smallest tiles, and tiles with one edge."""
from fractions import Fraction
from itertools import chain, combinations, product
from math import hypot


def subsets(xs):
    xs = sorted(xs)
    return [frozenset(c) for c in chain.from_iterable(combinations(xs, k) for k in range(len(xs) + 1))]


def unions(points, tiles):
    out = {frozenset()}
    for t in tiles:
        out |= {u | frozenset(t) for u in out}
    return out


def is_basis(points, tiles):
    tiles = [frozenset(t) for t in tiles]
    covered = all(any(x in t for t in tiles) for x in points)
    return covered and all(any(x in c and c <= a & b for c in tiles) for a in tiles for b in tiles for x in a & b)


def is_topology(points, opens):
    return frozenset() in opens and frozenset(points) in opens and all(a | b in opens and a & b in opens for a in opens for b in opens)


def round_tiles(k):
    """k times k tiles on a floor with side 1. Each one is as large as the floor allows."""
    middles = [((2 * i + 1) / (2 * k), (2 * j + 1) / (2 * k)) for i in range(k) for j in range(k)]
    return [(x, y, min(x, y, 1 - x, 1 - y)) for x, y in middles]


def covered(k, n=300):
    tiles = round_tiles(k)
    dots = [(i + .5) / n for i in range(n)]
    return 100 * sum(any((x - p) ** 2 + (y - q) ** 2 < r * r for p, q, r in tiles) for x in dots for y in dots) / n ** 2


def towns(n):
    """The number of topologies on n points: one smallest tile for each point, and two rules (handbook, section 1.4)."""
    points = range(n)
    choices = [[{x, *s} for s in subsets(set(points) - {x})] for x in points]
    return sum(all(near[y] <= near[x] for x in points for y in near[x]) for near in product(*choices))


COVER = {1: 79, 3: 93}                                        # tiles in a row, and the part of the floor in per cent
CORNER = (.16, .08, .04, .02)                                 # radii of tiles in one corner. Each one touches both sides of the floor
LANE = ('AB', 'B', 'BC', 'D')                                 # the lane of 1.2, by the smallest district of each house
COUNTS = {1: 1, 2: 4, 3: 29, 4: 355, 5: 6942}
KNOWN = (1, 1, 4, 29, 355, 6942, 209527, 9535241)             # handbook, section 1.4, for n = 0 to 7
LAST = 261492535743634374805066126901117203                   # 18 points: Brinkmann and McKay, Table 4, and OEIS A000798


if __name__ == '__main__':
    for k, part in COVER.items():
        assert abs(covered(k) - part) < .6, (k, covered(k))
        assert all(r <= min(x, y, 1 - x, 1 - y) for x, y, r in round_tiles(k))
    # a round tile with middle (x, y) stays away from the tip (0, 0) of the corner, since x and y are at least r
    assert all(hypot(r, r) > 1.4 * r for r in CORNER)
    # two crossing round tiles: a small one round each point of the overlap
    a, b = (0, 0, 1), (1.2, 0, 1)
    for i in range(-50, 170):
        for j in range(-100, 100):
            x, y = i / 100, j / 100
            r = min(t[2] - hypot(x - t[0], y - t[1]) for t in (a, b))
            if r > 0:
                assert all(hypot(x - t[0], y - t[1]) + r <= t[2] + 1e-12 for t in (a, b))
    # a family of tiles gives a topology exactly when it has the two properties: all families on three houses
    for family in subsets(range(1, 8)):
        tiles = [frozenset(h for i, h in enumerate('ABC') if t >> i & 1) for t in family]
        assert is_topology('ABC', unions('ABC', tiles)) == is_basis('ABC', tiles)
    # the lane: four tiles, ten districts, and each box of tiles for this town has these four in it
    lane = unions('ABCD', LANE)
    assert len(lane) == 10 and is_topology('ABCD', lane) and is_basis('ABCD', LANE)
    for some in subsets(range(len(lane))):
        box = [u for i, u in enumerate(sorted(lane, key=sorted)) if i in some]
        if unions('ABCD', box) == lane:
            assert set(map(frozenset, LANE)) <= set(box)
    assert not is_basis('ABC', ('AB', 'BC')) and is_basis('ABC', ('AB', 'BC', 'B'))
    # counting
    for n, count in COUNTS.items():
        if n < 5:
            assert towns(n) == count == KNOWN[n]
    assert [2 ** 2 ** n for n in range(1, 6)] == [4, 16, 256, 65536, 4294967296]
    assert [2 ** (n * (n - 1)) for n in range(1, 6)] == [1, 4, 64, 4096, 1048576] and 8 ** 4 == 4096
    assert towns(5) == 6942
    assert len(str(LAST)) == 36
    # closed pieces: 1 is the whole overlap of 0 to 1 and 1 to 2. Half open pieces: the overlap is of the same kind
    pieces = [(Fraction(p), Fraction(q)) for p in range(5) for q in range(p + 1, 6)]
    for (p, q), (u, v) in product(pieces, repeat=2):
        lo, hi = max(p, u), min(q, v)
        for x in (Fraction(i, 4) for i in range(24)):
            assert (p <= x < q and u <= x < v) == (lo <= x < hi)
    # 0 to 1 without ends is the union of the half open pieces from 1/n to 1
    assert all(any(Fraction(1, n) <= x < 1 for n in range(2, 200)) for x in (Fraction(i, 150) for i in range(1, 150)))
    # the piece from 0 to 1 with 0 has no step of the walk -1/2, -1/3 and so on, and all steps of 1/2, 1/3 and so on
    assert not any(0 <= -Fraction(1, n) < 1 for n in range(2, 99)) and all(0 <= Fraction(1, n) < 1 for n in range(2, 99))
    # intervals whose ends are fractions with numbers up to k: finitely many for each k
    ends = [sorted({Fraction(p, q) for p in range(-k, k + 1) for q in range(1, k + 1)}) for k in (1, 2)]
    assert [len(e) * (len(e) - 1) // 2 for e in ends] == [3, 21]
    print('the tiles of 1.4 fit')
