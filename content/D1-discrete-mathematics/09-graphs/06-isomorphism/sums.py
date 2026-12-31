"""The numbers of D1 9.6: the ring and the pentagram, three plates with nine threads, maps with and without names, two gases."""
from itertools import combinations, permutations
from math import factorial

RING = ['12', '23', '34', '45', '15']
STAR = ['13', '24', '35', '14', '25']
MOVE = dict(zip('12345', '13524', strict=True))
PRISM = ['12', '23', '13', '45', '56', '46', '14', '25', '36']
WELLS = [a + b for a in 'uvw' for b in 'xyz']
HEXAGON = ['12', '23', '34', '45', '56', '16', '14', '25', '36']
WELLMOVE = dict(zip('135246', 'uvwxyz', strict=True))
# the carbon atoms of the two gases; each gets as many hydrogen atoms as it needs for four lines
BUTANE, ISOBUTANE = [(0, 1), (1, 2), (2, 3)], [(0, 1), (0, 2), (0, 3)]


def key(lines):
    return {frozenset(e) for e in lines}


def moves(one, two):
    """All pairings of the dots that turn the lines of one into the lines of two."""
    p, q = sorted(set(''.join(one))), sorted(set(''.join(two)))
    goal = key(two)
    return [f for f in (dict(zip(p, r, strict=True)) for r in permutations(q)) if {frozenset(map(f.get, e)) for e in one} == goal]


def triangles(lines):
    have = key(lines)
    return [t for t in combinations(sorted(set(''.join(lines))), 3) if all(frozenset(p) in have for p in combinations(t, 2))]


def degrees(lines):
    return sorted((sum(v in e for e in lines) for v in set(''.join(lines))), reverse=True)


def gas(carbons):
    lines, top = list(carbons), 4
    for c in range(4):
        for _ in range(4 - sum(c in e for e in carbons)):
            lines.append((c, top))
            top += 1
    return top, lines


def kinds(n):
    """How many graphs on n dots, with names and without."""
    pairs = list(combinations(range(n), 2))
    place = {p: i for i, p in enumerate(pairs)}
    turns = [[place[tuple(sorted((r[a], r[b])))] for a, b in pairs] for r in permutations(range(n))]
    seen, classes, sizes = set(), 0, []
    for g in range(2 ** len(pairs)):
        if g in seen:
            continue
        same = {sum(1 << t[i] for i in range(len(pairs)) if g >> i & 1) for t in turns}
        seen |= same
        sizes.append(len(same))
        classes += 1
    return 2 ** len(pairs), classes, sorted(sizes)


if __name__ == '__main__':
    assert MOVE in moves(RING, STAR) and len(moves(RING, STAR)) == 10 == 5 * 2 and factorial(5) == 120
    assert [frozenset(map(MOVE.get, e)) for e in RING] == [frozenset(e) for e in ('13', '35', '25', '24', '14')]
    # the ring goes into the complete plate under every pairing, but the gaps do not stay gaps
    full = key(a + b for a, b in combinations('12345', 2))
    assert all({frozenset(map(dict(zip('12345', p, strict=True)).get, e)) for e in RING} < full for p in permutations('12345'))
    for g in (PRISM, WELLS, HEXAGON):
        assert len(key(g)) == 9 and degrees(g) == [3] * 6
    assert triangles(PRISM) == [('1', '2', '3'), ('4', '5', '6')] and triangles(WELLS) == [] == triangles(HEXAGON)
    assert moves(PRISM, WELLS) == [] == moves(PRISM, HEXAGON) and WELLMOVE in moves(HEXAGON, WELLS) and factorial(6) == 720
    assert all(int(a) % 2 != int(b) % 2 for a, b in HEXAGON)
    assert [kinds(n)[:2] for n in range(1, 6)] == [(1, 1), (2, 2), (8, 4), (64, 11), (1024, 34)] and kinds(3)[2] == [1, 1, 3, 3]
    for carbons, most in ((BUTANE, 2), (ISOBUTANE, 3)):
        dots, lines = gas(carbons)
        d = [sum(v in e for e in lines) for v in range(dots)]
        assert dots == 14 and len(lines) == 13 and sorted(d, reverse=True) == [4] * 4 + [1] * 10
        assert max(sum(c in e for e in carbons) for c in range(4)) == most
    print('ok')
