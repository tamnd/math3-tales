"""The numbers of T1 5.2: the cuts of 12, the grid of 72, the three light suitcases of 360 and the rule for each counter."""
from math import gcd, isqrt, log

LIMIT = 400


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


tau = {n: len(divisors(n)) for n in range(1, 2 * LIMIT)}
sigma = {n: sum(divisors(n)) for n in range(1, 2 * LIMIT)}
phi = {n: sum(gcd(k, n) == 1 for k in range(1, n + 1)) for n in range(1, 2 * LIMIT)}
omega = {n: len(set(primes_in(n))) for n in range(1, 2 * LIMIT)}
big = {n: len(primes_in(n)) for n in range(1, 2 * LIMIT)}
mu = {n: 0 if omega[n] < big[n] else (-1) ** big[n] for n in range(1, 2 * LIMIT)}
liouville = {n: (-1) ** big[n] for n in range(1, 2 * LIMIT)}
eps = {n: int(n == 1) for n in range(1, 2 * LIMIT)}
mangoldt = {n: log(primes_in(n)[0]) if omega[n] == 1 else 0.0 for n in range(1, 2 * LIMIT)}

CUT = {m: [[d * e for d in divisors(m)] for e in divisors(12 // m)] for m in (4, 2)}  # rows: divisors of the other part
LAMPS = {(k % 4, k % 3): k for k in range(1, 13)}
PARTS = [8, 9, 5]

if __name__ == '__main__':
    assert CUT[4] == [[1, 2, 4], [3, 6, 12]] and sorted(x for r in CUT[2] for x in r) == [1, 2, 2, 3, 4, 6, 6, 12]
    assert tau[2] * tau[6] == 8 and tau[12] == 6 and tau[4] == 3 and tau[2] ** 2 == 4 and phi[4] == 2 and phi[2] == 1
    assert len(LAMPS) == 12 and all((gcd(k, 12) == 1) == (gcd(r, 4) == 1 and gcd(s, 3) == 1) for (r, s), k in LAMPS.items())
    assert phi[12] == phi[4] * phi[3] == 4
    assert [[f[n] for n in PARTS] for f in (tau, sigma, phi)] == [[4, 3, 2], [15, 13, 6], [4, 6, 4]] and [f[360] for f in (tau, sigma, phi)] == [24, 1170, 96]
    assert divisors(72) == sorted(2 ** i * 3 ** j for i in range(4) for j in range(3)) and tau[72] == 12
    assert sigma[72] == 15 * 13 == 195 == 15 + 45 + 135 and phi[72] == 24
    assert [phi[d] for d in (1, 2, 4, 8)] == [1, 1, 2, 4] and [phi[d] for d in (1, 3, 9)] == [1, 2, 6] and 8 * 9 == 72
    assert 1 + 2 + 4 + 8 == 16 - 1 and 2 * (1 + 3 + 9) == 27 - 1 and sigma[28] == sigma[4] * sigma[7] == 7 * 8 == 56 == 2 * 28
    assert sum(divisors(28)[:-1]) == 28
    assert [omega[2], omega[3], omega[6]] == [1, 1, 2] and mangoldt[6] == 0 < mangoldt[2] * mangoldt[3] and 89 * 97 == 8633 and primes_in(8633) == [89, 97]
    assert [(tau[q], sigma[q], phi[q]) for q in (4, 8, 9, 5, 7)] == [(3, 7, 2), (4, 15, 4), (3, 13, 6), (2, 6, 4), (2, 8, 6)]
    assert sum(divisors(343)) == 400 == 20 ** 2 and 5040 == 16 * 9 * 5 * 7 and 5 * 3 * 2 * 2 == 60 and 2520 == 8 * 9 * 5 * 7
    # the rule of each counter, checked for all pairs m, n with mn <= LIMIT
    pairs = [(m, n) for m in range(1, LIMIT + 1) for n in range(1, LIMIT // m + 1)]
    for f in (tau, sigma, phi, mu, liouville, eps):
        assert f[1] == 1 and all(f[m * n] == f[m] * f[n] for m, n in pairs if gcd(m, n) == 1)
    for f in (liouville, eps):
        assert all(f[m * n] == f[m] * f[n] for m, n in pairs)
    for f in (tau, sigma, phi, mu):
        assert any(f[m * n] != f[m] * f[n] for m, n in pairs)
    assert all(omega[m * n] == omega[m] + omega[n] for m, n in pairs if gcd(m, n) == 1)
    assert all(big[m * n] == big[m] + big[n] for m, n in pairs) and omega[4] == 1
    for m, n in pairs:  # each divisor of mn is d * e in exactly one way when m and n are strangers
        assert (len({d * e for d in divisors(m) for e in divisors(n)}) == tau[m] * tau[n]) == (gcd(m, n) == 1)
        if gcd(m, n) == 1:
            assert sorted(d * e for d in divisors(m) for e in divisors(n)) == divisors(m * n)
    assert all(sum(phi[d] for d in divisors(n)) == n for n in range(1, LIMIT))
    for p in (2, 3, 5, 7):
        for a in range(1, 4):
            assert sigma[p ** a] * (p - 1) == p ** (a + 1) - 1 and phi[p ** a] == p ** a - p ** (a - 1)
    # the questions at the end
    assert tau[200] == tau[8] * tau[25] == 12 and sigma[200] == 15 * 31 == 465 and phi[200] == 4 * 20 == 80
    two = {n: 2 ** omega[n] for n in tau}
    assert all(two[m * n] == two[m] * two[n] for m, n in pairs if gcd(m, n) == 1) and two[4] == 2 != two[2] ** 2 and isqrt(400) == 20
