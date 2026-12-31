"""The numbers of tale 12.6: forty beans on five saucers, and the weights that one night does not change."""
import random
from fractions import Fraction as F

PLACES = ('garden', 'tea', 'kite', 'orchard', 'ferry')
RING = PLACES[1:]
RULE = {'garden': {p: F(1, 2) if p == 'garden' else F(1, 8) for p in PLACES}}
for i, a in enumerate(RING):
    near = {p: F(1, 3) for p in ('garden', RING[(i + 1) % 4], RING[i - 1])}
    RULE[a] = near | {p: F(0) for p in PLACES if p not in near}
TIN = {a: {p: F(1, 2) if p in (RING[(i + 1) % 4], RING[i - 1]) else F(0) for p in RING} for i, a in enumerate(RING)}
BOARD = {'gate': {'stairs': F(1, 2), 'pond': F(1, 2)}, 'stairs': {'gate': F(1, 3), 'stairs': F(1, 3), 'cake': F(1, 3)},
         'pond': {'boat': F(1)}, 'boat': {'pond': F(1, 2), 'boat': F(1, 2)}, 'cake': {'cake': F(1)}}
STAYS = dict(zip(PLACES, (F(16), F(6), F(6), F(6), F(6)), strict=True))


def night(beans, rule=RULE):
    """The beans on each saucer after one night."""
    return {q: sum(beans[p] * rule[p].get(q, 0) for p in rule) for q in rule}


def nights(beans, n):
    """The heaps from now until n nights later."""
    out = [beans]
    for _ in range(n):
        out.append(night(out[-1]))
    return out


MOVES = {p: {q: STAYS[p] * x for q, x in RULE[p].items()} for p in RULE}
START = nights({p: F(40 * (p == 'garden')) for p in PLACES}, 4)
EQUAL = nights(dict.fromkeys(PLACES, F(8)), 1)
MEAN = {p: 40 / x for p, x in STAYS.items()}


def book(seed=24, count=1200):
    """The book of tale 12.1 once more."""
    r, w = random.Random(seed), ['garden']
    for _ in range(count):
        row = {b: float(x) for b, x in RULE[w[-1]].items() if x}
        w.append(r.choices(list(row), list(row.values()))[0])
    return w


def back(rule, goal, rounds=4000):
    """The mean time until the return to the goal: add the chances not to be back yet."""
    beans, total = {p: float(p == goal) for p in rule}, 0.0
    for _ in range(rounds):
        total += sum(beans.values())
        beans = {q: sum(beans[p] * float(rule[p].get(q, 0)) for p in rule) for q in rule}
        beans[goal] = 0.0
    return total


if __name__ == '__main__':
    assert night(STAYS) == STAYS and sum(STAYS.values()) == 40
    assert all(x.denominator == 1 for row in MOVES.values() for x in row.values())
    assert MOVES['garden']['garden'] == 8 and sum(x for p, row in MOVES.items() for q, x in row.items() if p != q) == 32
    assert EQUAL[1]['garden'] == F(44, 3) and EQUAL[1]['tea'] == F(19, 3)
    assert [h['garden'] for h in START] == [40, 20, F(50, 3), F(145, 9), F(865, 54)] and START[1]['tea'] == 5
    assert [h['garden'] - 16 for h in START] == [24, 4, F(2, 3), F(1, 9), F(1, 54)]
    assert MEAN['garden'] == F(5, 2) and MEAN['tea'] == F(20, 3)
    assert all(abs(back(RULE, p) - float(MEAN[p])) < 1e-9 for p in PLACES)      # the second way
    assert 16 + 8 * 3 == 40
    w = book()
    for p in PLACES:
        seen = [i for i, q in enumerate(w) if q == p]
        print(p, len(seen), len(seen) / 1201, 'mean return', round((seen[-1] - seen[0]) / (len(seen) - 1), 2))
    even = dict.fromkeys(RING, F(10))
    assert night(even, TIN) == even
    assert night({'tea': F(40), 'kite': F(0), 'orchard': F(0), 'ferry': F(0)}, TIN) == {'tea': 0, 'kite': 20, 'orchard': 0, 'ferry': 20}
    zero = dict.fromkeys(BOARD, F(0))
    for own in ({'cake': F(1)}, {'pond': F(1, 3), 'boat': F(2, 3)}, {'pond': F(1, 6), 'boat': F(1, 3), 'cake': F(1, 2)}):
        assert night(zero | own, BOARD) == zero | own
    cake = {'pond': F(5), 'boat': F(10), 'cake': F(25)}
    assert night(zero | cake, BOARD) == zero | cake
    print('ok')
