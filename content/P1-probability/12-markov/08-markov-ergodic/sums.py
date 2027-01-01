"""The numbers of tale 12.8: shares in one long walk, the film run backward, and 125 plans for a bowl of milk."""
import random
from fractions import Fraction as F
from itertools import product

PLACES = ('garden', 'tea', 'kite', 'orchard', 'ferry')
RING = PLACES[1:]
RULE = {'garden': {p: F(1, 2) if p == 'garden' else F(1, 8) for p in PLACES}}
for i, a in enumerate(RING):
    near = {p: F(1, 3) for p in ('garden', RING[(i + 1) % 4], RING[i - 1])}
    RULE[a] = near | {p: F(0) for p in PLACES if p not in near}
STAYS = {p: F(16) if p == 'garden' else F(6) for p in PLACES}       # 40 beans in the long run


def night(beans):
    return {q: sum(beans[p] * RULE[p][q] for p in PLACES) for q in PLACES}


def take(plan, beans=None):
    """Lay the beans out for the first night. On each night take away those at the bowl, then let the others walk.

    Give back the beans taken on each night, and the heaps that are left after each of them."""
    beans, taken, left = dict(STAYS if beans is None else beans), [], []
    for n, bowl in enumerate(plan):
        if n:
            beans = night(beans)
        taken.append(beans[bowl])
        beans = beans | {bowl: F(0)}
        left.append(beans)
    return taken, left


def meets(plan, beans=None):
    beans = STAYS if beans is None else beans
    return sum(take(plan, beans)[0]) / sum(beans.values())


PLANS = {plan: meets(plan) for plan in product(PLACES, repeat=3)}


def best(gardens):
    """The largest chance among the plans with so many evenings in the garden, and all plans that reach it."""
    some = {p: x for p, x in PLANS.items() if p.count('garden') == gardens}
    top = max(some.values())
    return top, [p for p, x in some.items() if x == top]


def path(*places):
    """The chance of a path in the long run."""
    out = STAYS[places[0]] / 40
    for a, b in zip(places, places[1:], strict=False):
        out *= RULE[a][b]
    return out


def book(seed=24, count=1200):
    r, w = random.Random(seed), ['garden']
    for _ in range(count):
        row = {b: float(x) for b, x in RULE[w[-1]].items() if x}
        w.append(r.choices(list(row), list(row.values()))[0])
    return w


BOOK = book()
SHARE = {n: BOOK[:n].count('garden') for n in (10, 100, 400, 1201)}

if __name__ == '__main__':
    print({n: (k, round(k / n, 3)) for n, k in SHARE.items()})
    assert night(STAYS) == STAYS
    g = ('garden',) * 3
    taken, left = take(g)
    assert taken == [16, 8, F(16, 3)] and left[0]['tea'] == 6 and left[1]['tea'] == 4 and left[2]['tea'] == F(8, 3)
    assert PLANS[g] == max(PLANS.values()) == F(11, 15) and meets(g[:2]) == F(3, 5)
    assert [p for p, x in PLANS.items() if x == F(11, 15)] == [g]
    for k in (3, 2, 1, 0):
        print(k, best(k)[0], float(best(k)[0]), best(k)[1][:9], len(best(k)[1]))
    assert take(('kite', 'garden', 'garden'))[0] == [6, 14, F(20, 3)] and take(('garden', 'garden', 'kite'))[0] == [16, 8, F(8, 3)]
    assert meets(('kite', 'garden', 'garden')) == meets(('garden', 'garden', 'kite')) == F(2, 3)
    assert all(PLANS[p] == PLANS[p[::-1]] for p in PLANS) and all(path(*p) == path(*p[::-1]) for p in product(PLACES, repeat=4))
    assert take(('garden', 'kite', 'garden'))[0] == [16, 4, 8] and PLANS['garden', 'kite', 'garden'] == F(7, 10)
    assert len([p for p in PLANS if 'garden' not in p]) == 64 and len(set(PLANS.values())) == 10
    assert path('tea', 'ferry', 'orchard') == path('orchard', 'ferry', 'tea') > 0
    assert path('garden', 'tea', 'kite') == path('kite', 'tea', 'garden') == F(1, 60)
    for p in PLANS:                                                 # the second way: add all paths that meet the bowl
        assert PLANS[p] == sum(path(*w) for w in product(PLACES, repeat=3) if any(a == b for a, b in zip(p, w, strict=False)))
    print('worst', min(PLANS.values()), float(min(PLANS.values())),
          [p for p, x in PLANS.items() if x == min(PLANS.values())][:3], 'values', len(set(PLANS.values())))
    print('tea, garden, kite', PLANS['tea', 'garden', 'kite'], 'garden, tea, kite', PLANS['garden', 'tea', 'kite'],
          'garden kite orchard', PLANS['garden', 'kite', 'orchard'])
    seen = night({p: F(p == 'garden') for p in PLACES})
    assert meets(g, seen) == F(7, 9) and max(meets(p, seen) for p in PLANS) == F(7, 9)
    assert 1 - F(3, 5) ** 3 == F(98, 125)
    print(sorted({float(x) for x in PLANS.values()}), 'ok')
