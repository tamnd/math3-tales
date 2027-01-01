"""The numbers of tale 12.1: the book of prints, counted; the rule of the walk; a ferry that needs its last two places."""
import random
from collections import Counter
from fractions import Fraction as F
from itertools import product

PLACES = ('garden', 'tea', 'kite', 'orchard', 'ferry')
RING = PLACES[1:]
RULE = {'garden': {p: F(1, 2) if p == 'garden' else F(1, 8) for p in PLACES}}
for i, a in enumerate(RING):
    near = {p: F(1, 3) for p in ('garden', RING[(i + 1) % 4], RING[i - 1])}
    RULE[a] = near | {p: F(0) for p in PLACES if p not in near}


def walk(seed, nights, start='garden'):
    r, w = random.Random(seed), [start]
    for _ in range(nights):
        row = {b: float(x) for b, x in RULE[w[-1]].items() if x}
        w.append(r.choices(list(row), list(row.values()))[0])
    return w


BOOK = walk(24, 1200)  # 1201 mornings, so 1200 nights
FOLLOW = {a: [0] * 5 for a in PLACES}  # FOLLOW[a][j]: how often place j came after place a
for a, b in zip(BOOK, BOOK[1:], strict=False):
    FOLLOW[a][PLACES.index(b)] += 1
THREE = Counter(zip(BOOK, BOOK[1:], BOOK[2:], strict=False))


def before(a, here):
    """How often the walk was in a, then here, and how often the garden followed."""
    return sum(THREE[a, here, x] for x in PLACES), THREE[a, here, 'garden']


BORED = [before(a, 'garden') for a in PLACES]
FROM_TEA = [before(a, 'tea') for a in ('garden', 'kite', 'ferry')]


def path(places):
    chance = F(1)
    for a, b in zip(places, places[1:], strict=False):
        chance *= RULE[a][b]
    return chance


if __name__ == '__main__':
    assert len(BOOK) == 1201 and BOOK[-3:] == ['ferry', 'garden', 'garden']
    assert FOLLOW == {'garden': [235, 60, 62, 47, 66], 'tea': [57, 0, 66, 0, 66], 'kite': [59, 64, 0, 56, 0],
                      'orchard': [55, 0, 51, 0, 62], 'ferry': [64, 65, 0, 65, 0]}
    assert [sum(FOLLOW[a]) for a in PLACES] == [470, 189, 179, 168, 194] and BOOK.count('garden') == 471
    assert BORED == [(234, 113), (57, 30), (59, 32), (55, 29), (64, 31)] and FROM_TEA == [(60, 15), (64, 25), (65, 17)]
    assert sum(n for n, _ in BORED[1:]) == 235 and sum(k for _, k in BORED[1:]) == 122
    assert all(sum(row.values()) == 1 for row in RULE.values())
    assert path(['garden', 'garden', 'tea', 'kite']) == F(1, 48) and path(['garden', 'tea', 'orchard']) == 0
    # all walks of three nights together have the chance 1
    assert sum(path(('garden',) + w) for w in product(PLACES, repeat=3)) == 1
    # the ferry goes town, middle, far bank, middle, town ... : after the middle the place before decides all
    ferry = ['town', 'middle', 'far', 'middle'] * 30
    after = Counter((a, c) for a, b, c in zip(ferry, ferry[1:], ferry[2:], strict=False) if b == 'middle')
    assert set(after) == {('town', 'far'), ('far', 'town')}
    # a second look at the shares: a very long walk comes near the rule
    long = walk(1, 200000)
    pairs = Counter(zip(long, long[1:], strict=False))
    for a in PLACES:
        n = sum(pairs[a, b] for b in PLACES)
        assert all(abs(pairs[a, b] / n - float(RULE[a][b])) < .01 for b in PLACES)
    print('ok')
