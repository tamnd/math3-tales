"""The numbers of P1 13.7: a walk along a corridor that compares two rooms at a time, from the start 2100."""
from fractions import Fraction as Q
from itertools import pairwise
from math import sqrt

BIG, TIMES, GONG = 2_147_483_647, 16_807, 2100
WEIGHTS = [1, 2, 3, 4]
WINGS = [1000, 1000, 1, 1000, 1000]
EVENINGS = 10_000


def fair(start):
    x = start
    while True:
        x = TIMES * x % BIG
        yield x / BIG


def walk(weights, evenings, start=0, seed=GONG, wall=True):
    """The rooms of each evening. The first number tosses the coin, the second one decides about a lighter room."""
    u, k, row, asked = fair(seed), start, [], []
    for _ in range(evenings):
        coin, luck = next(u), next(u)
        to = k + (-1 if coin < 1 / 2 else 1)
        old = k
        if 0 <= to < len(weights) and luck * weights[k] < weights[to]:
            k = to
        row.append(k)
        asked.append((old, to, coin, luck))
    return row, asked


def table(weights):
    """The exact chances of one evening."""
    n = len(weights)
    p = [[Q(0)] * n for _ in range(n)]
    for i in range(n):
        for j in (i - 1, i + 1):
            if 0 <= j < n:
                p[i][j] = Q(1, 2) * min(Q(1), Q(weights[j], weights[i]))
        p[i][i] = 1 - sum(p[i])
    return p


def shares(row, n):
    return [row.count(k) / len(row) for k in range(n)]


def spread(row):
    m = sum(row) / len(row)
    return sqrt(sum((a - m) ** 2 for a in row) / (len(row) - 1))


ROW, ASKED = walk(WEIGHTS, EVENINGS)
MOVES = [b for a, b in pairwise([0, *ROW]) if a != b]
FOUR = [int(k == 3) for k in ROW]
PIECES = [sum(FOUR[500 * i:500 * i + 500]) / 500 for i in range(20)]
WING, _ = walk(WINGS, 40_000)

if __name__ == '__main__':
    P = table(WEIGHTS)
    LAW = [Q(w, 10) for w in WEIGHTS]
    assert [P[i][i] for i in range(4)] == [Q(1, 2), Q(1, 4), Q(1, 6), Q(5, 8)]
    assert [1000 * LAW[i] * P[i][i + 1] for i in range(3)] == [50, 100, 150] == [1000 * LAW[i + 1] * P[i + 1][i] for i in range(3)]
    assert [sum(LAW[i] * P[i][j] for i in range(4)) for j in range(4)] == LAW
    # the first nine evenings
    print([(o + 1, t + 1, round(c, 4), round(v, 4), r + 1) for (o, t, c, v), r in zip(ASKED[:12], ROW, strict=False)])
    for n in (10, 100, 1000, 10_000):
        print(n, [ROW[:n].count(k) for k in range(4)], [round(a, 4) for a in shares(ROW[:n], 4)])
    # Oliver writes only the moves
    go = [LAW[i] * (1 - P[i][i]) for i in range(4)]
    print('moves', len(MOVES), [round(a, 3) for a in shares(MOVES, 4)], [round(float(a / sum(go)), 3) for a in go], sum(go))
    # the error of the share of room 4
    m = sum(FOUR) / EVENINGS
    naive, honest = 1.96 * spread(FOUR) / 100, 1.96 * spread(PIECES) / sqrt(20)
    print('room 4', m, 'naive', round(naive, 4), 'pieces', round(honest, 4), min(PIECES), max(PIECES))
    # the exact factor, from the sum of the correlations
    f = [float(j == 3) - .4 for j in range(4)]
    v, total, g = .24, 0, f[:]
    for _ in range(400):
        g = [sum(float(P[i][j]) * g[j] for j in range(4)) for i in range(4)]
        total += sum(float(LAW[i]) * f[i] * g[i] for i in range(4))
    print('factor of the variance', 1 + 2 * total / v, 'exact error', 1.96 * sqrt((v + 2 * total) / EVENINGS))
    print('together two evenings', float(LAW[3] * P[3][3] / LAW[3]))
    # the beginning is forgotten: the largest error of a chance after n evenings from room 1, and the room of evening 100
    here = [1.0, 0, 0, 0]
    for n in range(1, 101):
        here = [sum(here[i] * float(P[i][j]) for i in range(4)) for j in range(4)]
        if n in (10, 20, 30, 50, 100):
            print('after', n, [round(a, 5) for a in here])
    # the corridor behind the linen room: only eleven ratios, the two starts agree, and evening 500 with the start 1953
    tags = [Q(2)]
    for r in (Q(2), Q(3, 4), Q(2), Q(2, 3), Q(1, 2), Q(3, 2), Q(2), Q(5, 6), Q(4, 5), Q(3, 2), Q(1, 2)):
        tags.append(tags[-1] * r)
    q = [[float(a) for a in line] for line in table(tags)]
    first, last = [1.0] + [0] * 11, [0] * 11 + [1.0]
    for n in range(1, 501):
        first, last = ([sum(h[i] * q[i][j] for i in range(12)) for j in range(12)] for h in (first, last))
        gap = max(abs(a - b) for a, b in zip(first, last, strict=True))
        assert (n != 100 or round(gap, 2) == .03) and (n != 500 or gap < .000005)
    assert walk(tags, 500, seed=1953)[0][-1] + 1 == 12
    assert [n + 1 for n, k in enumerate(WING[:5000]) if k == 2] == [2267, 3400] and WING[3398] > 2 and WING[3400] > 2
    # one more room changes one ratio only, and no coin at the end walls gives another law
    five = table([*WEIGHTS, 5])
    assert [five[i][:4] for i in range(3)] == [P[i][:4] for i in range(3)] and sum([*WEIGHTS, 5]) == 15
    no_wall = [[Q(0), Q(1), Q(0), Q(0)], [Q(1, 2), Q(0), Q(1, 2), Q(0)], [Q(0), Q(1, 2), Q(0), Q(1, 2)], [Q(0), Q(0), Q(1), Q(0)]]
    law = [Q(1, 6), Q(1, 3), Q(1, 3), Q(1, 6)]
    assert [sum(law[i] * no_wall[i][j] for i in range(4)) for j in range(4)] == law
    print('sum in units of room 1', EVENINGS / ROW.count(0))
    # two wings with a cupboard between them
    first = next((i for i, k in enumerate(WING) if k > 2), None)
    print('first evening in the right wing', first, [i for i, k in enumerate(WING) if k == 2][:20])
    for n in (1000, 2000, 5000, 10_000, 40_000):
        print(n, [round(a, 3) for a in shares(WING[:n], 5)])
