"""The numbers of T1 10.4: a lid on the product of the primes, a load for each prime, and two fences for their number."""
from bisect import bisect_right
from math import ceil, comb, floor, isqrt, log, prod, sqrt

TOP = 1_000_000
_sieve = bytearray([1]) * (TOP + 1)
_sieve[0] = _sieve[1] = 0
for _d in range(2, isqrt(TOP) + 1):
    if _sieve[_d]:
        _sieve[_d * _d::_d] = bytes(len(range(_d * _d, TOP + 1, _d)))
PRIMES = [p for p in range(TOP + 1) if _sieve[p]]
PI = {10 ** 2: 25, 10 ** 3: 168, 10 ** 4: 1229, 10 ** 5: 9592, 10 ** 6: 78_498, 10 ** 7: 664_579, 10 ** 8: 5_761_455,
      10 ** 9: 50_847_534, 10 ** 10: 455_052_511, 10 ** 11: 4_118_054_813, 10 ** 12: 37_607_912_018}


def pi(x):
    return bisect_right(PRIMES, x)


def lower(x):
    """At least so many primes up to an even x."""
    return log(2) * x / log(x) - 1


def upper(x):
    """At most so many primes up to x."""
    return sqrt(x) + 2 * log(4) * x / log(x)


def loads(n):
    """The power of each prime in the middle number of row 2n."""
    out = {}
    for p in PRIMES[:pi(2 * n)]:
        m, q = comb(2 * n, n), 1
        while m % p == 0:
            m, q = m // p, q * p
        if q > 1:
            out[p] = q
    return out


if __name__ == '__main__':
    # the box between stone 500 and stone 1000
    assert pi(1000) - pi(500) == 73 and 500 ** 111 < 4 ** 500 < 500 ** 112
    assert prod(p for p in PRIMES if 500 < p <= 1000) < 4 ** 500
    halves, n = [], 1000
    while n > 1:
        n //= 2
        halves.append(n)
    assert halves == [500, 250, 125, 62, 31, 15, 7, 3, 1] and sum(halves) == 994
    # the product of all primes up to n is less than 4^n
    product, primes = 1, set(PRIMES[:200])
    for n in range(1, 1200):
        product *= n if n in primes else 1
        assert product < 4 ** n
    assert prod(PRIMES[:4]) == 210 and prod(PRIMES[:8]) == 9_699_690 and prod(PRIMES[:10]) == 6_469_693_230
    assert 4 ** 10 == 1_048_576 and round(4 ** 20 / 1e12, 1) == 1.1 and round(4 ** 30 / 1e18, 1) == 1.2
    for m in range(1, 300):  # the odd case
        assert comb(2 * m + 1, m) == comb(2 * m + 1, m + 1) and comb(2 * m + 1, m) <= 4 ** m
        assert all(comb(2 * m + 1, m) % p == 0 for p in PRIMES[:120] if m + 1 < p <= 2 * m + 1)
    # the loads
    assert prod(loads(30).values()) == comb(60, 30) and max(loads(30).values()) == 59 and len(loads(30)) == 12 and loads(30)[2] == 16
    for n in range(1, 300):
        assert max(loads(n).values()) <= 2 * n and 4 ** n <= 2 * n * comb(2 * n, n) <= (2 * n) ** (pi(2 * n) + 1)
    # the fences
    assert all(lower(x) <= pi(x) < upper(x) for x in range(2, 3000)) and log(3) < 1.2 * sqrt(3)
    for x, low, high in ((100, 15, 70), (1000, 100, 432), (10 ** 6, 50_171, 201_686)):
        assert ceil(lower(x)) == low and floor(upper(x)) == high and low <= pi(x) == PI[x] <= high, (lower(x), upper(x))
    assert all(lower(x) < c < upper(x) for x, c in PI.items())
    assert round(log(2), 2) == .69 and round(2 * log(4), 2) == 2.77 and round(log(500), 1) == 6.2 and round(500 * log(4) / log(500), 1) == 111.5
    assert all(log(2) / 2 * n / log(n) <= pi(n) + 1e-12 and pi(n) < 4 * n / log(n) for n in range(2, 20_000))
    assert 2 / 2.718281828 < 4 - 2 * log(4)  # log n < 1.22 sqrt n, because log n / sqrt n is at most 2/e
    assert 4 ** 500 > 1000 * 10 ** 298 and 1000 ** 99 == 10 ** 297
    assert all(sqrt(n) < .74 * n / log(n) for n in range(2, 5000)) and 2 * log(4) + .74 < 4
    assert all(lower(n) >= log(2) / 2 * n / log(n) for n in range(8, 5000))
    assert round(1000 * log(2), 1) == 693.1 and round(log(1000), 3) == 6.908 and round(1000 * log(2) / log(1000), 1) == 100.3
    assert round(log(10 ** 6), 1) == 13.8 and round(log(1000), 1) == 6.9
    # the share
    assert [round(100 * c / x, 1) for x, c in PI.items()][::4] == [25.0, 7.8, 4.6] and round(100 * PI[10 ** 12] / 10 ** 12, 1) == 3.8
    assert round(100 * upper(10 ** 12) / 10 ** 12) == 10 and round(100 * upper(10 ** 6) / 10 ** 6) == 20
    # the questions
    assert ceil(lower(10 ** 4)) == 752 and floor(upper(10 ** 4)) == 3110 and floor(500 * log(4) / log(500)) == 111
    print('all numbers of the tale are right')
