"""The numbers of G1 12.3: the maps of the endless road, the gate that needs no ruler, and a library with three machines."""
from fractions import Fraction as Q
from itertools import product
from math import exp, factorial, pi, sin

MAPS = [10, 20, 50, 100]
STEP = 1        # the height of one window in degrees


def road_error(n, x):
    """The error in degrees of map n at mile x."""
    return Q(x, n)


def warm(x):
    """A temperature along ten miles, in degrees above 10."""
    return 1.6 + 1.3 * sin(x * pi / 5 - .6) + .12 * x


def pieces():
    """Cut the stretch from 0 to 10 greedily: on each piece the temperature stays in one window less than one degree high."""
    cuts, windows, start = [0], [], 0
    low = high = warm(0)
    for i in range(1, 1001):
        y = warm(i / 100)
        if max(high, y) - min(low, y) > .8:
            cuts.append(start := (i - 1) / 100)
            windows.append(((low + high) / 2 - STEP / 2, (low + high) / 2 + STEP / 2))
            low = high = warm(start)
        low, high = min(low, y), max(high, y)
    cuts.append(10)
    windows.append(((low + high) / 2 - STEP / 2, (low + high) / 2 + STEP / 2))
    return cuts, windows


def partial(n, x):
    return sum(x ** k / factorial(k) for k in range(n + 1))


# the smallest place without a ruler: the points a and b, and three open sets
OPEN = [frozenset(), frozenset('a'), frozenset('ab')]


def subsets(things):
    things = list(things)
    return [frozenset(t for i, t in enumerate(things) if k >> i & 1) for k in range(2 ** len(things))]


def machines():
    """All continuous maps from the place to itself, as pairs of the answers to a and to b."""
    maps = [dict(zip('ab', answer, strict=True)) for answer in product('ab', repeat=2)]
    return [f['a'] + f['b'] for f in maps if all(frozenset(x for x in 'ab' if f[x] in u) in OPEN for u in OPEN)]


def compact_open():
    """The open sets of the library: all unions of finite intersections of the gates V(K, U)."""
    lib = machines()
    gates = {frozenset(f for f in lib if all(f['ab'.index(x)] in u for x in k)) for k in subsets('ab') for u in OPEN}
    base = set(gates)
    while (more := base | {p & q for p in base for q in base}) != base:
        base = more
    return {frozenset().union(*some) for some in subsets(base)}


if __name__ == '__main__':
    # map n is wrong by one degree at mile n, so the bad mile runs away: 30 maps a day against 20 miles a day
    assert all(road_error(n, n) == 1 for n in range(1, 200)) and all(30 * d > 20 * d for d in range(1, 100))
    # the table: the largest error on 10 miles and on 100 miles
    assert [(road_error(n, 10), road_error(n, 100)) for n in (10, 100, 1000)] == [(1, 10), (Q(1, 10), 1), (Q(1, 100), Q(1, 10))]
    # 1/x is above 0 on the whole road from mile 1, but 1/x - 1/100 is not: at 200 it is -1/200
    assert Q(1, 200) - Q(1, 100) == -Q(1, 200)
    assert all(Q(1, 2 * n) - Q(1, n) < 0 for n in range(1, 500))
    # on the stretch from 1 to 10 the smallest value is 1/10, so every machine from number 11 on passes
    assert min(Q(1, x) for x in range(1, 11)) == Q(1, 10) and all(Q(1, 10) - Q(1, n) > 0 for n in range(11, 500)) and Q(1, 10) - Q(1, 10) == 0
    # finitely many windows, each one degree high, and the temperature inside all of them
    cuts, windows = pieces()
    assert len(windows) == 6
    for a, b, (low, high) in zip(cuts, cuts[1:], windows, strict=False):
        assert all(low < warm(a + (b - a) * i / 50) < high for i in range(51)) and round(high - low, 9) == STEP
    # the finite library: three machines (both answers a; the machine that changes nothing; both answers b) and four open sets
    assert sorted(machines()) == ['aa', 'ab', 'bb']
    assert compact_open() == {frozenset(), frozenset({'aa'}), frozenset({'aa', 'ab'}), frozenset({'aa', 'ab', 'bb'})}
    # partial sums of the exponential function: good on each stretch, bad on the whole line
    assert [round(exp(1) - partial(n, 1), 4) for n in (5, 10)] == [.0016, 0] and exp(1) - partial(10, 1) < 3e-8
    assert [round(exp(10) - partial(n, 10), d) for n, d in ((5, 0), (10, 0), (20, 0), (30, 3))] == [20549, 9184, 35, .002]
    assert exp(100) - partial(30, 100) > 1e43
    # the mountain of 12.2 on the stretch from 0 to 1 keeps the height 1; x^n on the stretch from 0 to 0.9 has the error 0.9^n
    assert .9 ** 44 < .01
    # the theorem that the two descriptions give the same open sets is a theorem of the handbook
    print('ok')
