"""The numbers of T1 9.6: piles of boxes that almost fill a barn, the exponents that matter, remainders by nine, and different exponents."""
from math import gcd, isqrt

# edge, edge, barn, and how many boxes there are too many
NEAR = [(a, b, c, a ** 3 + b ** 3 - c ** 3) for a, b, c in ((6, 8, 9), (9, 10, 12), (64, 94, 103), (71, 138, 144))]


def smallest_helper(n):
    """The exponent, 4 or an odd prime, that settles n."""
    for p in range(3, n + 1, 2):
        if n % p == 0 and all(p % q for q in range(3, p, 2)):
            return p
    return 4


HELPERS = {n: smallest_helper(n) for n in range(3, 21)}


def count_powers(n, bound=10 ** 6):
    k = 1
    while (k + 1) ** n <= bound:
        k += 1
    return k


COUNT = {n: count_powers(n) for n in range(2, 7)}
NINE = {(r, s): (r + s) % 9 for r in (0, 1, 8) for s in (0, 1, 8)}
BEAL = [((2, 3), (2, 3), (2, 4), 2), ((3, 3), (6, 3), (3, 5), 3), ((7, 3), (7, 4), (14, 3), 7), ((9, 3), (18, 3), (9, 4), 3)]
YEARS = [(1637, 4), (1770, 3), (1825, 5), (1839, 7), (1850, 'p'), (1995, 'all')]

if __name__ == '__main__':
    assert [n[3] for n in NEAR] == [-1, 1, 1, -1]
    assert 6 ** 3 + 8 ** 3 == 216 + 512 == 728 == 729 - 1 and 9 ** 3 + 10 ** 3 == 1729 == 1728 + 1
    assert 3 ** 3 + 4 ** 3 + 5 ** 3 == 27 + 64 + 125 == 216 == 6 ** 3
    for t in range(1, 60):
        assert (9 * t ** 3 + 1) ** 3 + (9 * t ** 4) ** 3 == (9 * t ** 4 + 3 * t) ** 3 + 1
    cubes = {c ** 3 for c in range(1, 400)}
    assert not any(a ** 3 + b ** 3 in cubes for a in range(1, 200) for b in range(a, 200))
    assert COUNT == {2: 1000, 3: 100, 4: 31, 5: 15, 6: 10}
    assert [n for n, h in HELPERS.items() if h == 4] == [4, 8, 16] and [n for n in HELPERS if n % 4 == 0] == [4, 8, 12, 16, 20]
    assert all(n % h == 0 for n, h in HELPERS.items()) and {h for h in HELPERS.values()} == {3, 4, 5, 7, 11, 13, 17, 19}
    assert all((x ** 6, x ** 6) == ((x ** 2) ** 3, (x ** 3) ** 2) for x in range(20))
    assert {n ** 3 % 9 for n in range(9)} == {0, 1, 8}
    assert sorted(k for k, v in NINE.items() if v in (0, 1, 8)) == [(0, 0), (0, 1), (0, 8), (1, 0), (1, 8), (8, 0), (8, 1)]
    for a in range(9):
        for b in range(9):
            for c in range(9):
                if (a ** 3 + b ** 3 - c ** 3) % 9 == 0:
                    assert a * b * c % 3 == 0
    for (a, i), (b, j), (c, k), p in BEAL:
        assert a ** i + b ** j == c ** k and gcd(gcd(a, b), c) % p == 0
    for a in range(1, 9):
        for b in range(1, 9):
            c = a ** 3 + b ** 3
            assert (a * c) ** 3 + (b * c) ** 3 == c ** 4
    assert 1 + 2 ** 3 == 3 ** 2 and 1 + 8 == 9
    # no hit without a common divisor among small numbers
    powers = {}
    for c in range(1, 101):
        for k in range(3, 20):
            if c ** k <= 10 ** 6:
                powers.setdefault(c ** k, []).append(c)
    keys = sorted(powers)
    for u in keys:
        for v in keys:
            if v >= u and u + v in powers:
                assert all(gcd(gcd(a, b), c) > 1 for a in powers[u] for b in powers[v] for c in powers[u + v]), (u, v)
    assert 1995 - 1637 == 358 and 1665 - 1637 == 28 and isqrt(729) == 27
    print('9.6 ok')
