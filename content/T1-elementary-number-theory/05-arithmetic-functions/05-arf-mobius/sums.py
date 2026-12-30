"""The numbers of T1 5.5: the stamps, the strings and rings of beads, the lamps of 12 and the balance of the first hundred stamps."""
from itertools import accumulate, product
from math import gcd, isclose, log


def primes_in(n):
    out, p = [], 2
    while n > 1:
        while n % p == 0:
            out.append(p)
            n //= p
        p += 1
    return out


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def mu(n):
    blocks = primes_in(n)
    return 0 if len(set(blocks)) < len(blocks) else (-1) ** len(blocks)


def back(g, n):
    """From the book of sums back to the book: the stamp of d times page n / d."""
    return sum(mu(d) * g(n // d) for d in divisors(n))


def block(s):
    """The shortest string that gives s when it is written several times."""
    return next(s[:d] for d in divisors(len(s)) if s[:d] * (len(s) // d) == s)


def strings(n, a=2):
    return list(product(range(a), repeat=n))


def rings(n):
    """One string for each ring: the first of its turns in the order of the alphabet."""
    return sorted({min(s[k:] + s[:k] for k in range(n)) for s in strings(n) if block(s) == s})


def irreducible(n, p):
    """How many polynomials with leading coefficient 1 and degree n cannot be split modulo p."""
    def times(f, g):
        h = [0] * (len(f) + len(g) - 1)
        for i, x in enumerate(f):
            for j, y in enumerate(g):
                h[i + j] = (h[i + j] + x * y) % p
        return tuple(h)

    def monic(k):
        return [(*low, 1) for low in product(range(p), repeat=k)]
    split = {times(f, g) for k in range(1, n // 2 + 1) for f in monic(k) for g in monic(n - k)}
    return len(monic(n)) - len(split)


HONEST = {n: sum(block(s) == s for s in strings(n)) for n in range(1, 9)}
KINDS = {d: sum(len(block(s)) == d for s in strings(6)) for d in divisors(6)}
RINGS = rings(6)
STAMPS = [mu(n) for n in range(1, 101)]
SAMPLE = (0, 0, 1, 0, 1, 1)  # the string that is cut out of one ring in six ways

if __name__ == '__main__':
    assert [HONEST[n] for n in range(1, 9)] == [2, 2, 6, 12, 30, 54, 126, 240] and KINDS == {1: 2, 2: 2, 3: 6, 6: 54}
    assert 64 - 8 - 4 == 52 and 64 - 8 - 4 + 2 == 54 and [mu(n) for n in range(1, 7)] == [1, -1, -1, 0, -1, 1]
    threes, pairs = ([s for s in strings(6) if s[:d] * (6 // d) == s] for d in (3, 2))
    assert len(threes) == 8 and len(pairs) == 4 and sorted(set(threes) & set(pairs)) == [(0,) * 6, (1,) * 6]
    assert [mu(d) for d in divisors(30)] == [1, -1, -1, -1, 1, 1, 1, -1] and [mu(d) for d in divisors(12)] == [1, -1, -1, 0, 1, 0]
    assert all(sum(mu(d) for d in divisors(n)) == (n == 1) for n in range(1, 2000))
    for n in range(2, 500):  # the pairs: with and without the smallest prime
        p, free = primes_in(n)[0], {d for d in divisors(n) if mu(d)}
        assert free == {x for d in free if d % p for x in (d, d * p)} and all(mu(d * p) == -mu(d) for d in free if d % p)
    assert 54 / 6 == 9 == len(RINGS) and len({SAMPLE[k:] + SAMPLE[:k] for k in range(6)}) == 6 and 64 % 6 == 4
    assert [HONEST[n] // n for n in range(1, 9)] == [2, 1, 2, 3, 6, 9, 18, 30] == [back(lambda k: 2 ** k, n) // n for n in range(1, 9)]
    assert all(back(lambda k, a=a: a ** k, n) % n == 0 for a in range(1, 6) for n in range(1, 60))
    assert 2 ** 7 - 2 == 126 == 7 * 18 and all((a ** p - a) % p == 0 for p in (2, 3, 5, 7, 11, 13) for a in range(1, 30)) and (2 ** 4 - 2) % 4 == 2
    sigma, tau = (lambda n: sum(divisors(n))), (lambda n: len(divisors(n)))
    phi = lambda n: sum(gcd(k, n) == 1 for k in range(1, n + 1))  # noqa: E731
    assert [28 - 12 - 7 + 3, 6 - 4 - 3 + 2, 12 - 6 - 4 + 2, 4096 - 64 - 16 + 4] == [12, 1, 4, 4020]
    assert [back(g, 12) for g in (sigma, tau, int, lambda k: 2 ** k)] == [12, 1, 4, 4020] and isclose(back(log, 12), 0, abs_tol=1e-12)
    assert all(back(sigma, n) == n and back(tau, n) == 1 and back(int, n) == phi(n) for n in range(1, 300))
    assert all(isclose(back(log, n), log(primes_in(n)[0]) if len(set(primes_in(n))) == 1 else 0, abs_tol=1e-9) for n in range(2, 300))
    assert isclose(12 * (1 - 1 / 2) * (1 - 1 / 3), 4) and 1000 - 500 - 200 + 100 == 400 == phi(1000) and [mu(d) for d in (1, 2, 5, 10)] == [1, -1, -1, 1]
    assert irreducible(4, 2) == 3 == HONEST[4] // 4 and [irreducible(n, 2) for n in range(1, 7)] == [2, 1, 2, 3, 6, 9]
    assert (STAMPS.count(1), STAMPS.count(-1), STAMPS.count(0)) == (31, 30, 39)
    assert (min(accumulate(STAMPS)), max(accumulate(STAMPS)), sum(STAMPS)) == (-4, 2, 1)
    assert back(lambda k: 3 ** k, 4) == 81 - 9 == 72 and 72 // 4 == 18 and sum(mu(d) for d in divisors(60)) == 0
    assert back(int, 60) == 60 - 30 - 20 - 12 + 10 + 6 + 4 - 2 == 16
