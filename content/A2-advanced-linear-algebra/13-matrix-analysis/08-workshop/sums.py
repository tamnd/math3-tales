"""The numbers of the workshop of A2 13: the loudest push, two sticks, three cards in a ring, and eight puzzles."""
from fractions import Fraction as F
from itertools import permutations
from math import cos, isclose, pi, radians, sin, sqrt
from random import Random

A = ((2, -4), (2, 1))
SIZES = {'sum': lambda v: sum(map(abs, v)), 'length': lambda v: sqrt(sum(float(a) ** 2 for a in v)), 'largest': lambda v: max(map(abs, v))}
TRIES = [('sum', (1, 0), (F(1, 2), F(-1, 2))), ('length', (F(3, 5), F(4, 5)), (F(4, 5), F(3, 5))), ('largest', (1, 1), (0, 1))]
WORST = {'sum': (0, 1), 'length': (1 / sqrt(5), -2 / sqrt(5)), 'largest': (1, -1)}
CEILING = {'sum': 5, 'length': sqrt(20), 'largest': 6}

PUSH = 2  # millimetres
OPENINGS = [100, 50, 10, 5, 2]

ORDERS = ['ABC', 'BAC', 'BCA', 'CBA', 'CAB', 'ACB']  # the ring: neighbours differ by one exchange
SEED = 3

B = ((10, 1, 1), (1, 5, 1), (0, 1, 1))
MAP = ((0, 1, 0), (0, 0, 1), (1, 1, 0))


def act(m, v):
    return tuple(sum(a * b for a, b in zip(row, v, strict=True)) for row in m)


def times(a, b):
    return tuple(zip(*(act(a, c) for c in zip(*b, strict=True)), strict=True))


def on_shape(ruler, degrees):
    v = (cos(radians(degrees)), sin(radians(degrees)))
    return tuple(a / SIZES[ruler](v) for a in v)


def travel(opening, push=PUSH):
    return F(100 * push, opening)


def meet(opening, push):
    """The same by coordinates: stick 1 is the x axis, stick 2 has the direction (c, s) and is pushed along its normal."""
    s = opening / 100
    c = sqrt(1 - s * s)
    return push / s, (c, s)


def kappa(opening):
    """The condition number for the length, if both rows have the length 1: the root of (1 + c)/(1 - c)."""
    c = sqrt(1 - (opening / 100) ** 2)
    return sqrt((1 + c) / (1 - c)) if c else 1.


def upper(o):
    return o[1] + o[0] + o[2]


def lower(o):
    return o[0] + o[2] + o[1]


def coin(o):
    return {upper(o): F(1, 2), lower(o): F(1, 2)}


def coin_and_rest(o):
    return {o: F(1, 2), upper(o): F(1, 4), lower(o): F(1, 4)}


def oliver(o):
    return {o: F(1, 3), upper(o): F(1, 3), o[1:] + o[0]: F(1, 3)}


def walk(rule, steps):
    out = [dict.fromkeys(ORDERS, F(0)) | {'ABC': F(1)}]
    for _ in range(steps):
        new = dict.fromkeys(ORDERS, F(0))
        for o, p in out[-1].items():
            for q, r in rule(o).items():
                new[q] += p * r
        out.append(new)
    return out


def astray(x):
    return sum(abs(p - F(1, 6)) for p in x.values()) / 2


def first_below(rule, limit=F(1, 100)):
    return next((k for k, x in enumerate(walk(rule, 60)) if astray(x) < limit), None)


def evening(throws=10, seed=SEED):
    """True is heads: exchange the two upper cards."""
    dice, o, out = Random(seed), 'ABC', [('', 'ABC')]
    for _ in range(throws):
        up = dice.random() < .5
        o = upper(o) if up else lower(o)
        out.append(('H' if up else 'T', o))
    return out


def det3(m):
    (a, b, c), (d, e, f), (g, h, i) = m
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


