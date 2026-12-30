"""The numbers of T1 11.3: two machines that must agree, the pairs of questions, and the coin."""
from math import gcd


def prime(n):
    return n > 1 and all(n % d for d in range(2, int(n**.5) + 1))


def units(n):
    return [a for a in range(1, n) if gcd(a, n) == 1]


def symbol(a, n):
    """The Jacobi symbol (a/n) for odd n, only by turning over: no part of n is needed."""
    a, s = a % n, 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                s = -s
        a, n = n, a
        if a % 4 == n % 4 == 3:
            s = -s
        a %= n
    return s if n == 1 else 0


def half(a, n):
    return pow(a, (n - 1) // 2, n)


def signed(x, n):
    return x - n if x == n - 1 else x


def agree(a, n):
    return symbol(a, n) != 0 and (half(a, n) - symbol(a, n)) % n == 0


def fooled(n):
    return [a for a in units(n) if agree(a, n)]


def counts(n):
    """Units, units with a^(n-1) = 1, units for which the two machines agree."""
    return len(units(n)), sum(pow(a, n - 1, n) == 1 for a in units(n)), len(fooled(n))


ROW13 = [signed(half(a, 13), 13) for a in range(1, 13)]
SQUARES13 = sorted({s * s % 13 for s in range(1, 13)})
TABLE15 = [(a, half(a, 15), symbol(a, 15)) for a in units(15)]
FOOLED15 = fooled(15)
COUNTS = {n: counts(n) for n in (15, 341, 561, 1105, 1729)}


def legendre(a, p):
    return 0 if a % p == 0 else 1 if any(s * s % p == a % p for s in range(1, p)) else -1


if __name__ == '__main__':
    assert ROW13 == [1, -1, 1, 1, -1, -1, -1, -1, 1, 1, -1, 1] and SQUARES13 == [1, 3, 4, 9, 10, 12]
    assert 2**6 == 64 == 5 * 13 - 1 and 3**6 == 729 == 56 * 13 + 1 and 4 * 4 == 13 + 3
    assert symbol(5, 577) == symbol(2, 5) == -1 and 577 == 115 * 5 + 2 and half(5, 577) == 576 and prime(577) and 577 % 4 == 1
    assert symbol(7, 15) == -1 and half(7, 15) == 13 and 7 % 4 == 15 % 4 == 3 and 15 % 7 == 1
    assert symbol(5, 561) == 1 and 561 == 112 * 5 + 1 and half(5, 561) == 67 and pow(5, 560, 561) == 1 and 561 % 4 == 1
    assert half(2, 561) == 1 and symbol(2, 561) == 1 and 561 % 8 == 1
    assert TABLE15 == [(1, 1, 1), (2, 8, 1), (4, 4, 1), (7, 13, -1), (8, 2, 1), (11, 11, -1), (13, 7, -1), (14, 14, -1)] and FOOLED15 == [1, 14]
    assert [a * 2 % 15 for a in FOOLED15] == [2, 13]
    assert 11 % 3 == 2 and 11 % 5 == 1 and symbol(11, 15) == -1 and 188 % 3 == 2 and 188 % 187 == 1 and 561 == 3 * 187
    assert 11 == 3 * 3 + 2 == 2 * 5 + 1 and half(11, 15) == 11 == pow(11, 7, 15) and legendre(11, 3) == -1 and legendre(11, 5) == 1
    assert symbol(188, 561) == -1 and half(188, 561) == 1
    assert 4**8 % 9 == 7 and [4**k % 9 for k in (1, 2, 3)] == [4, 7, 1] and 1 + 8 * 3 == 25 and 25 % 9 == 7
    assert COUNTS == {15: (8, 4, 2), 341: (300, 100, 50), 561: (320, 320, 80), 1105: (768, 768, 192), 1729: (1296, 1296, 648)}, COUNTS
    assert 2**20 == 1048576 and 2**10 == 1024 and 2**5 == 32
    for p in range(3, 300, 2):                # a prime: both machines agree for each unit
        if prime(p):
            assert all(agree(a, p) and symbol(a, p) == legendre(a, p) for a in units(p)), p
    for n in range(9, 1200, 2):               # no other odd number fools more than half of the units
        if not prime(n):
            u, _, e = counts(n)
            assert 2 * e <= u, n
            q = [p for p in range(3, n + 1) if n % p == 0 and prime(p)]
            r = 1
            for p in q:
                r *= legendre(7, p)**sum(n % p**k == 0 for k in range(1, 8))
            assert symbol(7, n) == r
            twice = [p for p in q if n % (p * p) == 0]
            if twice:
                b = 1 + n // twice[0]
                assert pow(b, n - 1, n) == (1 - n // twice[0]) % n != 1
            else:
                p, m = q[0], n // q[0]
                c = next(c for c in range(2, p) if legendre(c, p) == -1)
                b = next(b for b in range(n) if b % p == c and b % m == 1)
                assert symbol(b, n) == -1 and half(b, n) != n - 1
    assert half(2, 341) == 1 and symbol(2, 341) == -1 and 341 % 8 == 5
    assert counts(9)[0] == 6 and fooled(9) == [1, 8] and fooled(85) and counts(85) == (64, 16, 8)
    print('T1 11.3: all numbers are right')
