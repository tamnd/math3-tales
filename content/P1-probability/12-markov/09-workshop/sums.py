"""The numbers of the workshop of chapter 12: three bowls after a print, two walks through a pack of cards, a coin with patience, and eight puzzles."""
import random
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb

PLACES = ('garden', 'tea', 'kite', 'orchard', 'ferry')
RING = PLACES[1:]
RULE = {'garden': {p: F(1, 2) if p == 'garden' else F(1, 8) for p in PLACES}}
for i, a in enumerate(RING):
    near = {p: F(1, 3) for p in ('garden', RING[(i + 1) % 4], RING[i - 1])}
    RULE[a] = {p: near.get(p, F(0)) for p in PLACES}
WEIGHTS = {p: F(2, 5) if p == 'garden' else F(3, 20) for p in PLACES}
PLANS = tuple(product(PLACES, repeat=3))


def night(row, rule=RULE):
    return {q: sum(row[p] * rule[p].get(q, 0) for p in row) for q in row}


def after(place):
    """The five chances for tonight, if this morning the print was at this place. None: nobody knows a print."""
    return dict(WEIGHTS) if place is None else dict(RULE[place])


def meets(plan, row):
    """The chance to meet the tiger on each of the evenings for the first time."""
    out = []
    for n, bowl in enumerate(plan):
        row = night(row) if n else row
        out.append(row[bowl])
        row = row | {bowl: F(0)}
    return out


def best(place):
    chances = {p: sum(meets(p, after(place))) for p in PLANS}
    top = max(chances.values())
    return top, [p for p, x in chances.items() if x == top], chances


def looking(nights):
    """The best chances with so many evenings, if one sees each print and may choose the place each evening anew."""
    value = {p: F(0) for p in PLACES}
    for _ in range(nights):
        value = {p: max(RULE[p][b] + sum(RULE[p][q] * value[q] for q in PLACES if q != b) for b in PLACES) for p in PLACES}
    return value


# The cards: an ace counts 1, and jack, queen and king count 5.
PACK = [min(v, 10) if v <= 10 else 5 for v in range(1, 14)] * 4
FACE = ['A', *map(str, range(2, 11)), 'J', 'Q', 'K']


def row_of_cards(seed):
    pack = [(v, s) for s in range(4) for v in range(13)]
    random.Random(seed).shuffle(pack)
    return pack


def walk(steps, start):
    """The numbers (from 1) of the cards that a walk touches."""
    out = [start]
    while out[-1] + steps[out[-1] - 1] <= len(steps):
        out.append(out[-1] + steps[out[-1] - 1])
    return out


ROW = row_of_cards(12)
STEPS = [PACK[v] for v, _ in ROW]


def rows(count, seed, court=5):
    """In how many of the rows two walks, from card 1 and from card 6, end at the same card."""
    r, hits = random.Random(seed), 0
    pack = [court if v == 5 and k % 13 > 9 else v for k, v in enumerate(PACK)]
    for _ in range(count):
        r.shuffle(pack)
        hits += walk(pack, 1)[-1] == walk(pack, 6)[-1]
    return hits


