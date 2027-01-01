"""The numbers of tale 13.7: moths in two halls, two rings of lamps, and a pack of three cards. Shares are exact fractions. The cosines are decimals."""
from fractions import Fraction as F
from itertools import permutations
from math import cos, exp, factorial, log, pi, sin

P = ((F(9, 10), F(1, 5)), (F(1, 10), F(4, 5)))
Q = (F(2, 3), F(1, 3))
ORDERS = [''.join(s) for s in permutations('ABC')]


def push(m, v):
    return tuple(sum(a * x for a, x in zip(r, v, strict=True)) for r in m)


def walk(step, v, n):
    out = [v]
    for _ in range(n):
        out.append(step(out[-1]))
    return out


def astray(v, q):
    """The share that is in a wrong place: half the sum of the sizes of the differences."""
    return sum(abs(a - b) for a, b in zip(v, q, strict=True)) / 2


def lazy(v):
    n = len(v)
    return tuple(v[i] / 2 + (v[i - 1] + v[(i + 1) % n]) / 4 for i in range(n))


def busy(v):
    n = len(v)
    return tuple((v[i - 1] + v[(i + 1) % n]) / 2 for i in range(n))


def one(n):
    return (F(1),) + (F(0),) * (n - 1)


def level(n):
    return (F(1, n),) * n


def second(n):
    return (1 + cos(2 * pi / n)) / 2


def insert(x):
    """Take the top card and put it back in one of the places, each with the same chance. x holds the chance of each order."""
    y = dict.fromkeys(ORDERS, F(0))
    for s, p in zip(ORDERS, x, strict=True):
        for i in range(3):
            y[s[1:i + 1] + s[0] + s[i + 1:]] += p / 3
    return tuple(y.values())


def through(n, limit):
    """The bottom card of n cards: with i cards below it, i + 1 of n places lie below it. The first number of shuffles after which the chance that it is not yet pushed in itself is below the limit."""
    chance, k = [1.0] + [0.0] * n, 0
    while 1 - chance[n] >= limit:
        up = [p * (i + 1) / n for i, p in enumerate(chance[:n])]
        chance = [(chance[i] - up[i] if i < n else chance[n]) + (up[i - 1] if i else 0) for i in range(n + 1)]
        k += 1
    return k


def mean_through(n):
    return n * sum(F(1, i) for i in range(1, n + 1))


MOTHS = walk(lambda v: push(P, v), (F(1), F(0)), 40)
RING8, RING16 = walk(lazy, one(8), 60), walk(lazy, one(16), 120)
CARDS = walk(insert, one(6), 6)


def first_below(path, q, limit):
    return next(k for k, v in enumerate(path) if astray(v, q) < limit)


