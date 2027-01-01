"""The numbers of tale 12.7: how fast the last print is forgotten, and when two paper tigers meet."""
import random
from fractions import Fraction as F
from itertools import combinations

PLACES = ('garden', 'tea', 'kite', 'orchard', 'ferry')
RING = PLACES[1:]
RULE = {'garden': {p: F(1, 2) if p == 'garden' else F(1, 8) for p in PLACES}}
for i, a in enumerate(RING):
    near = {p: F(1, 3) for p in ('garden', RING[(i + 1) % 4], RING[i - 1])}
    RULE[a] = near | {p: F(0) for p in PLACES if p not in near}
TIN = {a: {p: F(1, 2) if p in (RING[(i + 1) % 4], RING[i - 1]) else F(0) for p in RING} for i, a in enumerate(RING)}
WEIGHTS = {p: F(2, 5) if p == 'garden' else F(3, 20) for p in PLACES}


def at(place, rule=RULE):
    return {p: F(p == place) for p in rule}


def night(row, rule=RULE):
    return {q: sum(row[p] * rule[p][q] for p in rule) for q in rule}


def rows(row, n, rule=RULE):
    out = [row]
    for _ in range(n):
        out.append(night(out[-1], rule))
    return out


def lead(a, b):
    """The largest difference between two rows of chances in any bet."""
    return sum(abs(a[p] - b[p]) for p in a) / 2


def meet(p, q, rule=RULE):
    """The chance that two tigers at p and q are at the same place after the next night."""
    return sum(rule[p][r] * rule[q][r] for r in rule)


def apart(one, two, n, rule=RULE):
    """The chances that two tigers with their own coins have not met yet after 0, 1, ..., n nights."""
    now = {(p, q): one[p] * two[q] for p in rule for q in rule if p != q}
    out = [sum(now.values())]
    for _ in range(n):
        then = {}
        for (p, q), x in now.items():
            for r, y in rule[p].items():
                for u, z in rule[q].items():
                    if r != u and x * y * z:
                        then[r, u] = then.get((r, u), 0) + x * y * z
        now = then
        out.append(sum(now.values()))
    return out


def pair(seed, one, two):
    """One run of two paper tigers until they meet."""
    r, a, b = random.Random(seed), [one], [two]
    while a[-1] != b[-1]:
        for path in (a, b):
            path.append(r.choices(PLACES, [float(RULE[path[-1]][p]) for p in PLACES])[0])
    return a, b


N = 10
FROM_GARDEN = [lead(x, WEIGHTS) for x in rows(at('garden'), N)]
FROM_TEA = [lead(x, WEIGHTS) for x in rows(at('tea'), N)]
APART = apart(at('garden'), WEIGHTS, N)
RUN = pair(37, 'garden', 'orchard')

if __name__ == '__main__':
    assert night(WEIGHTS) == WEIGHTS
    tuesday = night(at('garden'))
    bets = [(abs(sum(tuesday[p] for p in b) - sum(WEIGHTS[p] for p in b)), b) for k in range(6) for b in combinations(PLACES, k)]
    assert len(bets) == 32 and max(bets)[0] == F(1, 10) == lead(tuesday, WEIGHTS)
    for x, y in ((at('garden'), WEIGHTS), (tuesday, at('tea'))):      # the formula and all 32 bets
        assert lead(x, y) == max(abs(sum(x[p] - y[p] for p in b)) for k in range(6) for b in combinations(PLACES, k))
    assert FROM_GARDEN[9] < F(1, 16 * 10 ** 6) and [round(float(x), 2) for x in FROM_TEA[2:4]] == [.23, .15]
    assert [round(float(x), 2) for x in APART[1:4]] == [.45, .35, .27]
    assert FROM_GARDEN[:5] == [F(3, 5), F(1, 10), F(1, 60), F(1, 360), F(1, 2160)]
    assert all(b == a / 6 for a, b in zip(FROM_GARDEN, FROM_GARDEN[1:], strict=False))
    assert meet('garden', 'tea') == F(1, 4) and meet('tea', 'kite') == F(1, 9) and meet('tea', 'orchard') == F(1, 3)
    assert min(meet(p, q) for p in PLACES for q in PLACES if p != q) == F(1, 9)
    assert all(FROM_GARDEN[n] <= APART[n] <= F(8, 9) ** n for n in range(N + 1))
    assert set(apart(at('tea', TIN), at('kite', TIN), 20, TIN)) == {1}
    assert RUN == (['garden', 'kite', 'tea', 'ferry', 'tea'], ['orchard', 'garden', 'orchard', 'kite', 'tea'])
    assert all(RULE[p][q] for path in RUN for p, q in zip(path, path[1:], strict=False))
    # a second way for the chance not to have met: many runs with a fixed start
    r, late = random.Random(3), 0
    for _ in range(20000):
        a, b = 'garden', r.choices(PLACES, [float(x) for x in WEIGHTS.values()])[0]
        for _ in range(3):
            if a != b:
                a, b = (r.choices(PLACES, [float(RULE[c][x]) for x in PLACES])[0] for c in (a, b))
        late += a != b
    assert abs(late / 20000 - float(APART[3])) < .01
    for n in (1, 2, 3, 6, 9):
        print(n, 'garden', round(float(FROM_GARDEN[n]), 8), 'tea', round(float(FROM_TEA[n]), 4),
              'apart', round(float(APART[n]), 4), '(8/9)^n', round((8 / 9) ** n, 4))
    print('at the start', float(FROM_TEA[0]), float(APART[0]), '30 nights', round((8 / 9) ** 30, 4), ' ok')
