"""The numbers of T1 10.3: the binomial coefficient in the middle of an even row, its size and its primes."""
from math import comb, isqrt

PRIMES = [p for p in range(2, 1000) if all(p % d for d in range(2, isqrt(p) + 1))]
SMALL, LARGE = 10, 30


def middle(n):
    return comb(2 * n, n)


def v(p, m):
    k = 0
    while m % p == 0:
        m, k = m // p, k + 1
    return k


def layers(p, n):
    """For each power p^k up to 2n: the multiples up to 2n, and twice the multiples up to n."""
    out, q = [], p
    while q <= 2 * n:
        out.append((2 * n // q, 2 * (n // q)))
        q *= p
    return out


def factors(n):
    """The primes of the middle number of row 2n with their exponents."""
    return {p: v(p, middle(n)) for p in PRIMES if p <= 2 * n and middle(n) % p == 0}


if __name__ == '__main__':
    assert middle(10) == 184_756 and round(184_756 / 365.25) == 506
    row = [comb(20, k) for k in range(21)]
    assert sum(row) == 2 ** 20 == 4 ** 10 == 1_048_576 and max(row) == row[10] and row == row[::-1]
    assert all(comb(20, k + 1) * (k + 1) == comb(20, k) * (20 - k) for k in range(20)) and row[1] == 20 and row[9] == 167_960
    assert round(4 ** 10 / 20) == 52_429
    # the fence of the size
    for n in range(1, 400):
        assert 4 ** n <= 2 * n * middle(n) and middle(n) < 4 ** n
    assert middle(30) == 118_264_581_564_861_424 and round(4 ** 30 / 60 / 1e16, 1) == 1.9 and round(4 ** 30 / 1e18, 1) == 1.2
    assert middle(3) == 20 and 4 ** 3 == 64 and round(64 / 6, 1) == 10.7
    # who is in it
    assert factors(10) == {2: 2, 11: 1, 13: 1, 17: 1, 19: 1}
    assert factors(30) == {2: 4, 7: 1, 11: 1, 17: 1, 19: 1, 31: 1, 37: 1, 41: 1, 43: 1, 47: 1, 53: 1, 59: 1}
    assert middle(10) % 15 and middle(10) % 12 and middle(10) % 3 and middle(10) % 5
    assert layers(2, 10) == [(10, 10), (5, 4), (2, 2), (1, 0)] and layers(3, 10) == [(6, 6), (2, 2)]
    assert layers(5, 10) == [(4, 4)] and layers(7, 10) == [(2, 2)] and layers(11, 10) == [(1, 0)] == layers(13, 10)
    assert [sum(a for a, _ in layers(p, 10)) for p in (2, 3, 5, 7, 11)] == [18, 8, 4, 2, 1]
    for n in range(1, 300):
        big = middle(n)
        for p in PRIMES:
            if p > 2 * n:
                break
            steps = [a - b for a, b in layers(p, n)]
            k = v(p, big)
            assert set(steps) <= {0, 1} and k == sum(steps) and p ** k <= 2 * n
            if p * p > 2 * n:
                assert k <= 1
            if n < p:
                assert k == 1
            if n >= 3 and 2 * n < 3 * p and p <= n:
                assert k == 0
    assert middle(2) == 6 and v(2, 6) == 1  # n = 2, p = 2: the reason for n >= 3
    # the questions
    assert factors(50)[2] == 3 and factors(50)[3] == 4 and 3 ** 4 == 81 and 3 ** 5 > 100
    assert [p for p in PRIMES if 100 < 3 * p and p <= 50] == [37, 41, 43, 47]
    assert [n for n in range(1, 300) if all(k < 2 for k in factors(n).values())] == [1, 2, 4] and [middle(n) for n in (1, 2, 4)] == [2, 6, 70]
    print('all numbers of the tale are right')
