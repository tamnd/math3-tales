"""The numbers of T1 2.2: the flags of the cake, the ring of dancer 5, the hooks and the coats."""
import runpy
from fractions import Fraction
from math import gcd
from pathlib import Path

ONE = runpy.run_path(str(Path(__file__).parent.with_name('01-ord-order') / 'sums.py'))
order, units, way = ONE['order'], ONE['units'], ONE['way']


def phi(n):
    return sum(gcd(k, n) == 1 for k in range(1, n + 1))


def flags(n):
    """{d: the numerators j of the flags j/d on a cake with n slices}."""
    out = {}
    for k in range(1, n + 1):
        f = Fraction(k, n)
        out.setdefault(f.denominator, []).append(f.numerator)
    return dict(sorted(out.items()))


def coats(n):
    """{d: the dancers with d steps on the dial of n}."""
    out = {}
    for a in units(n):
        out.setdefault(order(a, n), []).append(a)
    return dict(sorted(out.items()))


def prime(n):
    return n > 1 and all(n % k for k in range(2, int(n ** .5) + 1))


FLAGS = flags(12)
COATS = coats(13)

if __name__ == '__main__':
    assert FLAGS == {1: [1], 2: [1], 3: [1, 2], 4: [1, 3], 6: [1, 5], 12: [1, 5, 7, 11]}
    assert COATS == {1: [1], 2: [12], 3: [3, 9], 4: [5, 8], 6: [4, 10], 12: [2, 6, 7, 11]}
    assert Fraction(3, 12) == Fraction(1, 4)
    for n in range(1, 200):
        got = flags(n)
        assert sum(len(js) for js in got.values()) == n
        assert all(n % d == 0 and js == [j for j in range(1, d + 1) if gcd(j, d) == 1] and len(js) == phi(d) for d, js in got.items())
        assert list(got) == [d for d in range(1, n + 1) if n % d == 0]
    assert [len(js) for js in flags(10).values()] == [1, 1, 4, 4] and list(flags(10)) == [1, 2, 5, 10]
    assert way(5, 13) == [1, 5, 12, 8] and [x for x in range(13) if pow(x, 4, 13) == 1] == [1, 5, 8, 12]
    assert [order(pow(5, k, 13), 13) for k in (1, 2, 3, 4)] == [4, 2, 4, 1]
    assert [pow(5, k, 13) for k in (1, 2, 3, 4)] == [5, 12, 8, 1]
    for p in filter(prime, range(2, 120)):
        assert {d: len(a) for d, a in coats(p).items()} == {d: phi(d) for d in range(1, p) if (p - 1) % d == 0}
    assert {d: phi(d) for d in range(1, 31) if 30 % d == 0} == {1: 1, 2: 1, 3: 2, 5: 4, 6: 2, 10: 4, 15: 8, 30: 8}
    assert sum((1, 1, 2, 4, 2, 4, 8, 8)) == 30
    assert coats(8) == {1: [1], 2: [3, 5, 7]} and [len(js) for js in flags(4).values()] == [1, 1, 2]
    assert [x for x in range(8) if x * x % 8 == 1] == [1, 3, 5, 7] and (3 - 1) * (3 + 1) == 8
    assert coats(9) == {1: [1], 2: [8], 3: [4, 7], 6: [2, 5]}  # so a composite dial can also behave
    assert flags(20).keys() == {1, 2, 4, 5, 10, 20} and [phi(d) for d in (1, 2, 4, 5, 10, 20)] == [1, 1, 2, 4, 4, 8]
    assert coats(7) == {1: [1], 2: [6], 3: [2, 4], 6: [3, 5]}
    assert coats(15)[2] == [4, 11, 14]
    print('ok')
