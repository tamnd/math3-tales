"""The numbers of T1 10.5: a chain of houses, and the bricks that would be missing without a house between n and 2n."""
from bisect import bisect_right
from math import ceil, comb, floor, isqrt, log, log10, sqrt

TOP = 1_000_200
_sieve = bytearray([1]) * (TOP + 1)
_sieve[0] = _sieve[1] = 0
for _d in range(2, isqrt(TOP) + 1):
    if _sieve[_d]:
        _sieve[_d * _d::_d] = bytes(len(range(_d * _d, TOP + 1, _d)))
PRIMES = [p for p in range(TOP + 1) if _sieve[p]]


def after(n):
    """The first prime larger than n."""
    return PRIMES[bisect_right(PRIMES, n)]


def chain(end):
    """From 2, go each time to the last prime below the double."""
    out = [2]
    while out[-1] < end:
        out.append(PRIMES[bisect_right(PRIMES, 2 * out[-1]) - 1])
    return out


CHAIN = chain(631)


def wall(n):
    """The middle number of row 2n is at least ten to this power."""
    return n * log10(4) - log10(2 * n)


def bricks(n):
    """Without a prime between n and 2n it is less than ten to this power: small primes, then the middle primes."""
    return sqrt(2 * n) * log10(2 * n), 2 * n / 3 * log10(4)


if __name__ == '__main__':
    assert CHAIN == [2, 3, 5, 7, 13, 23, 43, 83, 163, 317, 631] and all(b < 2 * a for a, b in zip(CHAIN, CHAIN[1:], strict=False))
    for n in range(1, 200_000):
        assert n < after(n) <= 2 * n
    for n in range(1, 631):
        assert any(n < q <= 2 * n for q in CHAIN)
    assert [q for q in PRIMES[:40] if 10 < q <= 20] == [11, 13, 17, 19] and after(100) == 101 and after(1000) == 1009
    # the wall and the bricks
    table = {n: (wall(n), sum(bricks(n))) for n in (400, 512, 1000, 5000)}
    assert {n: (floor(a), ceil(b)) for n, (a, b) in table.items()} == {400: (237, 243), 512: (305, 302), 1000: (598, 549), 5000: (3006, 2407)}
    assert bricks(5000)[1] < 2007 and round(wall(1000) - sum(bricks(1000)), 1) == 49.8
    assert isqrt(10_000) == 100 and round(bricks(5000)[0]) == 400 and round(bricks(5000)[1]) == 2007
    assert all(comb(2 * n, n) >= 4 ** n // (2 * n) for n in range(1, 200))
    assert [n for n in range(2, 6000) if wall(n) < sum(bricks(n))][-1] == 467
    # the inequality from y = 32 on
    side = [2 * (1 + 1 / y) * log(y) / y for y in range(32, 5000)]
    assert side == sorted(side, reverse=True) and round(side[0], 3) == .223 and round(log(2) / 3, 3) == .231 and 32 * 32 == 2 * 512
    # what follows
    for k in range(1, 200):
        assert PRIMES[k - 1] <= 2 ** k and PRIMES[k] < 2 * PRIMES[k - 1]
    below = [(b - a, a, b) for a, b in zip(PRIMES, PRIMES[1:], strict=False) if a < 10 ** 6]
    assert max(below) == (114, 492_113, 492_227)
    assert all(after(m * m) < (m + 1) ** 2 for m in range(1, 1000)) and [q for q in PRIMES[:40] if 100 < q < 121] == [101, 103, 107, 109, 113]
    assert 701 ** 2 == 491_401 and 702 ** 2 == 492_804 and isqrt(492_113) == 701 and 2 * 701 == 1402
    assert [n for n in range(1, 2000) if sum(n < q <= 2 * n for q in PRIMES[:600]) == 1] == [1, 2, 3, 5]
    # the questions
    assert after(631) < 1262 and max(q for q in PRIMES if q < 1262) == 1259
    assert all(after(10 ** d) <= 2 * 10 ** d for d in range(6))
    print('all numbers of the tale are right')
