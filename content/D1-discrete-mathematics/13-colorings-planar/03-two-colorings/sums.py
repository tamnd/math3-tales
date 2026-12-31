"""The numbers of D1 13.3: nine islands painted with two buckets, and the bridge of one night."""
import runpy
from itertools import combinations, product
from pathlib import Path

ONE = runpy.run_path(str(Path(__file__).parent.with_name('01-vertex-colorings') / 'sums.py'))
bucket, chart, spot, painter, least, good, ring, full_groups = (ONE[k] for k in ('bucket', 'chart', 'spot', 'painter', 'least', 'good', 'ring', 'full_groups'))

ISLANDS = list('ACEFGKLMN')
BRIDGES = [tuple(p) for p in 'AC AE CF EF EG FK GL CN NL KM'.split()]
NEW = ('K', 'L')
ODD = list('EFKLG')  # the ring that the new bridge closes


def neighbours(lines):
    near = {}
    for a, b in lines:
        near.setdefault(a, []).append(b)
        near.setdefault(b, []).append(a)
    return near


def distances(start, lines):
    """The fewest bridges from the start to each island."""
    near, far, row = neighbours(lines), {start: 0}, [start]
    for a in row:
        for b in near.get(a, ()):
            if b not in far:
                far[b] = far[a] + 1
                row.append(b)
    return far


FAR = distances('A', BRIDGES)
PAINT = {d: 1 + FAR[d] % 2 for d in ISLANDS}


def rings(lines):
    """All rings, as sets of dots with their length."""
    near, found = neighbours(lines), set()

    def walk(way):
        for b in near[way[-1]]:
            if b == way[0] and len(way) > 2:
                found.add(frozenset(frozenset(p) for p in ring(way)))
            elif b not in way and b > way[0]:
                walk([*way, b])
    for a in near:
        walk([a])
    return sorted(len(r) for r in found)


if __name__ == '__main__':
    assert len(BRIDGES) == 10
    assert FAR == dict(A=0, C=1, E=1, F=2, G=2, N=2, K=3, L=3, M=4)
    assert good(BRIDGES, PAINT) and {d for d in ISLANDS if PAINT[d] == 1} == set('AFGNM')
    twos = [c for c in product((1, 2), repeat=9) if good(BRIDGES, dict(zip(ISLANDS, c, strict=True)))]
    assert len(twos) == 2  # nothing is free but the first paint
    assert all(n % 2 == 0 for n in rings(BRIDGES)) and 4 in rings(BRIDGES) and 6 in rings(BRIDGES)
    # the bridge of the night
    more = [*BRIDGES, NEW]
    assert PAINT['K'] == PAINT['L'] == 2 and least(ISLANDS, more) == 3 and max(map(len, full_groups(ISLANDS, more))) == 2
    pairs = {frozenset(b) for b in more}
    assert len(ODD) == 5 and all(frozenset(p) in pairs for p in ring(ODD))
    assert good(more, PAINT | {'L': 3})
    # each bridge between two islands of one paint closes an odd ring
    for a, b in combinations(ISLANDS, 2):
        if (a, b) not in BRIDGES and (b, a) not in BRIDGES:
            odd = any(n % 2 for n in rings([*BRIDGES, (a, b)]))
            assert odd == (PAINT[a] == PAINT[b])
    # rings
    assert [least(range(n), ring(range(n))) for n in range(3, 9)] == [3, 2, 3, 2, 3, 2]
    # the cube, and the question with four new bridges
    corners = [''.join(c) for c in product('01', repeat=3)]
    edges = [(a, b) for a, b in combinations(corners, 2) if sum(x != y for x, y in zip(a, b, strict=True)) == 1]
    assert len(edges) == 12 and good(edges, {c: 1 + c.count('1') % 2 for c in corners})
    assert good([*BRIDGES, ('A', 'K')], PAINT)
    print('ok')
