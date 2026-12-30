"""The numbers of T1 10.2: how often a prime is in a product of many numbers, and the carries of an addition."""
from math import comb, factorial

GATE = 100
DIGITS = str(factorial(GATE))
PRIMES = [p for p in range(2, 100) if all(p % d for d in range(2, p))]


def v(p, n):
    """How often the prime p is in n."""
    k = 0
    while n % p == 0:
        n, k = n // p, k + 1
    return k


def layers(p, n):
    """The numbers n // p, n // p^2 and so on, as long as they are not 0."""
    out, q = [], p
    while q <= n:
        out.append(n // q)
        q *= p
    return out


def digits(n, p):
    """The digits of n in base p, the last one first."""
    out = []
    while n:
        n, d = divmod(n, p)
        out.append(d)
    return out


def carries(m, n, p):
    """The columns, counted from the right, that send a carry to the left when m and n are added in base p."""
    out, c, k = [], 0, 0
    while m or n or c:
        c = (m % p + n % p + c) // p
        if c:
            out.append(k)
        m, n, k = m // p, n // p, k + 1
    return out


SUMS = ((10, 20, 2), (5, 3, 2), (16, 16, 2), (9, 9, 3))

if __name__ == '__main__':
    assert len(DIGITS) == 158 and DIGITS.endswith('0' * 24) and DIGITS[-25] != '0'
    assert factorial(10) == 3_628_800
    # the wrong way: zeros of the factors
    assert sum(len(str(m)) - len(str(m).rstrip('0')) for m in range(1, 101)) == 11 and 24 - 11 == 13
    # the exponent
    assert 40 == 2 ** 3 * 5 and v(2, 40) == 3 and v(5, 40) == 1 and v(7, 40) == 0
    assert all(v(p, m * n) == v(p, m) + v(p, n) for p in (2, 3, 5, 7) for m in range(1, 80) for n in range(1, 80))
    assert 4 % 6 and 9 % 6 and 4 * 9 == 6 ** 2
    # the marks above the stones
    assert layers(2, 30) == [15, 7, 3, 1] and sum(layers(2, 30)) == 26 == v(2, factorial(30))
    assert {p: (layers(p, 100), sum(layers(p, 100))) for p in (2, 3, 5, 7, 11)} == {
        2: ([50, 25, 12, 6, 3, 1], 97), 3: ([33, 11, 3, 1], 48), 5: ([20, 4], 24), 7: ([14, 2], 16), 11: ([9], 9)}
    assert 97 - 24 == 73
    # the formula of Legendre in both forms
    for p in (2, 3, 5, 7, 11, 13):
        for n in range(1, 300):
            assert v(p, factorial(n)) == sum(layers(p, n)) == (n - sum(digits(n, p))) // (p - 1)
    assert digits(30, 2) == [0, 1, 1, 1, 1] and 30 - 4 == 26 and 16 + 8 + 4 + 2 == 30
    assert digits(100, 5) == [0, 0, 4] and (100 - 4) // 4 == 24
    assert digits(100, 3) == [1, 0, 2, 0, 1] and (100 - 4) // 2 == 48
    # Kummer
    assert [(comb(m + n, m), len(carries(m, n, p))) for m, n, p in SUMS] == [(30_045_015, 0), (56, 3), (601_080_390, 1), (48_620, 0)]
    assert 56 == 2 ** 3 * 7
    assert all(v(p, comb(m + n, m)) == len(carries(m, n, p)) for p in (2, 3, 5) for m in range(1, 70) for n in range(1, 70))
    assert all(sum(digits(m, p)) + sum(digits(n, p)) - sum(digits(m + n, p)) == (p - 1) * len(carries(m, n, p))
               for p in (2, 3, 5, 7) for m in range(80) for n in range(80))
    assert all(comb(31, k) % 2 for k in range(32)) and [comb(5, k) for k in range(6)] == [1, 5, 10, 10, 5, 1]
    assert all(sum(comb(n, k) % 2 for k in range(n + 1)) == 2 ** sum(digits(n, 2)) for n in range(130))
    # the questions
    assert v(5, factorial(1000)) == 249 == 200 + 40 + 8 + 1 and factorial(24) % 10 ** 5 and factorial(25) % 10 ** 6 == 0 and v(5, factorial(24)) == 4
    assert comb(2, 1) % 2 == comb(4, 2) % 2 == comb(6, 3) % 2 == 0 and all(comb(2 * n, n) % 2 == 0 for n in range(1, 200))
    print('all numbers of the tale are right')