def out_still(n):
    """The chance that a fair walk on the street has not been home during the first n flights."""
    return F(comb(2 * (n // 2), n // 2), 4 ** (n // 2))


def patience(n):
    """The mean number of throws until the bean is home, if one stops after n throws in any case."""
    return sum(out_still(k) for k in range(n))


def twenty(seed=12, cap=64):
    r, out = random.Random(seed), []
    for _ in range(20):
        at = n = 0
        while n < cap and (n == 0 or at):
            at, n = at + r.choice((1, -1)), n + 1
        out.append((n, at == 0))
    return out


def month(start, r, nights=30):
    """Thirty nights of a paper tiger, after a print at `start`."""
    out = []
    for _ in range(nights):
        row = RULE[out[-1] if out else start]
        out.append(r.choices(list(row), [float(x) for x in row.values()])[0])
    return out


def solve(rule, home):
    """The mean number of steps from each place to `home` (0 there), by elimination with fractions."""
    names = [p for p in rule if p != home]
    m = [[F(p == q) - rule[p].get(q, 0) for q in names] + [F(1)] for p in names]
    for i in range(len(m)):
        k = next(k for k in range(i, len(m)) if m[k][i])
        m[i], m[k] = m[k], m[i]
        m[i] = [x / m[i][i] for x in m[i]]
        for j in range(len(m)):
            if j != i and m[j][i]:
                m[j] = [x - m[j][i] * y for x, y in zip(m[j], m[i], strict=False)]
    return {p: r[-1] for p, r in zip(names, m, strict=False)} | {home: F(0)}


def back(rule, home):
    """The mean number of steps from home to home."""
    k = solve(rule, home)
    return 1 + sum(x * k[q] for q, x in rule[home].items())


def board(moves):
    """A chess piece that takes each of its moves with the same chance. Moves are steps of one field or runs."""
    rule = {}
    for x, y in product(range(8), repeat=2):
        to = [(x + a, y + b) for a, b in moves if 0 <= x + a < 8 and 0 <= y + b < 8]
        rule[x, y] = {q: F(1, len(to)) for q in to}
    return rule


KNIGHT = [(a, b) for a in (-2, -1, 1, 2) for b in (-2, -1, 1, 2) if abs(a) != abs(b)]
KING = [(a, b) for a in (-1, 0, 1) for b in (-1, 0, 1) if a or b]
ROOK = [(a, 0) for a in range(-7, 8) if a] + [(0, a) for a in range(-7, 8) if a]


if __name__ == '__main__':
    # the three bowls
    top, plans, chances = best('tea')
    ggg = ('garden',) * 3
    assert top == F(20, 27) and set(plans) == {('garden', 'tea', 'garden'), ('garden', 'orchard', 'garden'),
                                              ('kite', 'garden', 'garden'), ('ferry', 'garden', 'garden')}
    assert meets(ggg, after('tea')) == [F(1, 3), F(2, 9), F(4, 27)] and chances[ggg] == F(19, 27) == F(152, 216) and min(chances.values()) == F(5, 48)
    assert meets(('kite', 'garden', 'garden'), after('tea')) == [F(1, 3), F(5, 18), F(7, 54)]
    assert meets(('garden', 'tea', 'garden'), after('tea')) == [F(1, 3), F(2, 9), F(5, 27)]
    assert best('garden')[:2] == (F(7, 9), [ggg]) and best(None)[:2] == (F(11, 15), [ggg])
    for place in ('tea', 'garden', None):                              # the second way: add all walks that meet a bowl
        row, chances = after(place), best(place)[2]
        for p in PLANS:
            assert chances[p] == sum(row[a] * RULE[a][b] * RULE[b][c] for a, b, c in PLANS if (a == p[0]) or (b == p[1]) or (c == p[2]))
    # the cards
    ways = [walk(STEPS, k) for k in range(1, 11)]
    assert all(24 in w and w[w.index(24):] == [24, 28, 30, 40, 44, 45, 50] for w in ways) and sum(PACK) == 280
    print('row', [FACE[v] for v, _ in ROW], ways[0], ways[5])
    print('rows', rows(10000, 1), rows(10000, 1, 10), 52 / (280 / 52), (1 - 52 / 280) ** 9)
    assert (rows(10000, 1), rows(10000, 1, 10)) == (8749, 6896)
    r, pack, all_ten = random.Random(1), list(PACK), 0
    for _ in range(10000):
        r.shuffle(pack)
        all_ten += len({walk(pack, k)[-1] for k in range(1, 11)}) == 1
    print('all ten starts', all_ten)
    # the coin
    print('patience', {n: round(float(patience(n)), 2) for n in (4, 16, 64, 256, 1024)}, float(out_still(64)), twenty(), sum(n for n, _ in twenty()) / 20)
    assert patience(4) == 3 and [round(float(out_still(n)), 2) for n in (16, 64, 256)] == [.2, .1, .05]
    row, mean = {0: F(1)}, F(0)                                        # the second way: let the walk run, home takes away
    for _ in range(64):
        mean += sum(row.values())
        new = {}
        for x, c in row.items():
            for y in (x - 1, x + 1):
                new[y] = new.get(y, 0) + c / 2
        row = {x: c for x, c in new.items() if x}
    assert mean == patience(64)
    # the puzzles
    cup = {'tea': {'tea': F(2, 3), 'cocoa': F(1, 3)}, 'cocoa': {'tea': F(1), 'cocoa': F(0)}}
    two = night({'tea': F(0), 'cocoa': F(1)}, cup)
    two = night(two, cup)
    assert two['cocoa'] == F(1, 3) and night(two, cup)['cocoa'] == F(2, 9) and back(cup, 'cocoa') == 4
    assert night({'tea': F(3, 4), 'cocoa': F(1, 4)}, cup) == {'tea': F(3, 4), 'cocoa': F(1, 4)}
    assert [n for n in range(1, 60) if not any((n - 3 * a) % 5 == 0 and n >= 3 * a for a in range(20))] == [1, 2, 4, 7]
    ht = {'': {'': F(1, 2), 'H': F(1, 2)}, 'H': {'H': F(1, 2), 'HT': F(1, 2)}, 'HT': {'HT': F(1)}}
    hh = {'': {'': F(1, 2), 'H': F(1, 2)}, 'H': {'': F(1, 2), 'HH': F(1, 2)}, 'HH': {'HH': F(1)}}
    assert solve(ht, 'HT')[''] == 4 and solve(ht, 'HT')['H'] == 2 and solve(hh, 'HH')[''] == 6
    one = {p: x for p, x in RULE['tea'].items() if p != 'tea'}
    then = night(one | {'tea': F(0)})
    assert sum(one.values()) == 1 and then['tea'] == F(19, 72)
    assert [72 * then[p] for p in PLACES] == [28, 19, 3, 19, 3]
    later = night(then | {'tea': F(0)})['tea'] / (1 - then['tea'])
    assert later == F(11, 106)
    print('tea house again', float(F(19, 72)), float(later))
    for moves, corner, all_moves in ((KNIGHT, 2, 336), (KING, 3, 420), (ROOK, 14, 896)):
        rule = board(moves)
        if moves is KNIGHT:
            assert sorted(Counter(len(x) for x in rule.values()).items()) == [(2, 4), (3, 8), (4, 20), (6, 16), (8, 16)]
        assert len(rule[0, 0]) == corner and sum(len(x) for x in rule.values()) == all_moves and back(rule, (0, 0)) == F(all_moves, corner)
    assert (F(336, 2), F(420, 3), F(896, 14)) == (168, 140, 64)
    for n in (4, 10):
        street = {i: {1: F(1)} if i == 0 else {n - 1: F(1)} if i == n else {i - 1: F(1, 2), i + 1: F(1, 2)} for i in range(n + 1)}
        assert back(street, 0) == 2 * n
    one, two, three = looking(1), looking(2), looking(3)
    assert (one['garden'], one['tea'], two['garden'], two['tea'], three['tea'], three['garden']) == (F(1, 2), F(1, 3), F(2, 3), F(11, 18), F(41, 54), F(29, 36))
    assert F(41, 54) - F(20, 27) == F(1, 54) and F(29, 36) - F(7, 9) == F(1, 36)
    r = random.Random(8)
    first = month('tea', r)
    second = month(first[-1], r)
    three = [any(m[k:k + 3] == ['garden'] * 3 for k in range(28)) for m in (first, second)]
    assert three == [True, False]
    print('ok')
