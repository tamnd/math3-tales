"""Every number of the workshop of D1 11: the game with peas, the new map, the telegrams with four numbers, the puzzles."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb

PEAS = 8
STICKS = [(1, 2), (5, 6), (2, 4), (3, 7), (6, 7)]  # the first five sticks of the game
ISLES = 'PQRSTUVW'
PRICE = dict(QT=2, ST=3, QS=4, RU=5, TV=6, PS=7, PQ=8, QR=9, RT=10, TU=11, UV=12, SV=13, UW=15)
HOUSE = ['AB', 'BC', 'AC', 'BD', 'CE', 'DE']  # the roof A, the shared bridge B-C, the walls and the floor


def parts(dots, lines):
    part = {v: v for v in dots}
    for a, b in lines:
        a, b = part[a], part[b]
        part = {v: a if p == b else p for v, p in part.items()}
    return len(set(part.values()))


def spare(dots, lines):
    return parts(dots, lines) - len(dots) + len(lines)


def nets(dots, lines):
    return [c for c in combinations(lines, len(dots) - 1) if parts(dots, c) == 1]


def greedy(dots, price):
    have = []
    for b in sorted(price, key=price.get):
        if not spare(dots, [*have, b]):
            have.append(b)
    return have


def det(m):
    if not m:
        return 1
    k = next((i for i, r in enumerate(m) if r[0]), None)
    if k is None:
        return 0
    m = [m[k], *m[:k], *m[k + 1:]]
    return (-1)**k * m[0][0] * det([[Q(x) - Q(r[0]) / m[0][0] * y for x, y in zip(r[1:], m[0][1:], strict=True)] for r in m[1:]])


def struck(dots, lines, gone):
    left = [v for v in dots if v != gone]
    return [[sum(v in b for b in lines) if v == w else -sum(set(b) == {v, w} for b in lines) for w in left] for v in left]


def read(word):
    """The net of a telegram, by the rule of tale 11.6."""
    left, net = list(range(1, len(word) + 3)), []
    for i, c in enumerate(word):
        leaf = min(v for v in left if v not in word[i:])
        net.append((leaf, c))
        left.remove(leaf)
    return [*net, tuple(left)]


def degrees(net, n=6):
    return [sum(v in c for c in net) for v in range(1, n + 1)]


BEST = greedy(ISLES, PRICE)
COST = sum(PRICE[b] for b in BEST)

if __name__ == '__main__':
    dots = range(1, PEAS + 1)
    assert [parts(dots, STICKS[:k]) for k in range(1, 6)] == [7, 6, 5, 4, 3] and spare(dots, STICKS) == 0
    # A net on eight peas has seven sticks, and any further stick closes a ring. The fewest and the most leaves:
    many = [2 + sum(d - 2 for d in deg if d > 2) for deg in product(range(1, 8), repeat=4) if sum(deg) <= 10]
    assert min(many) == 2 and all(sum(d == 1 for d in degrees(read(w), 8)) == 8 - len(set(w)) for w in [(1,) * 6, (1, 2, 3, 4, 5, 6), (2, 2, 5, 5, 8, 1)])

    # The new map
    assert BEST == ['QT', 'ST', 'RU', 'TV', 'PS', 'QR', 'UW'] and [PRICE[b] for b in BEST] == [2, 3, 5, 6, 7, 9, 15] and COST == 47
    every = nets(ISLES, list(PRICE))
    price = sorted(sum(PRICE[b] for b in net) for net in every)
    assert price[0] == 47 < price[1] and all('UW' in net for net in every) and max(PRICE.values()) == PRICE['UW']
    assert len(every) == det(struck(ISLES, list(PRICE), 'W'))
    print(len(every), price[-1], price[:4])
    rest = {b: p for b, p in PRICE.items() if b != 'TV'}
    assert sum(rest[b] for b in greedy(ISLES, rest)) == 53 == 47 - 6 + 12 and [b for b in greedy(ISLES, rest) if b not in BEST] == ['UV']
    own = {min((b for b in PRICE if v in b), key=PRICE.get) for v in ISLES}
    assert own == set(BEST) - {'QR'} and parts(ISLES, own) == 2 and len(own) == 6

    # Telegrams with four numbers from 1 to 6
    words = list(product(range(1, 7), repeat=4))
    assert len(words) == 1296 == len({frozenset(map(frozenset, read(w))) for w in words})
    leaves = [degrees(read(w)).count(1) for w in words]
    assert [leaves.count(k) for k in range(2, 6)] == [360, 720, 210, 6]
    assert sum(degrees(read(w))[1] == 4 for w in words) == 20 == 4 * 5
    assert all(leaves[i] == 6 - len(set(w)) for i, w in enumerate(words))
    assert 6 * 5 * 4 * 3 == 360

    # The puzzles
    assert 2 - 8 + 9 == 3
    assert 2 + 2 + 2 + 1 == 7 and 12 - 3 - 7 == 2 and 2 * 4 + 3 + 7 * 1 + 2 * 2 == 2 * 11
    assert 2**4 == 16 < 20 <= 32 == 2**5 and comb(2 * 4, 4) // 5 == 14
    assert len(nets('ABCDE', HOUSE)) == det(struck('ABCDE', HOUSE, 'E')) == 11 == 5 + 6 == 5 + 2 * 3
    assert all(det(struck('ABCDE', HOUSE, v)) == 11 for v in 'ABCDE')
    assert len(nets('ABCDE', [b for b in HOUSE if b != 'BC'])) == 5
    assert struck('ABCDE', HOUSE, 'E') == [[2, -1, -1, 0], [-1, 3, -1, -1], [-1, -1, 3, 0], [0, -1, 0, 2]]
    print('ok')
