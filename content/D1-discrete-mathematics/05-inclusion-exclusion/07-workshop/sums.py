"""The numbers of the workshop: eighteen clips, cards in the dark, a sieve of 120 squares, and nine puzzles."""
import random
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, factorial, gcd, isqrt, lcm

PLACES = 5
TALLY = [sum(1 for p in permutations(range(PLACES)) if sum(a == b for a, b in enumerate(p)) == k) for k in range(PLACES + 1)]
WHITE = [m for m in range(1, 121) if all(m % d for d in (2, 3, 5))]
LAST = [m for m in WHITE if m % 7 == 0]


def evening(seed=5, rounds=120):
    """The computer mixes five cards 120 times and counts the cards that are right."""
    r, seen = random.Random(seed), Counter()
    for _ in range(rounds):
        p = list(range(PLACES))
        r.shuffle(p)
        seen[sum(a == b for a, b in enumerate(p))] += 1
    return [seen[k] for k in range(PLACES + 1)]


EVENING = evening()


def wrong(n):
    return round(sum(Fraction((-1) ** j * factorial(n), factorial(j)) for j in range(n + 1)))


def prime(m):
    return m > 1 and all(m % d for d in range(2, isqrt(m) + 1))


def level(n, divisors, j):
    """S_j for the multiples of the divisors up to n."""
    return sum(n // lcm(*c) for c in combinations(divisors, j))


if __name__ == '__main__':
    # first experiment: lists of six, two lists share three. Try all ways to share out twelve envelopes among the eight kinds
    found = set()
    for abc, ab, ac, bc in product(range(7), repeat=4):
        if ab + abc == ac + abc == bc + abc == 3:
            a, b, c = (6 - abc - x - y for x, y in ((ab, ac), (ab, bc), (ac, bc)))
            if min(a, b, c) >= 0:
                found.add((abc, abc + ab + ac + bc + a + b + c))
    assert found == {(0, 9), (1, 10), (2, 11), (3, 12)} and 6 * 3 - 3 * 3 == 9
    # second experiment
    assert TALLY == [44, 45, 20, 10, 0, 1] and sum(EVENING) == 120
    print('evening', EVENING)
    share = {n: Fraction(wrong(n), factorial(n)) for n in range(1, 11)}
    assert share[1] == 0 and share[2] == Fraction(1, 2) and max(share.values()) == share[2]
    assert sorted(share, key=share.get, reverse=True)[:3] == [2, 4, 6]
    assert [f'{float(share[n]):.3f}' for n in (3, 4, 5, 6, 10)] == ['0.333', '0.375', '0.367', '0.368', '0.368']
    # third experiment
    row = [m for m in WHITE if m <= 30]
    assert row == [1, 7, 11, 13, 17, 19, 23, 29] and len(WHITE) == 32 and all(30 - m in row for m in row)
    assert all((m + 30 in WHITE) == (m in WHITE) for m in range(1, 91))
    assert LAST == [7, 49, 77, 91, 119]
    left = [m for m in WHITE if m not in LAST]
    assert len(left) == 27 and [level(120, (2, 3, 5, 7), j) for j in (1, 2, 3, 4)] == [141, 56, 8, 0] and 120 - 141 + 56 - 8 == 27
    assert [120 // d for d in (2, 3, 5, 7)] == [60, 40, 24, 17]
    assert [120 // d for d in (6, 10, 14, 15, 21, 35)] == [20, 12, 8, 8, 5, 3]
    assert [120 // d for d in (30, 42, 70, 105)] == [4, 2, 1, 1]
    assert left[0] == 1 and all(prime(m) for m in left[1:]) and sum(map(prime, range(121))) == 26 + 4 == 30 and 11 * 11 == 121
    assert 30 * 4 == 120 and Fraction(8, 30) * 120 == 32
    # the puzzles
    assert 30 - (18 + 15 - 10) == 7 and 8 + 5 == 13
    assert 70 + 60 - 20 == 110 and 70 + 60 - 100 == 30
    assert sum(1 for m in range(1, 1001) if m % 4 and m % 6) == 1000 - 250 - 166 + 83 == 667 and 1000 // 24 == 41 and 1000 - 250 - 166 + 41 == 625
    six = Counter(sum(a == b for a, b in enumerate(p)) for p in permutations(range(6)))
    assert six[0] == wrong(6) == 265 and six[1] == 6 * 44 == 264 and factorial(6) == 720
    assert sum(1 for p in permutations(range(4)) if all(b != a + 1 for a, b in zip(p, p[1:], strict=False))) == 24 - 18 + 6 - 1 == 11
    assert sum(1 for f in product(range(3), repeat=4) if len(set(f)) == 3) == 81 - 48 + 3 == 36 and Fraction(36, 81) == Fraction(4, 9)
    phi = {n: sum(gcd(k, n) == 1 for k in range(1, n + 1)) for n in range(1, 300)}
    assert [n for n in phi if 2 * phi[n] == n] == [2, 4, 8, 16, 32, 64, 128, 256]
    assert 90 - 14 == 76 and 90 - 14 + 3 == 79
    counts = [31, 56, 52, 28, 8]
    S = [sum(c * comb(m, j) for m, c in enumerate(counts)) for j in range(5)]
    assert S == [175, 276, 184, 60, 8] and S[1] - 2 * S[2] + 3 * S[3] - 4 * S[4] == 276 - 368 + 180 - 32 == 56 == counts[1]
    assert [sum((-1) ** (j + 1) * j * comb(m, j) for j in range(1, 5)) for m in range(5)] == [0, 1, 0, 0, 0]
    print('ok')
