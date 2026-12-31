"""The numbers of the workshop of chapter 7. The names are for figs.py; run this file to test all of them."""
from itertools import product
from math import comb


def moves(n, a='A', b='C', c='B'):
    """The moves of n coins from saucer a to saucer b: (coin, from, to)."""
    return [] if n == 0 else moves(n - 1, a, c, b) + [(n, a, b)] + moves(n - 1, c, b, a)


def shortest(n):
    """The least number of moves, found by looking at every position of n coins."""
    start, goal = (0,) * n, (2,) * n
    seen, now, count = {start}, [start], 0
    while goal not in seen:
        count += 1
        new = []
        for at in now:
            for k in range(n):
                for to in range(3):
                    if to != at[k] and all(at[j] not in (at[k], to) for j in range(k)):
                        x = at[:k] + (to,) + at[k + 1:]
                        if x not in seen:
                            seen.add(x)
                            new.append(x)
        now = new
    return count


COINS = [k for k, _, _ in moves(4)]


def burn(matches, reach, last):
    on = set(matches)
    for n in range(last + 1):
        if n - reach in on:
            on.add(n)
    return sorted(x for x in on if x <= last)


MATCHES, REACH = (0, 4, 8), 3


def dark(matches, reach, last=300):
    return sorted(set(range(last + 1)) - set(burn(matches, reach, last)))


def dominoes(n):
    """The ways to cover 2 by n squares with dominoes, counted by trying all of them."""
    def fill(free):
        if not free:
            return 1
        x, y = min(free)
        return sum(fill(free - {(x, y), q}) for q in ((x + 1, y), (x, y + 1)) if q in free)
    return fill(frozenset(product(range(n), range(2))))


FIB = [1, 1, 2, 3, 5, 8]

if __name__ == '__main__':
    assert [shortest(n) for n in range(1, 6)] == [1, 3, 7, 15, 31] == [len(moves(n)) for n in range(1, 6)]
    assert moves(3) == [(1, 'A', 'C'), (2, 'A', 'B'), (1, 'C', 'B'), (3, 'A', 'C'), (1, 'B', 'A'), (2, 'B', 'C'), (1, 'A', 'C')]
    assert COINS == [1, 2, 1, 3, 1, 2, 1, 4, 1, 2, 1, 3, 1, 2, 1]
    for n in range(1, 9):
        small = [(a, b) for k, a, b in moves(n) if k == 1]
        assert [k == 1 for k, _, _ in moves(n)] == [i % 2 == 0 for i in range(2 ** n - 1)]
        ring = 'ACB' if n % 2 else 'ABC'                    # the smallest coin always goes round in one direction
        assert all(ring[(ring.index(a) + 1) % 3] == b for a, b in small)
    # the lamps
    assert dark(MATCHES, REACH) == [1, 2, 5] and dark((0, 1, 2), 3) == [] and burn((0, 3, 6), 3, 19) == [0, 3, 6, 9, 12, 15, 18]
    for r in range(1, 6):
        assert dark(range(r), r) == []
        assert all(dark(m, r, 40) for m in product(range(10), repeat=r - 1)) if r <= 4 else True
    assert dark((0, 5), 2) == [1, 3]
    # the floor: a wrong tile leaves a quarter with 14 squares and one with 16
    assert 64 == 1 + 3 * 21 and 21 == 1 + 4 * 5 and 14 % 3 and 16 % 3 and 15 % 3 == 0
    # puzzles
    assert [sum(j ** 3 for j in range(n + 1)) for n in range(1, 5)] == [1, 9, 36, 100]
    for n in range(100):
        assert sum(j ** 3 for j in range(n + 1)) == (n * (n + 1) // 2) ** 2
        assert (n * (n + 1)) ** 2 + 4 * (n + 1) ** 3 == ((n + 1) * (n + 2)) ** 2
        assert n * (n + 1) * (n + 2) == 6 * comb(n + 2, 3)
    assert 4 * 5 * 6 == 120 == 6 * 20
    pay = [n for n in range(200) if any((n - 4 * a) >= 0 and (n - 4 * a) % 7 == 0 for a in range(n // 4 + 1))]
    assert 17 not in pay and all(n in pay for n in range(18, 200))
    assert 18 == 4 + 2 * 7 and 19 == 3 * 4 + 7 and 20 == 5 * 4 and 21 == 3 * 7
    f = [0, 1]
    while len(f) < 40:
        f.append(f[-1] + f[-2])
    assert f[1:7] == FIB and sum(x * x for x in FIB) == 104 == 8 * 13
    assert all(sum(x * x for x in f[1:n + 1]) == f[n] * f[n + 1] for n in range(1, 38))
    assert [dominoes(n) for n in range(11)] == f[1:12] and dominoes(10) == 89 and dominoes(4) == 5
    assert all((x + 2) ** 4 == x ** 4 + 8 * x ** 3 + 24 * x ** 2 + 32 * x + 16 for x in range(-9, 9)) and 1 + 8 + 24 + 32 + 16 == 81
    assert 2 * 5 - 3 * 3 == 1 and 2 * 3 - 5 == 1
    print('ok')
