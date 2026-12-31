"""The sums of the workshop of D1 Chapter 10: dominoes, five drawings, a knight, and the puzzles."""
from itertools import combinations, combinations_with_replacement, product

RING28 = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 0, 2, 4, 6, 1, 3, 5, 0, 3, 6, 2, 5, 1, 4, 0]
ROW19 = [4, 4, 0, 0, 2, 2, 1, 1, 3, 3, 0, 5, 5, 1, 4, 2, 5, 3, 4, 5]
DRAWINGS = {
    'house': ('ABCDE', ['AB', 'BC', 'CD', 'DA', 'AC', 'BD', 'DE', 'EC']),
    'letter': ('ABCD', ['AB', 'BC', 'CD', 'DA', 'AC', 'BD']),
    'cellar': ('ABCDEF', ['AB', 'BC', 'CD', 'DA', 'AC', 'BD', 'DE', 'EC', 'AF', 'FB']),
    'panes2': ('ABCDEF', ['AB', 'BC', 'DE', 'EF', 'AD', 'BE', 'CF']),
    'panes4': ('ABCDEFGHI', ['AB', 'BC', 'DE', 'EF', 'GH', 'HI', 'AD', 'DG', 'BE', 'EH', 'CF', 'FI']),
}
SAMPLE = dict(house='ABDACDECB', cellar='AFBADECBDCA', panes2='BADEBCFE')
CUBE = ['AB', 'BC', 'CD', 'DA', 'EF', 'FG', 'GH', 'HE', 'AE', 'BF', 'CG', 'DH']
WIRE = ['ABCDAEFGHE', 'BF', 'CG', 'DH']


def tiles(k):
    return list(combinations_with_replacement(range(k + 1), 2))


def pairs(row):
    return [tuple(sorted(p)) for p in zip(row, row[1:], strict=False)]


def trails(names, lines):
    """How many trails over all the lines there are from each point."""
    def go(at, left):
        return 1 if not left else sum(go(e.replace(at, '', 1), left - {e}) for e in left if at in e)
    return {n: go(n, frozenset(lines)) for n in names}


def longest(k):
    """The largest number of tiles without doubles in one row, tried out with numbers 0 to k."""
    def go(at, left):
        return max([1 + go(b if a == at else a, left - {(a, b)}) for a, b in left if at in (a, b)], default=0)
    return max(go(s, frozenset(combinations(range(k + 1), 2))) for s in range(k + 1))


def knight(size=8, start=(0, 0)):
    far, queue = {start: 0}, [start]
    for x, y in queue:
        for a, b in product((-2, -1, 1, 2), repeat=2):
            p = (x + a, y + b)
            if abs(a) != abs(b) and 0 <= p[0] < size and 0 <= p[1] < size and p not in far:
                far[p] = far[x, y] + 1
                queue.append(p)
    return far


def pieces(names, lines):
    group = {n: n for n in names}
    for a, b in lines:
        old, new = group[a], group[b]
        group = {n: new if g == old else g for n, g in group.items()}
    return len(set(group.values()))


def jugs(small=3, large=5):
    """The number of steps from two empty jugs to each pair of amounts."""
    far, queue = {(0, 0): 0}, [(0, 0)]
    for a, b in queue:
        there, back = min(a, large - b), min(b, small - a)
        for p in ((small, b), (a, large), (0, b), (a, 0), (a - there, b + there), (a + back, b - back)):
            if p not in far:
                far[p] = far[a, b] + 1
                queue.append(p)
    return far


FAR = knight()
COUNT = [list(FAR.values()).count(d) for d in range(max(FAR.values()) + 1)]


if __name__ == '__main__':
    # dominoes: each number of the set up to k lies on k tiles with other numbers
    assert [len(tiles(k)) for k in (2, 3, 4, 5, 6)] == [6, 10, 15, 21, 28]
    assert sorted(pairs([0, 0, 1, 1, 2, 2, 0])) == tiles(2)
    assert RING28[0] == RING28[-1] and sorted(pairs(RING28)) == tiles(6)
    # up to 3: four odd numbers, so one tile stays; up to 5: six odd numbers, so two tiles stay
    assert longest(3) == 6 - 1 and 15 - 2 + 6 == 19
    assert set(pairs(ROW19)) <= set(tiles(5)) and len(set(pairs(ROW19))) == len(pairs(ROW19)) == 19
    assert set(tiles(5)) - set(pairs(ROW19)) == {(0, 1), (2, 3)}
    # one tile hidden: the ends show it, for every tile with two different numbers
    for a, b in combinations(range(7), 2):
        odd = [n for n in range(7) if (6 - (n in (a, b))) % 2]
        assert odd == [a, b]
    # the drawings
    ways = {k: trails(*d) for k, d in DRAWINGS.items()}
    assert ways['house'] == dict(A=44, B=44, C=0, D=0, E=0)
    assert not any(ways['letter'].values()) and not any(ways['panes4'].values())
    assert all(ways['cellar'].values()) and [n for n, w in ways['panes2'].items() if w] == ['B', 'E']
    assert [len(d[1]) for d in DRAWINGS.values()] == [8, 6, 10, 7, 12]
    for k, way in SAMPLE.items():
        assert sorted(pairs(way)) == sorted(tuple(sorted(e)) for e in DRAWINGS[k][1])
    # the knight
    assert COUNT == [1, 2, 9, 20, 21, 10, 1] and sum(COUNT) == 64
    assert FAR[1, 1] == 4 and FAR[7, 7] == 6 and all(FAR[p] % 2 == sum(p) % 2 for p in FAR)
    assert FAR[1, 2] == FAR[2, 1] == 1
    # puzzle 1: the strip
    strip = 'ACDCEFCB'
    assert len(strip) - 1 == 7
    # puzzle 3: rings of 12 and 13
    assert max(min(i, 12 - i) for i in range(12)) == 6 == max(min(i, 13 - i) for i in range(13))
    # puzzle 4: the wire cube
    assert sorted(p for w in WIRE for p in pairs(w)) == sorted(tuple(sorted(e)) for e in CUBE)
    assert all(sum(n in e for e in CUBE) == 3 for n in 'ABCDEFGH')
    # puzzle 6: the cheese of 27 cubes
    dark = [p for p in product(range(3), repeat=3) if sum(p) % 2 == 0]
    assert len(dark) == 14 and (0, 0, 0) in dark and (1, 1, 1) not in dark
    # puzzle 5: ten guests, five friends each
    assert 5 >= 10 / 2
    # puzzle 8: four litres in the large jug
    far = jugs()
    assert min(d for (_, b), d in far.items() if b == 4) == 6
    assert [far[p] for p in ((0, 0), (0, 5), (3, 2), (0, 2), (2, 0), (2, 5), (3, 4))] == [0, 1, 2, 3, 4, 5, 6]
    # the row that is opened and gets three more tiles
    assert sorted(pairs([1, 2, 3, 4, 2, 5])) == sorted([(1, 2), (2, 5), (2, 3), (3, 4), (2, 4)])
