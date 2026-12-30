"""The numbers of T1 12.2: how many threes sit in 2^n + 1, and the same for other primes."""
from math import gcd

GIANT = 2**729 + 1


def depth(p, n):
    """How often p divides n without a remainder."""
    k = 0
    while n % p == 0:
        n, k = n // p, k + 1
    return k


def is_prime(n):
    return n > 1 and all(n % d for d in range(2, int(n**.5) + 1))


ODD = list(range(1, 28, 2))
THREES = [(n, depth(3, n), depth(3, 2**n + 1)) for n in ODD]
CUTS = [513, 171, 57, 19]
STAIR = [(3**k, depth(3, 2**3**k + 1)) for k in range(7)]
TWOS = [(2**k, depth(2, 3**2**k - 1)) for k in range(4)]

if __name__ == '__main__':
    assert len(str(GIANT)) == 220 and depth(3, GIANT) == 7 and 3**6 == 729
    assert str(GIANT).count('3') == 25
    assert CUTS == [3**3 * 19 // 3**k for k in range(4)] and depth(3, 513) == 3
    assert [2**n + 1 for n in (1, 3, 5, 7, 9, 11, 13, 15)] == [3, 9, 33, 129, 513, 2049, 8193, 32769]
    assert [t[1:] for t in THREES[:8]] == [(0, 1), (1, 2), (0, 1), (0, 1), (2, 3), (0, 1), (0, 1), (1, 2)]
    assert all(d == 1 + k for _, k, d in THREES) and [d for _, d in STAIR] == [1, 2, 3, 4, 5, 6, 7]
    assert all(depth(3, 2**n + 1) == (1 + depth(3, n) if n % 2 else 0) for n in range(1, 400))
    assert 8**3 + 1 == 9 * 57 and 64 - 8 + 1 == 57 == 3 * 19
    for s in range(1, 200):
        x = 3 * s - 1
        assert x * x - x + 1 == 3 * (3 * s * s - 3 * s + 1) and depth(3, x * x - x + 1) == 1
        assert (x**4 - x**3 + x**2 - x + 1) % 3 == 2
    # the rule for each odd prime, for a and b up to 12
    for p in (3, 5, 7, 11):
        for a in range(2, 25):
            for b in range(1, a):
                if (a - b) % p == 0 and a * b % p:
                    assert all(depth(p, a**n - b**n) == depth(p, a - b) + depth(p, n) for n in range(1, 40))
    assert 2**42 - 1 == 8**14 - 1 and depth(7, 2**42 - 1) == 2 and 8**2 - 1 == 63
    assert 6**3 - 3**3 == 189 == 27 * 7 and depth(3, 189) == 3
    assert [d for _, d in TWOS] == [1, 3, 4, 5] and [3**n - 1 for n in (1, 2, 4, 8)] == [2, 8, 80, 6560]
    for a in range(3, 30, 2):
        assert all(depth(2, a**n - 1) == depth(2, a - 1) + depth(2, a + 1) + depth(2, n) - 1 for n in range(2, 40, 2))
    # n^2 divides 2^n + 1
    assert [n for n in range(1, 5000) if (pow(2, n, n * n) + 1) % (n * n) == 0] == [1, 3]
    assert 2**6 - 1 == 63 == 9 * 7 and {pow(2, k, 7) for k in range(9)} == {1, 2, 4}
    # the questions
    ones = [int('1' * k) for k in range(1, 28)]
    assert all(depth(3, r) == depth(3, k) for k, r in enumerate(ones, 1)) and ones[26] % 27 == 0 and all(r % 27 for r in ones[:26])
    assert depth(5, 6**100 - 1) == 3 and depth(2, 5**12 - 1) == 4 and gcd(5, 6) == 1 and 5**12 - 1 == 16 * 15258789
    print('ok')
