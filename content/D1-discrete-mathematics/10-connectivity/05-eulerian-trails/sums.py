"""The numbers of D1 10.5: the seven bridges of the old town, the stones, and the walk over each bridge once."""
from itertools import combinations

BRIDGES = dict(a='MU', b='MU', c='ML', d='ML', e='MG', f='GU', g='GL')   # Market, Upper Bank, Lower Bank, Garden
EIGHT = BRIDGES | dict(h='UL')                                           # h: the stones
REPORTS = [('M', 'abcdef', 'g'), ('L', 'cdgeab', 'f'), ('U', 'acgfbd', 'e')]
OLIVER, FIRST, RING, WALK = ('U', 'abhcdgf'), ('M', 'efacg'), ('M', 'bhd'), ('M', 'bhdefacg')


def places(start, names, bridges=EIGHT):
    """The places of a walk that starts at a place and takes the bridges in this order."""
    at = [start]
    for n in names:
        ends = bridges[n]
        assert at[-1] in ends, (at, n)
        at.append(ends[1] if ends[0] == at[-1] else ends[0])
    return ''.join(at)


def numbers(bridges):
    return {p: sum(p in e for e in bridges.values()) for p in 'MULG'}


def trails(bridges, start):
    """All walks from start that repeat no bridge and cannot go on."""
    out = []

    def go(at, used):
        free = [n for n in bridges if n not in used and at in bridges[n]]
        if not free:
            out.append((at, used))
        for n in free:
            e = bridges[n]
            go(e[1] if e[0] == at else e[0], used + n)
    go(start, '')
    return out


if __name__ == '__main__':
    assert numbers(BRIDGES) == dict(M=5, U=3, L=3, G=3) and numbers(EIGHT) == dict(M=5, U=4, L=4, G=3)
    # seven bridges: no walk has all of them, the best ones have six
    best = [len(w) for p in 'MULG' for _, w in trails(BRIDGES, p)]
    assert max(best) == 6
    for start, names, left in REPORTS:
        assert sorted(names + left) == sorted(BRIDGES) and len(places(start, names, BRIDGES)) == 7
    assert [places(s, n) for s, n, _ in REPORTS] == ['MUMLMGU', 'LMLGMUM', 'UMLGUML']
    # eight: the walks with all of them join Market and Garden
    ends = {(p, q) for p in 'MULG' for q, w in trails(EIGHT, p) if len(w) == 8}
    assert ends == {('M', 'G'), ('G', 'M')}
    # from the Market one can only get stuck at the Garden, and from the Upper Bank Oliver gets stuck with e left
    assert {q for q, _ in trails(EIGHT, 'M')} == {'G'} and {q for q, _ in trails(EIGHT, 'G')} == {'M'}
    assert places(*OLIVER) == 'UMULMLGU' and set(EIGHT) - set(OLIVER[1]) == {'e'} and (OLIVER[1] and ('U', OLIVER[1]) in trails(EIGHT, 'U'))
    assert places(*FIRST) == 'MGUMLG' and ('G', 'efacg') in trails(EIGHT, 'M')
    assert set(EIGHT) - set(FIRST[1]) == set(RING[1]) and places(*RING) == 'MULM'
    assert numbers({n: EIGHT[n] for n in RING[1]}) == dict(M=2, U=2, L=2, G=0)
    assert places(*WALK) == 'MULMGUMLG' and sorted(WALK[1]) == sorted(EIGHT)
    # the rule, on all graphs with 5 dots: all lines in one piece and at most two odd dots
    pairs = list(combinations(range(5), 2))
    for mask in range(1, 1024):
        es = {str(i): e for i, e in enumerate(pairs) if mask >> i & 1}
        odd = [p for p in range(5) if sum(p in e for e in es.values()) % 2]
        piece = {next(iter(es.values()))[0]}
        for _ in range(5):
            piece |= {q for e in es.values() if set(e) & piece for q in e}
        one = all(e[0] in piece for e in es.values())
        assert len(odd) % 2 == 0
        if len(es) <= 7:
            found = {(p, q) for p in range(5) for q, w in trails(es, p) if len(w) == len(es)}
            assert bool(found) == (one and len(odd) <= 2)
            if found:
                touched = {q for e in es.values() for q in e}
                assert found == ({(p, p) for p in touched} if not odd else {tuple(odd), tuple(odd[::-1])})
    # two walks are enough for the seven bridges
    assert places('M', 'abcdef') and places('G', 'g') and len(set('abcdef' + 'g')) == 7
