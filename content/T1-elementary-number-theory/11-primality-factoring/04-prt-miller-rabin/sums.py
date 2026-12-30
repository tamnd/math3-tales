"""The numbers of T1 11.4: the strip of squares, the place before the first 1, and how many bases are fooled."""
from math import gcd

DOOR = 2021027


def prime(n):
    return n > 1 and all(n % d for d in range(2, int(n**.5) + 1))


def split(n):
    """n - 1 = 2^s * d with d odd."""
    d, s = n - 1, 0
    while d % 2 == 0:
        d, s = d // 2, s + 1
    return s, d


def strip(a, n):
    """The pairs (exponent, remainder) from a^d up to a^(n-1)."""
    s, d = split(n)
    return [(d * 2**i, pow(a, d * 2**i, n)) for i in range(s + 1)]


def passes(a, n):
    s, d = split(n)
    row = [x for _, x in strip(a, n)]
    return row[0] == 1 or n - 1 in row[:s]


def units(n):
    return [a for a in range(1, n) if gcd(a, n) == 1]


def roots(n):
    return [x for x in range(1, n) if x * x % n == 1]


def liars(n):
    return [a for a in range(1, n) if passes(a, n)]


ROW561, ROW577, ROW2047, OTHER2047 = strip(2, 561), strip(2, 577), strip(2, 2047), strip(3, 2047)
ROOTS15 = {x: (x % 3, x % 5) for x in roots(15)}
LIARS561 = liars(561)
SHARES = [(n, len(liars(n)), n - 1) for n in (9, 15, 49, 91, 561)]

if __name__ == '__main__':
    assert ROW561 == [(35, 263), (70, 166), (140, 67), (280, 1), (560, 1)] and split(561) == (4, 35)
    assert 67 * 67 == 4489 == 8 * 561 + 1 and 66 * 68 == 4488 == 8 * 561
    assert gcd(66, 561) == 33 and gcd(68, 561) == 17 and 33 * 17 == 561 and 561 == 8 * 66 + 33 and 561 == 8 * 68 + 17 and 68 == 4 * 17
    assert split(577) == (6, 9) and ROW577 == [(9, 512), (18, 186), (36, 553), (72, 576), (144, 1), (288, 1), (576, 1)]
    assert strip(2, DOOR) == [(1010513, 504366), (2021026, 414493)]
    assert ROOTS15 == {1: (1, 1), 4: (1, 4), 11: (2, 1), 14: (2, 4)} and gcd(3, 15) == 3 and gcd(5, 15) == 5 and 4 * 4 == 16 and 11 * 11 == 121 == 8 * 15 + 1
    assert [561 - a for a in LIARS561[:5]] == [560, 511, 460, 458, 305] and 5 * 10 < 560
    assert len(bin(560)) - 3 + bin(560).count('1') - 1 == 11 == len(bin(35)) - 3 + bin(35).count('1') - 1 + 4   # the two orders have one price
    assert 14 == 2 * 7 and 48 == 6 * 8 and 90 == 18 * 5
    assert 2047 == 23 * 89 and ROW2047 == [(1023, 1), (2046, 1)] and 2**11 == 2048 and 1023 == 93 * 11 and OTHER2047 == [(1023, 1565), (2046, 1013)]
    assert min(n for n in range(9, 3000, 2) if not prime(n) and passes(2, n)) == 2047
    assert LIARS561 == [1, 50, 101, 103, 256, 305, 458, 460, 511, 560] and strip(50, 561)[0] == (35, 560)
    assert SHARES == [(9, 2, 8), (15, 2, 14), (49, 6, 48), (91, 18, 90), (561, 10, 560)], SHARES
    assert 4**10 == 1048576 and 4**5 == 1024
    for n in range(3, 2000, 2):
        got = liars(n)
        if prime(n):
            assert len(got) == n - 1 and roots(n) == [1, n - 1]          # a prime is never sent away
        else:
            assert 4 * len(got) <= n - 1, n                              # a check up to a bound, not a proof
            u = units(n)
            assert 2 * len(got) <= len(u) or n == 9
    assert strip(2, 1105) == [(69, 967), (138, 259), (276, 781), (552, 1), (1104, 1)] and gcd(780, 1105) == 65 and gcd(782, 1105) == 17 and 65 * 17 == 1105
    assert split(13) == (2, 3) and strip(2, 13) == [(3, 8), (6, 12), (12, 1)] and strip(3, 13) == [(3, 1), (6, 1), (12, 1)]
    assert roots(8) == [1, 3, 5, 7] and roots(9) == [1, 8]
    print('T1 11.4: all numbers are right')
