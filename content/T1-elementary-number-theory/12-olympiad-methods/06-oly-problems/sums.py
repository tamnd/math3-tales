"""The numbers of T1 12.6: the walk of 1978 on the dials of 10, 100 and 1,000, the three slices, the square less one, and the map of the twelve riddles."""
from math import isqrt

LAST = 1978
WAYS = ('return', 'depth', 'stair', 'face', 'wheel', 'factors')
# our own map: which ways the solutions of this chapter use
MAP = {1964: ('return',), 1978: ('return', 'depth'), 1981: ('stair',), 1986: ('wheel',), 1988: ('stair',), 1990: ('return', 'depth'),
       1999: ('return', 'depth'), 2000: ('depth', 'face'), 2003: ('return', 'wheel'), 2005: ('return',), 2006: ('factors', 'depth'), 2007: ('stair',)}


def walk(a, m):
    """The first two steps i < j at which the powers of a stand at the same place on the dial of m."""
    seen, v, n = {}, 1, 0
    while True:
        n, v = n + 1, v * a % m
        if v in seen:
            return seen[v], n
        seen[v] = n


def depth(p, n):
    k = 0
    while n % p == 0:
        n, k = n // p, k + 1
    return k


def term(n):
    return 2**n + 3**n + 6**n - 1


def primes(n):
    out, q = [], 2
    while q * q <= n:
        while n % q == 0:
            out.append(q)
            n //= q
        q += 1
    return out + [n] * (n > 1)


def sides(x):
    return 1 + 2**x + 2**(2 * x + 1)


PAIRS = [walk(LAST, 10**k) for k in (1, 2, 3)]
START = [pow(LAST, n, 1000) for n in range(1, 7)]
HALF, THIRD, SIXTH = (pow(a, -1, 7) for a in (2, 3, 6))
SQUARES = [(x, sides(x)) for x in range(6)]


if __name__ == '__main__':
    assert [2**n % 7 for n in range(1, 7)] == [2, 4, 1, 2, 4, 1] and LAST % 7 == 4 and LAST == 2 * 989
    # 1978: the last one, two and three digits
    assert PAIRS == [(1, 5), (2, 22), (3, 103)] and [a + b for a, b in PAIRS] == [6, 24, 106]
    assert [pow(LAST, n, 10) for n in range(1, 6)] == [8, 4, 2, 6, 8] and START == [978, 484, 352, 256, 368, 904] and pow(LAST, 103, 1000) == 352
    assert min(m + n for m in range(1, 107) for n in range(m + 1, 107) if pow(LAST, m, 1000) == pow(LAST, n, 1000)) == 106
    assert [LAST**n % 5 for n in range(1, 5)] == [3, 4, 2, 1] and [depth(5, LAST**k - 1) for k in (4, 20, 100)] == [1, 2, 3]
    assert all(depth(5, LAST**(4 * j) - 1) == 1 + depth(5, j) for j in range(1, 60)) and depth(2, LAST) == 1
    # 2005: three slices
    assert [term(n) for n in range(1, 6)] == [10, 48, 250, 1392, 8050]
    assert [primes(term(n)) for n in range(1, 6)] == [[2, 5], [2, 2, 2, 2, 3], [2, 5, 5, 5], [2, 2, 2, 2, 3, 29], [2, 5, 5, 7, 23]]
    assert term(9) == 10097890 == 11 * 917990 and all(term(p - 2) % p == 0 for p in range(5, 400) if primes(p) == [p])
    assert (HALF, THIRD, SIXTH) == (4, 5, 6) and 4 + 5 + 6 == 15 == 2 * 7 + 1 and [pow(a, 5, 7) for a in (2, 3, 6)] == [4, 5, 6]
    assert [pow(a, -1, 13) for a in (2, 3, 6)] == [7, 9, 11] and 7 + 9 + 11 == 2 * 13 + 1 and term(11) % 13 == 0
    assert term(8) == 1686432 == 11 * 153312 and [n for n in range(1, 11) if term(n) % 11 == 0][0] == 8 and term(1) % 5 == 0
    # 2006: a square less one
    assert SQUARES == [(0, 4), (1, 11), (2, 37), (3, 137), (4, 529), (5, 2081)] and [x for x in range(2000) if isqrt(sides(x))**2 == sides(x)] == [0, 4]
    assert 23**2 == 529 and 22 * 24 == 528 == 16 * 33 and 24 == 8 * 3 and [m * m - 8 for m in (1, 3, 5)] == [-7, 1, 17]
    for x in range(3, 30):  # the four lines: y² - 1 = 2^x (1 + 2^(x+1)) says 1 + m = 2^(x-2) (m² - 8), and 1 - m for the other neighbour
        for m in range(1, 40, 2):
            for sign in (-1, 1):
                y = 2**(x - 1) * m + sign
                assert y * y - 1 - 2**x * (1 + 2**(x + 1)) == 2**x * (2**(x - 2) * (m * m - 8) - 1 + sign * m)
    # the map
    assert len(MAP) == 12 and all(w in WAYS for v in MAP.values() for w in v)
    assert sum(len(v) == 2 for v in MAP.values()) == 6 and sum('return' in v for v in MAP.values()) == 6
    # 1981, 1986, 1999, 2000, 2003, 2007 in small
    pairs = [(m, n) for n in range(1, 1982) for m in range(1, 1982) if abs(n * n - m * n - m * m) == 1]
    assert max((m**3 + n**3, m, n) for m, n in pairs) == (5034507976, 987, 1597)
    assert [d for d in range(1, 5000) if all(isqrt(a * d - 1)**2 == a * d - 1 for a in (2, 5, 13))] == []
    assert {(w * w - u * u) % 4 for w in range(4) for u in range(4)} == {0, 1, 3}
    assert [(n, q) for q in (2, 3, 5, 7, 11, 13) for n in range(1, 2 * q + 1) if ((q - 1)**n + 1) % n**(q - 1) == 0 and n > 1] == [(2, 2), (3, 3)]
    assert (2**9 + 1) % 9 == 0 and (2**171 + 1) % 171 == 0
    assert all((4 * a * a - 1)**2 % (4 * a * b - 1) for a in range(1, 80) for b in range(1, 80) if a != b)
    # questions
    assert walk(6, 100) == (2, 7) and 6**7 == 279936 and 2**5 + 1 == 33 and 4007 % 8 == 7 and 4 + 25 + 29**2 == 870 == 3 * 2 * 5 * 29
    print('ok')
