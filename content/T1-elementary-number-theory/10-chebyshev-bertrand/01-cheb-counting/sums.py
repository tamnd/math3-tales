"""The numbers of T1 10.1: the houses at the primes, the dark parts and the weights of the houses."""
from bisect import bisect_right
from math import factorial, isqrt, lcm, log, prod

LIMIT = 1_000_000


def sieve(n):
    """The primes up to n."""
    free = bytearray([1]) * (n + 1)
    free[:2] = b'\0\0'
    for p in range(2, isqrt(n) + 1):
        if free[p]:
            free[p * p::p] = bytes(len(range(p * p, n + 1, p)))
    return [k for k in range(n + 1) if free[k]]


PRIMES = sieve(LIMIT)


def pi(x):
    """The number of houses up to stone x."""
    return bisect_right(PRIMES, x)


def theta(x):
    return sum(log(p) for p in PRIMES[:pi(x)])


def psi(x):
    """Each prime p counts log p for each of its powers up to x."""
    total = 0.0
    for p in PRIMES[:pi(x)]:
        q = p
        while q <= x:
            total += log(p)
            q *= p
    return total


ROWS = (10, 100, 1000, 10_000, 1_000_000)
COUNT = {10: 4, 100: 25, 1000: 168, 10_000: 1229, 100_000: 9592, 1_000_000: 78_498}
BLOCKS = [pi(100 * k + 100) - pi(100 * k) for k in range(10)]
DARK = (113, 127)

if __name__ == '__main__':
    assert [p for p in PRIMES if p <= 30] == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    assert all(pi(x) == c for x, c in COUNT.items())
    assert [round(x / COUNT[x], 1) for x in COUNT] == [2.5, 4.0, 6.0, 8.1, 10.4, 12.7]
    # a stone is free exactly if no earlier house divides it
    houses = []
    for m in range(2, 2000):
        if all(m % p for p in houses):
            houses.append(m)
    assert houses == [p for p in PRIMES if p < 2000]
    # the wrong order and the wrong sign
    assert 250 - COUNT[1000] == 82
    k = pi(113)
    assert PRIMES[k - 1:k + 2] == [113, 127, 131] and 127 - 113 - 1 == 13 and 113 + 11 == 124
    gaps = [(b - a, a) for a, b in zip(PRIMES, PRIMES[1:], strict=False)]
    assert next(a for g, a in gaps if g - 1 >= 13) == 113
    assert {101, 103, 107, 109} <= set(PRIMES)
    # n! + 2 to n! + n
    assert factorial(6) == 720 and [(720 + d) % d for d in range(2, 7)] == [0] * 5
    assert all((factorial(n) + d) % d == 0 for n in range(2, 60) for d in range(2, n + 1))
    # the growth by 2.3 and the formula
    assert round(log(10), 3) == 2.303
    assert [round(x / log(x)) for x in (100, 1000, 1_000_000)] == [22, 145, 72_382]
    assert round(100 * (1 - 72_382 / 78_498)) == 8
    # near a million, and the first hundred by the logarithm
    near = COUNT[1_000_000] - pi(900_000)
    assert near == 7224 and round(100_000 / near, 1) == round(log(1_000_000), 1) == 13.8
    assert round(sum(1 / log(m) for m in range(2, 100))) == 30
    assert round(log(2), 2) == 0.69 and round(log(3), 2) == 1.10 and round(log(6), 2) == 1.79
    assert BLOCKS == [25, 21, 16, 16, 17, 14, 16, 14, 15, 14] and sum(BLOCKS) == 168
    # the weights
    assert prod((2, 3, 5, 7)) == 210 and round(theta(10), 2) == round(log(210), 2) == 5.35
    assert lcm(*range(1, 11)) == 2520 and round(psi(10), 2) == round(log(2520), 2) == 7.83
    assert all(abs(psi(x) - log(lcm(*range(1, x + 1)))) < 1e-6 for x in range(1, 300))
    assert [round(theta(x), 1) for x in (100, 1000)] == [83.7, 956.2]
    assert [round(psi(x), 1) for x in (100, 1000)] == [94.0, 996.7]
    powers = [m for m in range(2, 101) if m not in PRIMES[:25] and any(p ** e == m for p in PRIMES[:4] for e in range(2, 7))]
    assert powers == [4, 8, 9, 16, 25, 27, 32, 49, 64, 81]
    assert pi(50) == 15
    # the history card: the 100 numbers before 10,000,000 and the 100 after
    prime = lambda m: all(m % p for p in PRIMES[:pi(isqrt(m))])
    assert sum(map(prime, range(9_999_900, 10_000_000))) == 9 and sum(map(prime, range(10_000_001, 10_000_101))) == 2
    print('all numbers of the tale are right')
