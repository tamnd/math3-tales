"""The numbers of T1 5.4: the strip of 12, the mixed books, the triples of 6, the undoing book of 1 and the stamps on the squares."""
from fractions import Fraction
from itertools import product
from math import gcd, isqrt, log

LIMIT = 300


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


def mix(f, g):
    """The Dirichlet product, made as the machine makes it: each d, each e, and the product goes to page d * e."""
    h = dict.fromkeys(range(1, LIMIT + 1), 0)
    for d in h:
        for e in range(1, LIMIT // d + 1):
            h[d * e] += f[d] * g[e]
    return h


def undo(f):
    g = {1: Fraction(1, f[1])}
    for n in range(2, LIMIT + 1):
        g[n] = -g[1] * sum(f[d] * g[n // d] for d in divisors(n) if d > 1)
    return g


N = range(1, LIMIT + 1)
one, ident, eps = {n: 1 for n in N}, {n: n for n in N}, {n: int(n == 1) for n in N}
tau, sigma = {n: len(divisors(n)) for n in N}, {n: sum(divisors(n)) for n in N}
phi = {n: sum(gcd(k, n) == 1 for k in range(1, n + 1)) for n in N}
omega, big = {n: len(set(primes_in(n))) for n in N}, {n: len(primes_in(n)) for n in N}
mu = {n: 0 if omega[n] < big[n] else (-1) ** big[n] for n in N}
liouville = {n: (-1) ** big[n] for n in N}
square = {n: int(isqrt(n) ** 2 == n) for n in N}

STRIP = divisors(12)
BOOKMARK = [1, -1, -1, 0, -1, 1]
TRIPLES = [(a, b, c) for a, b, c in product(divisors(6), repeat=3) if a * b * c == 6]

if __name__ == '__main__':
    assert STRIP == [1, 2, 3, 4, 6, 12] and all(d * (12 // d) == 12 for d in STRIP) and divisors(9) == [1, 3, 9]
    assert sigma[12] == 28 != 12 * 1 and [phi[d] for d in STRIP] == [1, 1, 2, 2, 2, 4] and sum(phi[d] for d in STRIP) == 12
    assert mix(one, one) == tau and mix(ident, one) == sigma and mix(phi, one) == ident and mix(sigma, eps) == sigma
    assert [phi[d] * tau[12 // d] for d in STRIP] == [6, 4, 6, 4, 4, 4] and [tau[12 // d] for d in STRIP] == [6, 4, 3, 2, 2, 1] and mix(phi, tau) == sigma
    assert mix(phi, one) == mix(one, phi) and mix(mix(phi, sigma), tau) == mix(phi, mix(sigma, tau))
    assert mix(phi, {n: one[n] + mu[n] for n in N}) == {n: ident[n] + mix(phi, mu)[n] for n in N}
    assert len(TRIPLES) == 9 and [sum(a * b == d for a, b, c in TRIPLES) for d in (1, 2, 3, 6)] == [1, 2, 2, 4]
    assert [sum(b * c == e for a, b, c in TRIPLES) for e in (6, 3, 2, 1)] == [4, 2, 2, 1]
    assert sorted(a * b for a in divisors(4) for b in divisors(3)) == STRIP and sigma[4] * sigma[3] == 7 * 4 == 28
    g = undo(one)
    assert [g[n] for n in range(1, 7)] == BOOKMARK and g == mu and mix(one, g) == eps
    assert mix(mix(sigma, one), g) == sigma and undo({n: 3 for n in N})[1] == Fraction(1, 3) and omega[1] == 0 and log(1) == 0
    spots = mix(liouville, one)
    assert spots == square and [spots[n] for n in range(1, 11)] == [1, 0, 0, 1, 0, 0, 0, 0, 1, 0]
    assert all(square[m * n] == square[m] * square[n] for m in range(1, 18) for n in range(1, 18) if gcd(m, n) == 1)
    for f, g in ((phi, tau), (sigma, liouville), (mu, ident)):  # a mixture of multiplicative books is multiplicative, and so is the undoing book
        for h in (mix(f, g), undo(f)):
            assert all(h[m * n] == h[m] * h[n] for m in range(1, 18) for n in range(1, 18) if gcd(m, n) == 1)
    assert all(omega[p ** k] == one[p ** k] for p in (2, 3, 5, 7) for k in (1, 2)) and omega[6] == 2
    assert mix(ident, ident)[12] == 72 == 12 * tau[12] and all(mix(ident, ident)[n] == n * tau[n] for n in N)
    assert mix(tau, mu) == one and tau[4] - tau[2] + 0 == 1
