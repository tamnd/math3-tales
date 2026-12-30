"""The numbers of T1 5.8: the drawer and its hoops, one card at a time, the hoop for 4, three ladders and the rings of four beads."""
from itertools import combinations, product
from math import comb, gcd, prod

HOOPS = (2, 3, 5)


def choices(hoops):
    return [c for k in range(len(hoops) + 1) for c in combinations(hoops, k)]


def called(n, choice):
    """The cards from 1 to n that lie in all hoops of the choice."""
    return [c for c in range(1, n + 1) if all(c % h == 0 for h in choice)]


def rounds(n, hoops=HOOPS):
    """For 0, 1, 2, ... hoops at once: how many cards are called in this round, choice by choice."""
    return [[len(called(n, c)) for c in combinations(hoops, k)] for k in range(len(hoops) + 1)]


def left(n, hoops=HOOPS):
    return sum((-1) ** len(c) * len(called(n, c)) for c in choices(hoops))


def balance(card, hoops=HOOPS):
    """What the sum says about one card after each round."""
    k, out, total = sum(card % h == 0 for h in hoops), [], 0
    for i in range(len(hoops) + 1):
        total += (-1) ** i * comb(k, i)
        out.append(total)
    return out


def free(n, hoops=HOOPS):
    return [c for c in range(1, n + 1) if all(c % h for h in hoops)]


def stamps(steps, below):
    """The stamps of an ordered set with a lowest step: it gets 1, and each other step makes the sum of all below and itself 0."""
    out = {}
    for x in steps:
        out[x] = -sum(out[y] for y in out if below(y, x)) if out else 1
    return out


def mu(n):
    p, sign = 2, 1
    while n > 1:
        if n % (p * p) == 0:
            return 0
        if n % p == 0:
            n, sign = n // p, -sign
        p += 1
    return sign


def phi(n):
    return sum(gcd(k, n) == 1 for k in range(1, n + 1))


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def turn(s, k):
    return s[k:] + s[:k]


def rings(n, a=2):
    return sorted({min(turn(s, k) for k in range(n)) for s in product(range(a), repeat=n)})


def unchanged(n, k, a=2):
    return sum(turn(s, k) == s for s in product(range(a), repeat=n))


RINGS = rings(4)
CUTS = {r: len({turn(r, k) for k in range(4)}) for r in RINGS}
LADDER = stamps((1, 2, 3, 4, 5), lambda y, x: y < x)
SETS = stamps(choices(HOOPS), lambda y, x: set(y) < set(x))
TWELVE = stamps(divisors(12), lambda y, x: x % y == 0 and y < x)


if __name__ == '__main__':
    # the parcel
    assert rounds(360) == [[360], [180, 120, 72], [60, 36, 24], [12]]
    assert (180 + 120 + 72, 360 - 372, len(free(360)), 96 + 12) == (372, -12, 96, 108)
    assert 360 - 372 + 120 - 12 == 96 == left(360) == phi(360) == 360 * 1 * 2 * 4 // (2 * 3 * 5)
    assert 12 * 8 == 96 and all((c % h == 0) == ((c + 30) % h == 0) for c in range(1, 331) for h in HOOPS)
    # the drawer of thirty
    assert rounds(30) == [[30], [15, 10, 6], [5, 3, 2], [1]]
    assert (15 + 10 + 6, 5 + 3 + 2, 30 - 31 + 10, 30 - 31 + 10 - 1) == (31, 10, 9, 8)
    assert free(30) == [1, 7, 11, 13, 17, 19, 23, 29]
    assert called(30, (2, 3)) == [6, 12, 18, 24, 30] and called(30, (2, 5)) == [10, 20, 30] and called(30, (3, 5)) == [15, 30]
    # one card at a time
    assert [balance(c) for c in (7, 4, 6, 30)] == [[1, 1, 1, 1], [1, 0, 0, 0], [1, -1, 0, 0], [1, -2, 1, 0]]
    assert 1 - 4 + 6 - 4 + 1 == 0 and [comb(4, k) for k in range(5)] == [1, 4, 6, 4, 1]
    assert all(sum((-1) ** i * comb(k, i) for i in range(k + 1)) == 0 for k in range(1, 40))
    # the hoops and the stamps
    assert [(prod(c), mu(prod(c)), 360 // prod(c)) for c in choices(HOOPS)] == [
        (1, 1, 360), (2, -1, 180), (3, -1, 120), (5, -1, 72), (6, 1, 60), (10, 1, 36), (15, 1, 24), (30, -1, 12)]
    assert len(divisors(360)) == 24 and sum(mu(d) != 0 for d in divisors(360)) == 8
    assert all(phi(n) == sum(mu(d) * n // d for d in divisors(n)) for n in range(1, 200))
    # the hoop for 4 changes nothing
    assert len(called(360, (4,))) == len(called(360, (2, 4))) == 90 and left(360, (2, 3, 4, 5)) == 96
    assert all(len(called(360, (*c, 4))) == len(called(360, (*c, 2, 4))) for c in choices((3, 5)))
    # three ladders
    assert list(LADDER.values()) == [1, -1, 0, 0, 0]
    assert all(v == (-1) ** len(c) for c, v in SETS.items())
    assert TWELVE == {d: mu(d) for d in divisors(12)} == {1: 1, 2: -1, 3: -1, 4: 0, 6: 1, 12: 0}
    # rings of four and of six beads
    assert len(RINGS) == 6 and 2 ** 4 // 4 == 4 and sorted(CUTS.values()) == [1, 1, 2, 4, 4, 4]
    assert [unchanged(4, k) for k in range(4)] == [16, 2, 4, 2] and (16 + 2 + 4 + 2) // 4 == 6
    assert all(sum(turn(s, k) == s for s in {turn(r, j) for j in range(4)} for k in range(4)) == 4 for r in RINGS)
    for n, a in ((4, 2), (6, 2), (5, 2), (3, 3), (4, 3), (8, 2)):
        assert len(rings(n, a)) * n == sum(unchanged(n, k, a) for k in range(n)) == sum(phi(d) * a ** (n // d) for d in divisors(n))
    assert len(rings(6)) == 14 and (64 + 8 + 2 * 4 + 2 * 2) // 6 == 14 and [phi(d) for d in (1, 2, 3, 6)] == [1, 1, 2, 2]
    # think about it
    assert rounds(100, (2, 3, 7)) == [[100], [50, 33, 14], [16, 7, 4], [2]] and 100 - 97 + 27 - 2 == 28 == len(free(100, (2, 3, 7)))
    assert 30 - 18 - 12 + 5 == 5
    assert len(rings(3, 3)) == 11 == (27 + 3 + 3) // 3
