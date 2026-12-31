"""The numbers of T1 10.7: the two sides of the road modulo 4, the new parts of x^n - 1, the four doors in base 10 and the race."""
from math import isqrt, prod

TOP = 1_000_000
_sieve = bytearray([1]) * (TOP + 1)
_sieve[0] = _sieve[1] = 0
for _d in range(2, isqrt(TOP) + 1):
    if _sieve[_d]:
        _sieve[_d * _d::_d] = bytes(len(range(_d * _d, TOP + 1, _d)))
PRIMES = [p for p in range(TOP + 1) if _sieve[p]]


def factors(m):
    out = []
    for p in PRIMES:
        if p * p > m:
            break
        while m % p == 0:
            out.append(p)
            m //= p
    return out + [m] * (m > 1)


def order(a, q):
    k, x = 1, a % q
    while x != 1:
        k, x = k + 1, x * a % q
    return k


def new_part(n):
    """The coefficients of Phi_n, lowest first: x^n - 1 divided by all Phi_d with d a smaller divisor of n."""
    c = [-1] + [0] * (n - 1) + [1]
    for d in range(1, n):
        if n % d == 0:
            b = new_part(d)
            q = [0] * (len(c) - len(b) + 1)
            for i in reversed(range(len(q))):
                q[i] = c[i + len(b) - 1]
                for j, bj in enumerate(b):
                    c[i + j] -= q[i] * bj
            assert not any(c)
            c = q
    return c


def at(c, x):
    return sum(k * x ** i for i, k in enumerate(c))


def race(marks):
    """Right (3 mod 4) and left (1 mod 4) houses up to each mark."""
    return {x: (sum(1 for p in PRIMES if p <= x and p % 4 == 3), sum(1 for p in PRIMES if p <= x and p % 4 == 1)) for x in marks}


def leads(limit):
    """Pairs (p, right minus left) after each odd house up to the limit."""
    d, out = 0, []
    for p in PRIMES[1:]:
        if p > limit:
            break
        d += 1 if p % 4 == 3 else -1
        out.append((p, d))
    return out


DOORS = {c: sum(1 for p in PRIMES if p < 1000 and p % 10 == c) for c in range(10)}

if __name__ == '__main__':
    assert [p for p in PRIMES[1:12] if p % 4 == 1] == [5, 13, 17, 29, 37] and [p for p in PRIMES[1:9] if p % 4 == 3] == [3, 7, 11, 19, 23]
    assert all(a * b % 4 == (1 if a % 4 == b % 4 else 3) for a in range(1, 60, 2) for b in range(1, 60, 2))
    left = range(1, 12_001, 4)
    assert sum(1 for m in left if m % 3 == 0) * 3 == len(left)
    # the right side: four times the product, less one
    assert 4 * 3 * 7 * 11 - 1 == 923 and factors(923) == [13, 71] and 923 % 4 == 3 and 4 * 5 + 1 == 21 and factors(21) == [3, 7]
    known = [3]
    for _ in range(4):
        m = 4 * prod(known) - 1
        new = [q for q in factors(m) if q % 4 == 3]
        assert new and not set(new) & set(known)
        known.append(new[0])
    # the left side: a square and one
    assert {a: factors(a * a + 1) for a in (2, 4, 6, 8, 10, 12, 18)} == {2: [5], 4: [17], 6: [37], 8: [5, 13], 10: [101], 12: [5, 29], 18: [5, 5, 13]}
    for a in range(2, 900, 2):
        for q in factors(a * a + 1):
            assert q % 4 == 1 and order(a, q) == 4
    assert (2 * 5 * 13) ** 2 + 1 == 16_901 and all(q % 4 == 1 and q not in (5, 13) for q in factors(16_901))
    assert [pow(5, k, 13) for k in range(5)] == [1, 5, 12, 8, 1]
    # the new parts
    shown = {3: [1, 1, 1], 4: [1, 0, 1], 5: [1] * 5, 6: [1, -1, 1], 8: [1, 0, 0, 0, 1], 12: [1, 0, -1, 0, 1]}
    assert all(new_part(n) == c for n, c in shown.items())
    assert {n: (at(new_part(n), 10), factors(at(new_part(n), 10))) for n in (3, 4, 5, 6, 12)} == {
        3: (111, [3, 37]), 4: (101, [101]), 5: (11_111, [41, 271]), 6: (91, [7, 13]), 12: (9901, [9901])}
    assert 9 * 11 * 101 == 9999 and 9 * 11 * 111 * 91 == 999_999 and [pow(10, k, 101) for k in range(5)] == [1, 10, 100, 91, 1]
    assert order(10, 3) == 1 and order(10, 11) == 2 and order(10, 101) == 4
    assert all(prod(at(new_part(d), 10) for d in range(1, n + 1) if n % d == 0) == 10 ** n - 1 for n in range(1, 25))
    assert at(new_part(6), 5) == 21 and at(new_part(12), 2) == 13
    assert all(abs(new_part(n)[0]) == 1 and new_part(n)[-1] == 1 for n in range(1, 60)) and -2 in new_part(105)
    assert all(max(map(abs, new_part(n))) == 1 for n in range(1, 105))
    for n in range(2, 25):
        for a in range(2, 12):
            v = at(new_part(n), a)
            if v < TOP:
                for q in factors(v):
                    assert n % q == 0 or (q % n == 1 and order(a, q) == n)
    # doors and race
    assert DOORS == {0: 0, 1: 40, 2: 1, 3: 42, 4: 0, 5: 1, 6: 0, 7: 46, 8: 0, 9: 38}
    print(race([100, 1000, 10_000, 100_000, 1_000_000]), factors(16901))
    d = dict(leads(TOP))
    assert next(p for p, k in d.items() if k < 0) == 26_861 and d[26_861] == -1 and d[26_863] == 0
    assert min(p for p, k in d.items() if k < 0 and p > 26_863) == 616_841
    print(sum(1 for p, k in d.items() if k < 0), max(k for p, k in d.items() if p < 26861))
    print('all numbers of the tale are right')
