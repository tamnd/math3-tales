"""The numbers of 5.5: labels that cannot be shortened, and how many of the numbers up to n share nothing with n."""
from fractions import Fraction
from itertools import combinations
from math import gcd, prod


def primes(n):
    """The different primes that divide n."""
    return [p for p in range(2, n + 1) if n % p == 0 and all(p % q for q in range(2, p))]


def phi(n):
    """By the rule of 5.2: a fault is a prime of n that also divides k."""
    p = primes(n)
    return sum((-1) ** j * sum(n // prod(c) for c in combinations(p, j)) for j in range(len(p) + 1))


def stays(n):
    """The labels k of n that cannot be shortened."""
    return [k for k in range(1, n + 1) if gcd(k, n) == 1]


if __name__ == '__main__':
    for n in range(1, 700):
        assert phi(n) == len(stays(n)) == n * prod(1 - Fraction(1, p) for p in primes(n))
        assert phi(n) == sum(Fraction(k, n).denominator == n for k in range(1, n + 1))
    assert stays(12) == [1, 5, 7, 11] and phi(12) == 4 == 12 - 6 - 4 + 2
    divisors = [d for d in range(2, 13) if 12 % d == 0]
    assert divisors == [2, 3, 4, 6, 12] and [12 // d for d in divisors] == [6, 4, 3, 2, 1] and sum(12 // d for d in divisors) == 16
    assert Fraction(90, 360) == Fraction(1, 4) and 90 == 2 * 3 * 3 * 5 and gcd(89, 360) == 1 and Fraction(75, 360) == Fraction(5, 24)
    # no two labels of 360 become the same
    assert len({Fraction(k, 360) for k in range(1, 361)}) == 360
    assert primes(360) == [2, 3, 5] and [360 // p for p in (2, 3, 5)] == [180, 120, 72] and 180 + 120 + 72 == 372
    assert [360 // d for d in (6, 10, 15)] == [60, 36, 24] and 60 + 36 + 24 == 120 and 360 // 30 == 12
    assert phi(360) == 96 == 360 - 372 + 120 - 12 and 360 - 96 == 264
    # each prime takes its own share of what is left
    left, seen = list(range(1, 361)), [360]
    for p in (2, 3, 5):
        gone = [k for k in left if k % p == 0]
        assert len(gone) * p == len(left)
        left = [k for k in left if k % p]
        seen.append(len(left))
    assert seen == [360, 180, 120, 96] and 120 - 60 == 60 and 72 - 36 - 24 + 12 == 24
    # in the other order, 5 first and 2 last, each still takes its own share
    assert 360 // 5 == 72 and 288 // 3 == 96 and 192 // 2 == 96 and 360 - 72 == 288 and 288 - 96 == 192 and 192 - 96 == 96
    assert 360 - 180 - 120 - 72 + 60 + 36 + 24 - 12 == 96
    # the pattern comes back after 30
    assert stays(30) == [1, 7, 11, 13, 17, 19, 23, 29] and phi(30) == 8 and 12 * 8 == 96
    assert stays(360) == [30 * r + c for r in range(12) for c in stays(30)]
    # the prime must divide the number: up to 100 without the multiples of 3
    assert sum(k % 3 != 0 for k in range(1, 101)) == 67 and 100 - 33 == 67 and f'{100 * 2 / 3:.2f}' == '66.67'
    assert [phi(n) for n in (100, 101, 359, 361)] == [40, 100, 358, 342] and primes(359) == [359] and 19 * 19 == 361
    assert primes(100) == [2, 5] and 100 // 2 * 4 // 5 == 40 and [phi(p) for p in (2, 3, 5, 7)] == [1, 2, 4, 6]
    assert phi(210) == 48 and phi(8) == 4 == 8 - 4 and phi(125) == 100 and phi(36) == 12
    # Lehmer: phi(n) divides n - 1 for a prime, and for no other n here
    assert all((n - 1) % phi(n) for n in range(3, 700) if primes(n) != [n])
    print('ok')