if __name__ == '__main__':
    # the loudest push
    table = [[(act(A, v), SIZES[r](act(A, v))) for v in (a, b)] for r, a, b in TRIES]
    for r, a, b in TRIES:
        assert isclose(SIZES[r](a), 1) and isclose(SIZES[r](b), 1), r
    assert table[0] == [((2, 2), 4), ((3, F(1, 2)), F(7, 2))]
    assert [t[0] for t in table[1]] == [(-2, 2), (F(-4, 5), F(11, 5))] and [round(t[1], 2) for t in table[1]] == [2.83, 2.34]
    assert all(s[1] <= 4 for row in table for s in row)  # the table does not give the guess away
    assert table[2] == [((-2, 3), 3), ((-4, 1), 4)]
    for r, v in WORST.items():
        assert isclose(SIZES[r](v), 1) and isclose(SIZES[r](act(A, v)), CEILING[r])
        best = max(SIZES[r](act(A, on_shape(r, d / 10))) for d in range(3600))
        assert best <= CEILING[r] + 1e-9 and isclose(best, CEILING[r], rel_tol=1e-5), r
        # the slider has whole degrees and must be able to reach the ceiling to two digits
        assert round(max(SIZES[r](act(A, on_shape(r, d))) for d in range(360)), 2) == round(CEILING[r], 2)
        assert all(s[1] < CEILING[r] for t, s2 in zip(TRIES, table, strict=True) if t[0] == r for s in s2)
    assert act(A, (1, -2)) == (10, 0) and round(sqrt(20), 2) == 4.47 and act(A, (1, -1)) == (6, 1) and act(A, (0, 1)) == (-4, 1)
    for x in range(-5, 6):
        for y in range(-5, 6):
            p, q = act(A, (x, y))
            assert p * p + q * q + 3 * (2 * x + y) ** 2 == 20 * (x * x + y * y)

    # two sticks
    assert [travel(w) for w in OPENINGS] == [2, 4, 20, 40, 100]
    for w in OPENINGS:
        x, (c, s) = meet(w, PUSH)
        assert isclose(x, travel(w)) and isclose(abs(-s * x + c * 0), PUSH)  # the new crossing is 2 mm from the old stick
        # the eigenvalues of the 2 by 2 matrix of the dot products of two rows of length 1 are 1 + c and 1 - c
        assert w == 100 or isclose(kappa(w), 1 / (s / (1 + c)))
    assert [round(kappa(w), 1) for w in OPENINGS] == [1, 3.7, 19.9, 40.0, 100.0]

    # three cards
    assert set(ORDERS) == {''.join(p) for p in permutations('ABC')}
    for i, o in enumerate(ORDERS):
        assert {upper(o), lower(o)} == {ORDERS[i - 1], ORDERS[(i + 1) % 6]}
    assert evening()[:6] == [('', 'ABC'), ('H', 'BAC'), ('T', 'BCA'), ('H', 'CBA'), ('T', 'CAB'), ('T', 'CBA')]
    assert {o for _, o in evening()} == set(ORDERS) and ORDERS.index(evening()[10][1]) % 2 == 0
    for k, x in enumerate(walk(coin, 20)):
        assert {ORDERS.index(o) % 2 for o, p in x.items() if p} == {k % 2} and astray(x) >= F(1, 2)
    beans = [[64 * x[o] for o in ORDERS] for x in walk(coin_and_rest, 3)]
    assert beans == [[64, 0, 0, 0, 0, 0], [32, 16, 0, 0, 0, 16], [24, 16, 4, 0, 4, 16], [20, 15, 6, 2, 6, 15]]
    lazy, own = walk(coin_and_rest, 20), walk(oliver, 8)
    assert [astray(x) for x in own[:6]] == [F(5, 6), F(1, 2), F(1, 6), F(1, 18), F(1, 54), F(1, 162)]
    assert all(astray(lazy[k]) == F(1, 2) * F(3, 4) ** (k - 1) for k in range(1, 21))
    assert (first_below(coin), first_below(coin_and_rest), first_below(oliver)) == (None, 15, 5)
    wave = [cos(2 * pi * j / 6) for j in range(6)]
    for j in range(6):
        assert isclose(wave[j] / 2 + (wave[j - 1] + wave[(j + 1) % 6]) / 4, .75 * wave[j])
    assert isclose(.5 + .5 * cos(2 * pi / 6), .75)

    # puzzles
    m = ((3, -4), (5, 2))
    assert act(m, (1, -1)) == (7, 3) and act(m, (1, 1)) == (-1, 7) and max(3 + 5, 4 + 2) == 8 and act(m, (1, 0)) == (3, 5)
    assert act(((F(1, 2), 100), (0, F(1, 3))), (1, 0)) == (F(1, 2), 0) and act(((.6, .6), (.6, .6)), (1, 1)) == (1.2, 1.2)
    assert times(((0, 2), (F(1, 4), 0)), ((0, 2), (F(1, 4), 0))) == ((F(1, 2), 0), (0, F(1, 2)))
    tin, full = F(0), F(500)
    for _ in range(80):
        tin, full = F(4, 5) * tin + 60, F(4, 5) * full + 60
    assert round(tin, 3) == round(full, 3) == 300 == F(4, 5) * 300 + 60
    assert travel(4, 1) == 25 and F(1000, 100_000) == F(1, 100)
    t = F(5, 4)
    assert 10 - 2 * t == 5 + 2 * t and 5 - 2 * F(4, 3) == 1 + F(4, 3)
    for t in (F(1), F(5, 4), F(2)):
        assert det3([[a if i == j else a * t for j, a in enumerate(row)] for i, row in enumerate(B)]) == 50 - 11 * t ** 2 + t ** 3
    assert round(float(50 - 11 * F(5, 4) ** 2 + F(5, 4) ** 3), 1) == 34.8
    for a, b, c in ((2, 1, 2), (5, -3, 1)):
        for x, y in ((F(3, 5), F(4, 5)), (F(-5, 13), F(12, 13))):
            assert sum(a * p * p + 2 * b * p * q + c * q * q for p, q in ((x, y), (-y, x))) == a + c
    power, beats = MAP, 1
    while not all(all(r) for r in power):
        power, beats = times(MAP, power), beats + 1
    assert beats == 5 and act(MAP, (3, 4, 5)) == (4, 5, 7)
    assert [F(4, 3), F(5, 4), F(7, 5)] == [F(a, b) for a, b in zip((4, 5, 7), (3, 4, 5), strict=True)]
    root = 1.3
    for _ in range(60):
        root = (root + 1) ** (1 / 3)
    assert 5 / 4 < root < 7 / 5 and round(root, 3) == 1.325
    assert act(((F(1, 10), F(9, 10)), (F(9, 10), F(1, 10))), (1, -1)) == (F(-4, 5), F(4, 5)) and .8 ** 21 < .01 < .8 ** 20
    print('ok')
