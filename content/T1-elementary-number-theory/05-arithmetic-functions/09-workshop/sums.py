"""The numbers of the workshop of T1 5: thirty coins, rings of macaroni, strangers in the car park, the puzzles and the two squares of tiles."""
from fractions import Fraction
from itertools import permutations, product
from math import comb, gcd, isqrt, pi, sqrt

SEEN, PAIRS = 6087, 50


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def blocks(n):
    out, p = [], 2
    while n > 1:
        while n % p == 0:
            out.append(p)
            n //= p
        p += 1
    return out


def mu(n):
    b = blocks(n)
    return 0 if len(set(b)) < len(b) else (-1) ** len(b)


def tau(n):
    return len(divisors(n))


def phi(n):
    return sum(gcd(k, n) == 1 for k in range(1, n + 1))


def moons(walkers, n=30):
    """The coins that show the moon when these walkers have gone past."""
    return [c for c in range(1, n + 1) if sum(c % w == 0 for w in walkers) % 2]


def turn(s, k):
    return s[k:] + s[:k]


def rings(n, flip=False):
    def first(s):
        out = [turn(s, k) for k in range(n)]
        return min(out + [turn(s[::-1], k) for k in range(n)] if flip else out)
    return sorted({first(s) for s in product((0, 1), repeat=n)})


def share(k, n=PAIRS, p=SEEN / 10000):
    return comb(n, k) * p ** k * (1 - p) ** (n - k)


def squares(n):
    """The ways to lay n tiles as two squares, the smaller one first."""
    return [(a, b) for a in range(1, isqrt(n) + 1) for b in range(a, isqrt(n) + 1) if a * a + b * b == n]


NIGHT = [len(moons(range(1, k + 1))) for k in range(31)]
WALKERS = [d for d in range(1, 31) if mu(d)]
FIVE = rings(5)
SIX = rings(6)
TWINS = [r for r in SIX if min(turn(r[::-1], k) for k in range(6)) != r]


if __name__ == '__main__':
    # thirty coins
    assert moons(range(1, 31)) == [1, 4, 9, 16, 25] and all((tau(n) % 2 == 1) == (isqrt(n) ** 2 == n) for n in range(1, 500))
    print(NIGHT)
    assert moons([1, 2]) == list(range(1, 31, 2)) and [w for w in range(1, 7) if 6 % w == 0] == [1, 2, 3, 6]
    assert moons(WALKERS) == [1] and WALKERS == [1, 2, 3, 5, 6, 7, 10, 11, 13, 14, 15, 17, 19, 21, 22, 23, 26, 29, 30]
    # the choice is forced, coin by coin
    chosen = []
    for c in range(1, 31):
        if (sum(c % w == 0 for w in chosen) % 2 == 1) != (c == 1):
            chosen.append(c)
    assert chosen == WALKERS and len(WALKERS) == 19
    # rings of macaroni
    assert len(FIVE) == 8 == (32 + 4 * 2) // 5 and len(rings(5, True)) == 8
    assert len(SIX) == 14 and len(rings(6, True)) == 13 and len(TWINS) == 2 and [len(rings(n)) == len(rings(n, True)) for n in range(1, 6)] == [True] * 5
    assert [len(rings(n)) for n in (3, 4, 5, 6)] == [4, 6, 8, 14] and [len(rings(n, True)) for n in (3, 4, 5, 6)] == [4, 6, 8, 13]
    print(TWINS)
    # strangers in the car park
    assert sum(gcd(a, b) == 1 for a in range(1, 101) for b in range(1, 101)) == SEEN
    print(sum(share(k) for k in range(24, 38)), [round(sqrt(6 * PAIRS / k), 2) for k in (24, 27, 30, 31, 34, 37)], pi)
    # the puzzles
    assert next(n for n in range(1, 200) if tau(n) == 12) == 60 and [n for n in range(1, 100) if tau(n) == 12] == [60, 72, 84, 90, 96]
    assert (tau(60), tau(72), tau(96), tau(2048)) == (12, 12, 12, 12)
    assert all((tau(m * n) == tau(m) * tau(n)) == (gcd(m, n) == 1) for m in range(1, 60) for n in range(1, 60))
    lam = {n: (-1) ** len(blocks(n)) for n in range(1, 400)}
    assert all(sum(lam[d] for d in divisors(n)) == (isqrt(n) ** 2 == n) for n in lam)
    assert [lam[d] for d in divisors(12)] == [1, -1, -1, 1, 1, -1] and [lam[d] for d in divisors(9)] == [1, -1, 1]
    assert all((n % 2 == 0) == sum(d == 2 for d in divisors(n)) for n in range(1, 100))
    assert phi(360) == 96 and sum(Fraction(k, 360) for k in range(1, 361) if gcd(k, 360) == 1) == 48
    assert [(k, mu(k) * (100 // k ** 2)) for k in range(1, 11) if mu(k)] == [(1, 100), (2, -25), (3, -11), (5, -4), (6, 2), (7, -2), (10, 1)]
    assert 100 - 25 - 11 - 4 - 2 + 2 + 1 == 61 == sum(mu(n) != 0 for n in range(1, 101))
    assert sum(mu(n) != 0 for n in range(1, 1001)) == 608
    assert sum(1 for n in range(1, 101) for d in divisors(n) if d % 2 == 0) == sum(map(tau, range(1, 51))) == 207
    assert sum(map(tau, range(1, 101))) == 482
    assert sum(all(x != i for i, x in enumerate(p)) for p in permutations(range(4))) == 9 == 24 - 4 * 6 + 6 * 2 - 4 + 1
    # the next door
    assert squares(13) == [(2, 3)] and [n for n in range(2, 32) if len(blocks(n)) == 1 and squares(n)] == [2, 5, 13, 17, 29]
    assert [n for n in range(2, 32) if len(blocks(n)) == 1 and not squares(n)] == [3, 7, 11, 19, 23, 31]
    assert [11 - k * k for k in (1, 2, 3)] == [10, 7, 2]
