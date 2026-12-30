"""The numbers of T1 2.3: who sweeps the whole yard, the two looks at the yard of 41, the first sweeper on each prime dial."""
import runpy
from math import gcd
from pathlib import Path

HERE = Path(__file__).parent
ONE = runpy.run_path(str(HERE.with_name('01-ord-order') / 'sums.py'))
TWO = runpy.run_path(str(HERE.with_name('02-ord-counting') / 'sums.py'))
order, way, phi, prime = ONE['order'], ONE['way'], TWO['phi'], TWO['prime']


def first_sweeper(p):
    return next(g for g in range(1, p) if order(g, p) == p - 1)


def passes(g, p):
    """The test: not on stone 1 at the beats (p - 1)/q, for the primes q that divide p - 1."""
    return all(pow(g, (p - 1) // q, p) != 1 for q in range(2, p) if prime(q) and (p - 1) % q == 0)


FIRST = {}
for _p in range(3, 100):
    if prime(_p):
        FIRST.setdefault(first_sweeper(_p), []).append(_p)
FIRST = dict(sorted(FIRST.items()))

if __name__ == '__main__':
    assert way(3, 13) == [1, 3, 9] and way(2, 13) == [1, 2, 4, 8, 3, 6, 12, 11, 9, 5, 10, 7]
    assert [g for g in range(1, 13) if order(g, 13) == 12] == [2, 6, 7, 11]
    assert [d for d in range(1, 41) if 40 % d == 0] == [1, 2, 4, 5, 8, 10, 20, 40]
    assert all(20 % d == 0 or 8 % d == 0 for d in (1, 2, 4, 5, 8, 10, 20)) and [d for d in (1, 2, 4, 5, 8, 10, 20) if 20 % d] == [8]
    assert [[pow(g, k, 41) for k in (8, 20)] for g in (2, 3, 4, 5, 6)] == [[10, 1], [1, 40], [18, 1], [18, 1], [10, 40]]
    assert [order(g, 41) for g in (2, 3, 4, 5, 6)] == [20, 8, 10, 20, 40]
    assert [pow(6, k, 41) for k in (1, 2, 4, 8, 16)] == [6, 36, 25, 10, 18]
    assert 25 * 25 == 625 == 15 * 41 + 10 and 10 * 10 == 2 * 41 + 18 and 36 * 36 == 1296 == 31 * 41 + 25 and 18 * 25 == 450 == 10 * 41 + 40
    assert 3 ** 4 == 2 * 41 - 1
    assert [pow(3, k, 41) for k in (1, 2, 4, 8)] == [3, 9, 40, 1]
    assert phi(40) == 16 and phi(12) == 4
    assert [k for k in range(1, 13) if gcd(k, 12) == 1] == [1, 5, 7, 11] and [pow(2, k, 13) for k in (1, 5, 7, 11)] == [2, 6, 11, 7]
    assert way(6, 13) == [1, 6, 10, 8, 9, 2, 12, 7, 3, 5, 4, 11]
    assert pow(6, 3, 41) == 11 and 216 == 5 * 41 + 11 and order(11, 41) == 40
    for p in filter(prime, range(3, 200)):
        assert all(passes(g, p) == (order(g, p) == p - 1) for g in range(1, p))
        g = first_sweeper(p)
        assert sorted(pow(g, k, p) for k in range(1, p) if gcd(k, p - 1) == 1) == [a for a in range(1, p) if order(a, p) == p - 1]
        assert g != 4 and order(4, p) < p - 1
    assert FIRST == {2: [3, 5, 11, 13, 19, 29, 37, 53, 59, 61, 67, 83], 3: [7, 17, 31, 43, 79, 89], 5: [23, 47, 73, 97], 6: [41], 7: [71]}
    assert sum(map(len, FIRST.values())) == 24
    firsts = {p: next(g for g in range(2, p) if passes(g, p)) for p in range(3, 1000) if prime(p)}
    assert max(firsts, key=firsts.get) == 409 and firsts[409] == 21 and sorted(firsts.values())[-2] < 21
    assert [a for a in range(1, 7) if order(a, 7) == 6] == [3, 5]
    assert 2 ** 14 == 565 * 29 - 1 and 2 ** 4 == 16 and pow(2, 14, 29) == 28 and passes(2, 29)
    assert [a for a in range(1, 17) if order(a, 17) == 16] == [3, 5, 6, 7, 10, 11, 12, 14] and pow(3, 8, 17) == 16
    assert way(3, 41) == [1, 3, 9, 27, 40, 38, 32, 14] and 40 // 8 == 5 and 40 // 10 == 4
    tune = way(3, 89)  # the piece for the piano: each key once, and no two notes with the same distances as two others
    assert sorted(tune) == list(range(1, 89))
    apart = [(j - i, tune[j] - tune[i]) for i in range(88) for j in range(i + 1, 88)]
    assert len(apart) == len(set(apart))
    print('ok')
