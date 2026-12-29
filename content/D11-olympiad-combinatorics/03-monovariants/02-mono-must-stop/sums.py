"""The numbers of D11 3.2: the cake of the old lady, the round table of the five debts, and the star of strings."""
from functools import cache
from itertools import product

START = (-3, 1, 1, 2, 1)            # fat man, his elder son, the woman with the feather, the sailor, the man with the chips
WAY = (0, 1, 4, 0, 2, 3)              # who calls in the tale


def ask(x, i):
    """Player i owes something: both neighbours pay the whole debt, so one lot settles it and one lot stays."""
    y, t = x[i], list(x)
    assert y < 0
    t[i] = -y
    t[i-1] += y
    t[(i+1) % 5] += y
    return tuple(t)


def star(x): return [(x[(i+1) % 5]-x[i-1])**2 for i in range(5)]


def lengths(x): return sum(abs(x[(i+1) % 5]-x[i-1]) for i in range(5))


def ring(x): return sum((x[i]-x[i-1])**2 for i in range(5))


def owed(x): return -sum(v for v in x if v < 0)


def debtors(x): return [i for i in range(5) if x[i] < 0]


@cache
def runs(x):
    """All numbers of moves and all ends, whoever asks first."""
    r = [runs(ask(x, i)) for i in debtors(x)]
    return (frozenset(n+1 for a in r for n in a[0]), frozenset().union(*(a[1] for a in r))) if r else (frozenset([0]), frozenset([x]))


def first(x):
    out = [x]
    while debtors(out[-1]): out.append(ask(out[-1], debtors(out[-1])[0]))
    return out


def states(x=START, way=WAY):
    out = [x]
    for i in way: out.append(ask(out[-1], i))
    return out


if __name__ == '__main__':
    s = states()
    for x in s: print(x, 'owe', len(debtors(x)), 'debt', owed(x), 'ring', ring(x), 'lengths', lengths(x), 'squares', star(x), sum(star(x)))
    assert s[1:4] == [(3, -2, 1, 2, -2), (1, 2, -1, 2, -2), (-1, 2, -1, 0, 2)] and s[-1] == (1, 0, 0, 1, 0) and not debtors(s[-1])
    assert [owed(x) for x in s] == [3, 4, 3, 2, 1, 1, 0] and [len(debtors(x)) for x in s] == [1, 2, 2, 2, 1, 1, 0]
    f = [sum(star(x)) for x in s]
    assert f == [42, 30, 22, 14, 10, 6, 2] and sum(START) == 2 and 42//4 == 10
    assert all(f[k+1]-f[k] == 2*sum(START)*s[k][i] for k, i in enumerate(WAY))
    assert [lengths(x) for x in s[:2]] == [10, 10] and runs((-2, 2, -1, 2, 0))[0] == {8}      # the second table of the play
    # whoever calls first: the same number of calls and the same end, for all tables from -3 to 3 that together have something
    all5 = [x for x in product(range(-3, 4), repeat=5) if sum(x) > 0]
    assert runs(START) == ({6}, {(1, 0, 0, 1, 0)}) and all(len(runs(x)[0]) == len(runs(x)[1]) == 1 for x in all5)
    assert all(sum(star(ask(x, i)))-sum(star(x)) == 2*x[i]*sum(x) for x in product(range(-3, 4), repeat=5) for i in debtors(x))
    print(len(all5), 'tables; puzzle 1:', first((-1, 1, 1, 0, 0)), [sum(star(x)) for x in first((-1, 1, 1, 0, 0))], runs((-1, 1, 1, 0, 0)))
    # puzzle 3: together nothing. The star stands still, and it is not nought
    x, seen = (-1, 1, 0, 0, 0), []
    while x not in seen: seen.append(x); x = ask(x, debtors(x)[0])
    assert {sum(star(t)) for t in seen} == {4}; print('together nothing:', seen, 'then', x)
    assert 2**10 == 1024 and 2**83 < 1e25 < 2**84      # atoms in a piece of cake of 100 g, about 1e25
