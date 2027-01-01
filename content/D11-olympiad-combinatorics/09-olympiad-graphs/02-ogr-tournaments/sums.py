"""The numbers of tale 9.2: five wrestlers, ten fights, and who has an answer for everybody."""
from collections import Counter
from itertools import combinations, product
from math import comb

NAMES = ('magnus', 'baker', 'sailor', 'gardener', 'tailor')
BEAT = {'magnus': {'baker', 'sailor', 'gardener'}, 'baker': {'sailor', 'tailor'}, 'sailor': {'gardener'},
        'gardener': {'baker', 'tailor'}, 'tailor': {'magnus', 'sailor'}}
WINS = {n: len(BEAT[n]) for n in NAMES}
ARRIVAL = ('tailor', 'gardener', 'magnus', 'sailor', 'baker')


def reach(beat, v):
    """All whom v has an answer for: beaten, or beaten by somebody whom v has beaten."""
    return beat[v] | {x for u in beat[v] for x in beat[u]} - {v}


def kings(beat):
    return [v for v in beat if reach(beat, v) | {v} == set(beat)]


def row(beat, arrival):
    """Each newcomer stands in front of the first one whom he has beaten, or at the end."""
    out, steps = [], []
    for v in arrival:
        place = next((i for i, u in enumerate(out) if u in beat[v]), len(out))
        out.insert(place, v)
        steps.append(tuple(out))
    return steps


def boards(n):
    pairs = list(combinations(range(n), 2))
    for r in product((0, 1), repeat=len(pairs)):
        beat = {v: set() for v in range(n)}
        for (a, b), x in zip(pairs, r, strict=False):
            beat[a if x else b].add(b if x else a)
        yield beat


if __name__ == '__main__':
    assert all((a in BEAT[b]) != (b in BEAT[a]) for a, b in combinations(NAMES, 2))
    assert WINS == dict(magnus=3, baker=2, sailor=1, gardener=2, tailor=2) and sum(WINS.values()) == comb(5, 2) == 10
    assert set(kings(BEAT)) == set(NAMES) - {'sailor'} and reach(BEAT, 'sailor') == {'gardener', 'baker', 'tailor'}
    # Oliver's way up: each one was beaten by the next
    way = ['sailor', 'magnus', 'tailor', 'baker', 'magnus']
    assert all(a in BEAT[b] for a, b in zip(way, way[1:], strict=False))
    # three kings in turn, as in the reason of the text
    assert [n for n in NAMES if 'magnus' in BEAT[n]] == ['tailor']
    assert [n for n in NAMES if 'tailor' in BEAT[n]] == ['baker', 'gardener'] and 'baker' in BEAT['gardener']
    def next_king(k):
        group = [n for n in NAMES if k in BEAT[n]]
        return max(group, key=lambda n: len(BEAT[n] & set(group)))
    assert [next_king('magnus'), next_king('tailor')] == ['tailor', 'gardener']
    steps = row(BEAT, ARRIVAL)
    assert steps[2] == ('magnus', 'gardener', 'tailor') and steps[3] == ('magnus', 'sailor', 'gardener', 'tailor')
    assert steps[-1] == ('magnus', 'baker', 'sailor', 'gardener', 'tailor') and 'magnus' in BEAT['tailor']
    assert all(b in BEAT[a] for a, b in zip(steps[-1], steps[-1][1:], strict=False))
    # all 1,024 boards
    count, all_two = Counter(), 0
    for beat in boards(5):
        k, most = kings(beat), max(map(len, beat.values()))
        assert all(v in k for v in beat if len(beat[v]) == most)
        count[len(k)] += 1
        r = row(beat, range(5))[-1]
        assert all(b in beat[a] for a, b in zip(r, r[1:], strict=False))
        if all(len(beat[v]) == 2 for v in beat):
            all_two += 1
            assert len(k) == 5
    assert count == {1: 320, 3: 520, 4: 120, 5: 64} and sum(count.values()) == 2 ** 10 == 1024 and all_two == 24
    assert all(len(kings(b)) not in (0, 2) for n in (1, 2, 3, 4, 5) for b in boards(n))
    ring = {i: {(i + 1) % 5, (i + 2) % 5} for i in range(5)}
    assert len(kings(ring)) == 5
    assert row(BEAT, ('baker', 'tailor', 'sailor', 'gardener', 'magnus'))[-1] == ('magnus', 'gardener', 'baker', 'tailor', 'sailor')
    assert 'sailor' in kings(BEAT | {'magnus': {'baker', 'gardener'}, 'sailor': {'gardener', 'magnus'}})
    # the questions: four wrestlers never give four kings; five with one draw can have no answer
    assert all(len(kings(b)) < 4 for b in boards(4))
