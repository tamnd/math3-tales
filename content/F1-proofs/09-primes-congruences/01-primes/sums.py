"""The numbers of tale 9.1: which heaps can be laid in equal rows, and what a prime does to a product."""
from math import gcd


def shapes(n):
    """The tables of n parcels with at least two rows and at least two parcels in a row. The number of rows is the smaller one."""
    return [(a, n // a) for a in range(2, n) if a * a <= n and n % a == 0]


def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, n))


def least(n):
    """The least divisor of n from 2 up."""
    return next(d for d in range(2, n + 1) if n % d == 0)


PRIMES = [n for n in range(101) if is_prime(n)]

if __name__ == '__main__':
    assert shapes(24) == [(2, 12), (3, 8), (4, 6)] and shapes(23) == []
    assert [23 % k for k in (2, 3, 4, 5, 6)] == [1, 2, 3, 3, 5]
    assert len(PRIMES) == 25 and PRIMES[:10] == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    for n in range(2, 5000):  # a composite number has a prime divisor whose square is at most n
        p = least(n)
        assert is_prime(p) and (p == n or p * p <= n)
    assert shapes(91) == [(7, 13)] and is_prime(97) and shapes(9) == [(3, 3)] and shapes(15) == [(3, 5)]
    assert 4 * 9 == 6 * 6 == 3 * 12 and 4 % 6 and 9 % 6
    assert [b for b in range(1, 13) if 4 * b % 7 == 0] == [7]
    assert 2 * 4 == 7 + 1 and 3 * 5 == 2 * 7 + 1 and 7 * 14 % 7 == 0
    for p in range(2, 40):  # a prime that divides a product divides one of the two, and each composite number fails somewhere
        good = all((a * b) % p or a % p == 0 or b % p == 0 for a in range(p) for b in range(p))
        assert good == is_prime(p)
        if is_prime(p):  # some multiple of a is one more than a multiple of p
            assert all(any(x * a % p == 1 for x in range(p)) and gcd(a, p) == 1 for a in range(1, 200) if a % p)
    assert all((4 * x - 6 * y) % 2 == 0 for x in range(50) for y in range(50))
    # think about it
    assert 51 == 3 * 17 and 57 == 3 * 19 and is_prime(53) and is_prime(59) and is_prime(199) and 13 * 13 < 199 < 17 * 17
    assert 6 * 6 == 5 * 7 + 1 and 11 * 11 == 121
    assert 4 * 5 % 10 == 0 and 4 % 10 and 5 % 10 and 8 * 35 == 280 and 280 % 7 == 0
    print('ok')