if __name__ == '__main__':
    assert push(P, Q) == Q and all(sum(c) == 1 for c in zip(*P, strict=True))
    assert [v[0] for v in MOTHS[:5]] == [1, F(9, 10), F(83, 100), F(781, 1000), F(7467, 10000)]
    assert all(v[0] == F(2, 3) + F(7, 10) ** k / 3 and astray(v, Q) == F(7, 10) ** k / 3 for k, v in enumerate(MOTHS))
    assert [round(float(astray(v, Q)), 3) for v in MOTHS[:5]] == [.333, .233, .163, .114, .08]
    assert push(P, (1, -1)) == (F(7, 10), F(-7, 10)) and push(P, (F(1, 3), F(-1, 3))) == (F(7, 30), F(-7, 30))
    assert first_below(MOTHS, Q, F(1, 1000)) == 17 and round(log(.1) / log(.7), 1) == 6.5
    assert F(7, 10) ** 38 > F(1, 10 ** 6) >= F(7, 10) ** 39
    # the splitting P^k = Q^k + q 1^T
    d = tuple(tuple(P[i][j] - Q[i] for j in range(2)) for i in range(2))
    assert d == ((F(7, 30), F(-7, 15)), (F(-7, 30), F(7, 15))) and push(d, Q) == (0, 0)
    x = (F(1, 4), F(3, 4))
    a, b = x, x
    for _ in range(6):
        a, b = push(P, a), push(d, b)
        assert tuple(u - v for u, v in zip(a, b, strict=True)) == Q
    # rings
    assert round(second(8), 3) == .854 and round(second(16), 3) == .962
    assert all(abs(1 - second(n) - sin(pi / n) ** 2) < 1e-12 for n in range(3, 40))
    assert round(1 - second(8), 3) == .146 and round(1 - second(16), 3) == .038
    assert first_below(RING8, level(8), F(1, 100)) == 26 and first_below(RING16, level(16), F(1, 100)) == 107
    assert round(107 / 26, 1) == 4.1 and round(1 / (1 - second(8))) == 7 and round(1 / (1 - second(16))) == 26
    for n in (8, 16):
        wave = [cos(2 * pi * j / n) for j in range(n)]
        assert abs(sum(wave)) < 1e-9 and all(abs(u - second(n) * v) < 1e-9 for u, v in zip(lazy(wave), wave, strict=True))
    # without rest: all on even lamps, then all on odd ones, and the half astray for ever
    path = walk(busy, one(8), 41)
    assert all(v[i] == 0 for k, v in enumerate(path) for i in range(8) if (i + k) % 2)
    assert all(astray(v, level(8)) >= F(1, 2) for v in path) and astray(path[40], level(8)) < F(501, 1000)
    sign = tuple((-1) ** i for i in range(8))
    assert busy(sign) == tuple(-s for s in sign) and lazy(sign) == (0,) * 8
    assert astray(walk(busy, one(7), 60)[60], level(7)) < F(1, 100)
    assert all(lazy(v) == tuple((a + b) / 2 for a, b in zip(v, busy(v), strict=True)) for v in RING8[:9])
    # three cards
    assert ORDERS == ['ABC', 'ACB', 'BAC', 'BCA', 'CAB', 'CBA']
    assert [[int(p * 3 ** k) for p in v] for k, v in enumerate(CARDS[:5])] == [
        [1, 0, 0, 0, 0, 0], [1, 0, 1, 1, 0, 0], [2, 1, 2, 2, 1, 1], [5, 4, 5, 5, 4, 4], [14, 13, 14, 14, 13, 13]]
    assert [astray(v, level(6)) for v in CARDS[:5]] == [F(5, 6), F(1, 2), F(1, 6), F(1, 18), F(1, 54)]
    assert insert(tuple(map(F, (1, -1, 1, 1, -1, -1)))) == tuple(F(s, 3) for s in (1, -1, 1, 1, -1, -1))
    # the pack: the bottom card comes up, on average after 236 shuffles
    assert round(float(mean_through(52))) == 236 and through(52, .01) == 441 and round(float(mean_through(10))) == 29
    assert factorial(3) == len(ORDERS) and F(50, 52) == 1 - F(1, 26)
    # for three cards the share astray is never more than the chance that the bottom card is not yet through
    for k in range(1, 7):
        assert through(3, float(astray(CARDS[k], level(6))) - 1e-12) > k
    # steps of the size of one over the gap
    assert round(.9 ** 10, 2) == .35 and round(.99 ** 100, 2) == round(exp(-1), 2) == .37
    wave = (1, .707, 0, -.707, -1, -.707, 0, .707)
    assert all(abs((wave[j - 1] + wave[(j + 1) % 8]) / 2 - .707 * wave[j]) < 1e-3 for j in range(8))
    assert P[1][0] * 10 == 1 == P[0][1] * 5
    # the eigenvalues of the shuffle for four cards: the traces of the powers fit 1, (1/2) six times, (1/4) eight times and 0 nine times
    four = [''.join(s) for s in permutations('ABCD')]
    m = {s: {} for s in four}
    for s in four:
        for i in range(4):
            r = s[1:i + 1] + s[0] + s[i + 1:]
            m[s][r] = m[s].get(r, 0) + F(1, 4)
    p = m
    for k in range(1, 6):
        assert sum(p[s].get(s, 0) for s in four) == 1 + 6 * F(1, 2) ** k + 8 * F(1, 4) ** k
        p = {s: {t: sum(a * m[u].get(t, 0) for u, a in p[s].items()) for t in four} for s in four}
    # exercises
    r = ((F(1, 2), F(1, 4)), (F(1, 2), F(3, 4)))
    assert push(r, (F(1, 3), F(2, 3))) == (F(1, 3), F(2, 3)) and push(r, (1, -1)) == (F(1, 4), F(-1, 4)) and F(1, 4) ** 5 < F(1, 1000) < F(1, 4) ** 4
    assert abs(second(4) - .5) < 1e-12 and lazy((1, 0, -1, 0)) == (.5, 0, -.5, 0) and busy((1, 0, -1, 0)) == (0, 0, 0, 0)
    assert F(8, 10) == 1 - F(2, 10) and round(exp(1), 1) == 2.7
    print('ok')
