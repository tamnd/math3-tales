"""The sums of D1 10.7: nine landings, two colours and one ring of five."""
from itertools import product

NAMES = ['Anchor', 'Barrel', 'Candle', 'Drum', 'Egg', 'Fork', 'Goose', 'Hat', 'Ink']
BRIDGES = [('Anchor', 'Barrel'), ('Anchor', 'Candle'), ('Barrel', 'Drum'), ('Barrel', 'Egg'), ('Candle', 'Egg'), ('Candle', 'Fork'),
           ('Drum', 'Goose'), ('Fork', 'Goose'), ('Egg', 'Hat'), ('Hat', 'Ink'), ('Goose', 'Hat')]
BAD = ('Goose', 'Hat')


def near(n, bridges):
    return sorted((set(b) - {n}).pop() for b in bridges if n in b)


def rings(start, bridges):
    """Distances from start, and for each island the one from which it was reached first."""
    far, back, queue = {start: 0}, {}, [start]
    for u in queue:
        for v in near(u, bridges):
            if v not in far:
                far[v], back[v] = far[u] + 1, u
                queue.append(v)
    return far, back


def paintings(names, bridges):
    return [c for c in (dict(zip(names, p, strict=True)) for p in product('RW', repeat=len(names))) if all(c[a] != c[b] for a, b in bridges)]


FAR, BACK = rings('Anchor', BRIDGES)
COLOUR = {n: 'RW'[d % 2] for n, d in FAR.items()}
RING = ['Barrel', 'Drum', 'Goose', 'Hat', 'Egg']
FERRY = ('ABCDEFGHIJ', ['AB', 'BC', 'CD', 'DA', 'EF', 'FG', 'HI'])
WAVE = [['Goose'], ['Drum', 'Fork'], ['Barrel', 'Candle'], ['Anchor', 'Egg'], ['Hat'], ['Ink']]


if __name__ == '__main__':
    assert len(NAMES) == 9 and len(BRIDGES) == 11
    assert FAR == dict(Anchor=0, Barrel=1, Candle=1, Drum=2, Egg=2, Fork=2, Goose=3, Hat=3, Ink=4)
    # the kinds of bridges in the table
    kinds = {}
    for a, b in BRIDGES:
        k = tuple(sorted((FAR[a], FAR[b])))
        kinds[k] = kinds.get(k, 0) + 1
    assert kinds == {(0, 1): 2, (1, 2): 4, (2, 3): 3, (3, 4): 1, (3, 3): 1}
    assert [b for b in BRIDGES if COLOUR[b[0]] == COLOUR[b[1]]] == [BAD]
    # the painting is forced: no painting with all eleven, exactly two with ten
    ten = [b for b in BRIDGES if b != BAD]
    assert paintings(NAMES, BRIDGES) == [] and len(paintings(NAMES, ten)) == 2
    assert all(c['Goose'] == c['Hat'] for c in paintings(NAMES, ten))
    # Oliver paints Goose again, and the change runs back through the ten bridges
    done = set()
    for i, row in enumerate(WAVE):
        assert all(rings('Goose', ten)[0][n] == i for n in row)
        done |= set(row)
    assert done == set(NAMES) and near('Goose', ten) == ['Drum', 'Fork']
    # the two threads meet at Barrel
    assert [BACK['Goose'], BACK['Drum'], BACK['Hat'], BACK['Egg']] == ['Drum', 'Barrel', 'Egg', 'Barrel']
    assert near('Goose', ten) == ['Drum', 'Fork'] and [n for n in near('Egg', ten) if FAR[n] == 1] == ['Barrel', 'Candle']
    walls = {frozenset(b) for b in BRIDGES}
    assert all(frozenset(p) in walls for p in zip(RING, RING[1:] + RING[:1], strict=True)) and len(RING) == 2 * (3 - 1) + 1
    # a round of four fits
    assert all(frozenset(p) in walls for p in ['Anchor Barrel'.split(), 'Barrel Egg'.split(), 'Egg Candle'.split(), 'Candle Anchor'.split()])
    # no round of three: no two neighbours have a common neighbour
    assert not any(set(near(a, BRIDGES)) & set(near(b, BRIDGES)) for a, b in BRIDGES)
    # the small island Comma: ten islands, twelve bridges, two paintings
    mended = [*ten, ('Goose', 'Comma'), ('Comma', 'Hat')]
    good = paintings([*NAMES, 'Comma'], mended)
    assert len(mended) == 12 and len(good) == 2 and [c for c in good if c['Anchor'] == 'R'][0]['Comma'] == 'R'
    # the ferry stops of 10.2: four pieces, 2^4 = 16 paintings
    assert len(paintings(*FERRY)) == 16 == 2 ** 4
    # question 1: rings of 28 and 29; question 2: four islands, all joined but for one bridge; question 3: the inner islands
    assert paintings('123', ['12', '23', '31']) == [] and paintings('1234', ['12', '23', '34', '41', '13']) == []
    inner = 'Boat Net,Net Fish,Fish Salt,Salt Boat,Fish Bell,Bell Kite,Kite Fish,Bell Shell,Kite Moss,Moss Goat,Goat Mill,Mill Lamp,Lamp Moss'
    inner = [tuple(b.split()) for b in inner.split(',')]
    who = sorted({n for b in inner for n in b})
    assert paintings(who, inner) == []
    far = rings('Fish', inner)[0]
    assert far['Bell'] == far['Kite'] == 1
    left = [b for b in inner if b != ('Bell', 'Kite')]
    assert len(paintings(who, left)) == 2
    # one bridge taken away mends it exactly for the three bridges of the ring Fish, Bell, Kite
    assert [b for b in inner if paintings(who, [c for c in inner if c != b])] == [('Fish', 'Bell'), ('Bell', 'Kite'), ('Kite', 'Fish')]
    # a corner of 10.6: A B C D E is a ring of five
    assert paintings('ABCDE', ['AB', 'BC', 'CD', 'DE', 'EA']) == []
