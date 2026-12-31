"""The numbers of D1 10.6: the supper on twenty islands, the four small maps, the huts and Dirac's six islands."""
from itertools import combinations

OUT, MID, INN = 'ABCDE', 'FGHIJKLMNO', 'PQRST'
BRIDGES = [OUT[i] + OUT[(i + 1) % 5] for i in range(5)] + [OUT[i] + MID[2 * i] for i in range(5)] + [MID[i] + MID[(i + 1) % 10] for i in range(10)]
BRIDGES += [MID[2 * i + 1] + INN[i] for i in range(5)] + [INN[i] + INN[(i + 1) % 5] for i in range(5)]
SPIRAL, TRIP = 'ABCDENOFGHIJKLMSRQPT', 'ABCDENMLKJIHGPQRSTOF'
SMALL = {'ring': ('1234', ['12', '23', '34', '41']), 'bow': ('12345', ['12', '23', '31', '34', '45', '53']),
         'square': ('1234', ['12', '23', '34', '41', '13', '24']), 'star': ('1234', ['14', '24', '34'])}
HUTS = ('LRabc', [p + q for p in 'LR' for q in 'abc'])
SIX = ('123456', ['12', '23', '34', '45', '56', '14', '15', '26', '36'])
ROPE, RING = '123456', '123654'


def near(points, lines):
    return {p: {b if a == p else a for a, b in lines if p in (a, b)} for p in points}


def round_trips(points, lines):
    """All round trips from the first point as strings. Each one stands there twice, once in each direction."""
    n, out = near(points, lines), []

    def go(way):
        if len(way) == len(points):
            if way[0] in n[way[-1]] and len(way) > 2:
                out.append(way)
            return
        for q in sorted(n[way[-1]]):
            if q not in way:
                go(way + q)
    go(points[0])
    return out


def full_paths(points, lines):
    n, k = near(points, lines), 0
    pile = [points[0]]
    while pile:
        way = pile.pop()
        k += len(way) == len(points)
        pile += [way + q for q in n[way[-1]] if q not in way]
    return k


def pieces(points, lines):
    left, k = set(points), 0
    n = near(points, lines)
    while left:
        k += 1
        pile = [left.pop()]
        while pile:
            for q in n[pile.pop()] & left:
                left.discard(q)
                pile.append(q)
    return k


def marks(rope, lines):
    """The gaps of the rope with a mark from the left end and from the right end. Gap i lies between the places i and i + 1."""
    n = near(rope, lines)
    return {rope.index(q) for q in n[rope[0]]}, {rope.index(q) + 1 for q in n[rope[-1]]}


if __name__ == '__main__':
    points = OUT + MID + INN
    n = near(points, BRIDGES)
    assert len(points) == 20 and len(BRIDGES) == 30 and all(len(n[p]) == 3 for p in points)
    for way in (SPIRAL, TRIP):
        assert sorted(way) == sorted(points) and all(b in n[a] for a, b in zip(way, way[1:], strict=False))
    assert 'A' not in n['T'] and n['T'] == set('OPS') and 'A' in n[TRIP[-1]]
    trips = round_trips(points, BRIDGES)
    assert len(trips) == 60 and TRIP in trips and full_paths(points, BRIDGES) == 162
    assert 3 * 2 ** 18 == 786432 and 3 * 2 ** 28 == 805306368 and 3 * 2 ** 38 == 824633720832 and len(str(3 * 2 ** 98)) == 30 and 2 ** 10 == 1024
    # the four small maps: all numbers even or not, round trip or not
    facts = {k: (all(len(v) % 2 == 0 for v in near(*g).values()), bool(round_trips(*g))) for k, g in SMALL.items()}
    assert facts == dict(ring=(True, True), bow=(True, False), square=(False, True), star=(False, False))
    assert not round_trips(*HUTS) and pieces('abc', []) == 3
    # the rule of the pieces, on all graphs with 5 dots
    lines = [a + b for a, b in combinations('12345', 2)]
    for mask in range(1024):
        es = [e for i, e in enumerate(lines) if mask >> i & 1]
        yes = bool(round_trips('12345', es))
        for k in range(1, 5):
            for s in combinations('12345', k):
                rest = [p for p in '12345' if p not in s]
                if yes:
                    assert pieces(rest, [e for e in es if e[0] in rest and e[1] in rest]) <= k
        if min(len(v) for v in near('12345', es).values()) >= 3:
            assert yes
    # the map of Petersen passes the test of the pieces, and has no round trip
    five = [a + b for a, b in combinations('01234', 2)]
    name = dict(zip(five, 'abcdefghij', strict=True))
    petersen = [name[p] + name[q] for p, q in combinations(five, 2) if not set(p) & set(q)]
    assert len(petersen) == 15 and all(len(v) == 3 for v in near('abcdefghij', petersen).values()) and not round_trips('abcdefghij', petersen)
    for k in range(1, 10):
        for s in combinations('abcdefghij', k):
            rest = [p for p in 'abcdefghij' if p not in s]
            assert pieces(rest, [e for e in petersen if e[0] in rest and e[1] in rest]) <= k
    # Dirac's six
    assert all(len(v) == 3 for v in near(*SIX).values()) and marks(ROPE, SIX[1]) == ({1, 3, 4}, {5, 3, 2})
    assert RING in round_trips(*SIX)
    # half cannot be made smaller: five islands with two bridges each at least, and no round trip
    assert min(len(v) for v in near(*HUTS).values()) == 2
    # the questions: a cube has a round trip, and three landings with four huts have none
    cube = [format(i, '03b') for i in range(8)]
    names = dict(zip(cube, 'abcdefgh', strict=False))
    lines = [names[p] + names[q] for p, q in combinations(cube, 2) if sum(x != y for x, y in zip(p, q, strict=False)) == 1]
    assert round_trips('abcdefgh', lines) and not round_trips('LMRabcd', [p + q for p in 'LMR' for q in 'abcd'])
