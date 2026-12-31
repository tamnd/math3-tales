"""The numbers of D1 9.5: parts of a map, two meanings of "contains", and the map of what is missing."""
from itertools import combinations, permutations

ISLES = 'abcde'
LINES = ['ab', 'ac', 'bc', 'cd', 'de']
FOUR = 'pqrs'
FULL4 = [x + y for x, y in combinations(FOUR, 2)]
ROW4 = ['12', '23', '34']                                    # a path with four dots
RING5 = ['12', '23', '34', '45', '15']


def missing(dots, lines):
    """The lines of the complement."""
    have = {frozenset(e) for e in lines}
    return [x + y for x, y in combinations(dots, 2) if frozenset((x, y)) not in have]


def induced(lines, chosen):
    return [e for e in lines if set(e) <= set(chosen)]


def degrees(dots, lines):
    return {v: sum(v in e for e in lines) for v in dots}


def same(dots, one, two):
    """Is there a new naming of the dots that turns the first list of lines into the second?"""
    goal = {frozenset(e) for e in two}
    return any({frozenset((f[a], f[b])) for a, b in one} == goal for f in (dict(zip(dots, p, strict=True)) for p in permutations(dots)))


FERRIES = missing(ISLES, LINES)

if __name__ == '__main__':
    assert FERRIES == ['ad', 'ae', 'bd', 'be', 'ce'] and missing(ISLES, FERRIES) == LINES
    d, f = degrees(ISLES, LINES), degrees(ISLES, FERRIES)
    assert list(d.values()) == [2, 2, 3, 2, 1] and list(f.values()) == [2, 2, 1, 2, 3]
    assert all(d[v] + f[v] == 4 for v in ISLES) and len(LINES) + len(FERRIES) == 10
    assert induced(LINES, 'abde') == ['ab', 'de'] and induced(LINES, 'abc') == ['ab', 'ac', 'bc'] and induced(FERRIES, 'abc') == []
    assert induced(LINES, 'abd') == ['ab']
    # K4: all choices of lines, all choices of dots, and the rings of four
    assert sum(1 for k in range(7) for _ in combinations(FULL4, k)) == 64
    parts = [c for k in range(1, 5) for c in combinations(FOUR, k)]
    assert len(parts) == 15 and all(len(induced(FULL4, c)) == len(c) * (len(c) - 1) // 2 for c in parts)
    rings = [r for r in combinations(FULL4, 4) if set(degrees(FOUR, r).values()) == {2}]
    assert len(rings) == 3 and ('pq', 'ps', 'qr', 'rs') in rings
    # cliques of a graph are the independent sets of its complement, for all graphs with four dots
    for k in range(7):
        for g in combinations(FULL4, k):
            h = missing(FOUR, g)
            assert len(g) + len(h) == 6
            for c in parts:
                assert (len(induced(g, c)) == len(c) * (len(c) - 1) // 2) == (induced(h, c) == [])
    # two islands on one side, three on the other, all six bridges between them
    two = [x + y for x in '12' for y in '345']
    assert missing('12345', two) == ['12', '34', '35', '45']
    assert missing('1234', ROW4) == ['13', '14', '24'] and same('1234', ROW4, missing('1234', ROW4))
    assert missing('12345', RING5) == ['13', '14', '24', '25', '35'] and same('12345', RING5, missing('12345', RING5))
    # a graph with the shape of its complement: for one to five dots, which numbers allow it?
    own = []
    for n in range(1, 6):
        dots = '12345'[:n]
        pairs = [x + y for x, y in combinations(dots, 2)]
        if any(same(dots, g, missing(dots, g)) for k in range(len(pairs) + 1) for g in combinations(pairs, k)):
            own.append(n)
    assert own == [1, 4, 5] and [n for n in range(1, 10) if n * (n - 1) // 2 % 2 == 0] == [1, 4, 5, 8, 9]
    assert 100 * 99 // 2 - 150 == 4800 and 6 * 5 // 2 == 15
    print('ok')
