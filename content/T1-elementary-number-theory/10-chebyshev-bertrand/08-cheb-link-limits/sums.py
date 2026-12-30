"""The numbers of T1 10.8: ratio and difference, a stair between two fences, x/log x and li(x), and the lantern with less oil."""
from math import isqrt, log

TOP = 1_010_000
_sieve = bytearray([1]) * (TOP + 1)
_sieve[0] = _sieve[1] = 0
for _d in range(2, isqrt(TOP) + 1):
    if _sieve[_d]:
        _sieve[_d * _d::_d] = bytes(len(range(_d * _d, TOP + 1, _d)))
PRIMES = [p for p in range(TOP + 1) if _sieve[p]]
# counted up to a million here; the larger values are the known ones (OEIS A006880)
COUNT = {10 ** k: sum(_sieve[:10 ** k + 1]) for k in range(1, 7)} | {10 ** 7: 664_579, 10 ** 8: 5_761_455, 10 ** 9: 50_847_534}


def li(x):
    """The area under 1/log t from 2 to x, by the series of the logarithmic integral."""
    def whole(y):
        u, term, total = log(y), 1., 0.
        for k in range(1, 200):
            term *= u / k
            total += term / k
        return .5772156649015329 + log(u) + total
    return whole(x) - whole(2)


def stair(x):
    """The largest power of 2 that is not larger than x."""
    return 1 << (int(x).bit_length() - 1)


def widest(lo, hi):
    """The largest (q - p)/p for neighbouring primes p, q with lo <= p < hi."""
    return max(((q - p) / p, p, q) for p, q in zip(PRIMES, PRIMES[1:], strict=False) if lo <= p < hi)


def last_dark(num, den):
    """The last n up to a million with no prime p, n < p <= n + n * num / den."""
    out = 0
    for p, q in zip(PRIMES, PRIMES[1:], strict=False):
        if p > 1_000_000:
            break
        n = min(q - 1, (q * den - 1) // (den + num))
        if n >= p:
            out = n
    return out


WIDE = {k: widest(10 ** k, 10 ** (k + 1)) for k in range(1, 6)}

if __name__ == '__main__':
    for k in (1, 2, 3):
        x = 10 ** k
        assert (x * x + x) - x * x == x and abs((x * x + x) / (x * x) - 1 - 1 / x) < 1e-12
    assert all(x < 2 * stair(x) <= 2 * x for x in range(1, 5000)) and [stair(x) for x in (64, 127, 128)] == [64, 64, 128]
    # a midpoint sum as a check of li
    for x in (1000, 10_000):
        assert abs(sum(1 / log(2 + (x - 2) * (i + .5) / 400_000) for i in range(400_000)) * (x - 2) / 400_000 - li(x)) < .01
    rows = {x: (round(x / log(x)), round(li(x)), round(COUNT[x] / (x / log(x)), 3), COUNT[x] - round(x / log(x))) for x in (1000, 10 ** 6, 10 ** 9)}
    assert rows == {1000: (145, 177, 1.161, 23), 10 ** 6: (72_382, 78_627, 1.084, 6116), 10 ** 9: (48_254_942, 50_849_234, 1.054, 2_592_592)}
    assert [COUNT[10 ** k] for k in (3, 6)] == [168, 78_498] and 39_322 + 39_175 + 1 == COUNT[10 ** 6]
    assert 50_849_234 - COUNT[10 ** 9] == 1700 and 78_627 - 78_498 == 129 and .05 < 2_592_592 / COUNT[10 ** 9] < .052 and 1700 / COUNT[10 ** 9] < 1 / 29_000
    assert all(COUNT[10 ** k] / (10 ** k / log(10 ** k)) > COUNT[10 ** (k + 1)] / (10 ** (k + 1) / log(10 ** (k + 1))) for k in range(3, 9))
    assert 18.42 < log(1e8) < 18.43 and 20.72 < log(1e9) < 20.73
    assert .09 < log(1.1) < .1 and round(log(1e6), 1) == 13.8 and round(log(1.1e6), 1) == 13.9 and 2900 < 365 * 8 < 3000
    # the lantern with less oil, all stones up to a million
    assert {a: last_dark(1, a) for a in (1, 10, 100, 1000)} == {1: 0, 10: 115, 100: 2478, 1000: 48_682}
    assert WIDE[3][1:] == (1327, 1361) and round(WIDE[3][0], 3) == .026
    for n, p in ((100, 5), (1000, 5), (100, 2)):
        v, q = 0, n
        while q:
            q //= p
            v += q
        assert v == {(100, 5): 24, (1000, 5): 249, (100, 2): 97}[n, p]
    print('all numbers of the tale are right')
