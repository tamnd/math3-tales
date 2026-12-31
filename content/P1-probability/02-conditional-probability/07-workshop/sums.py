"""The numbers of the workshop of P1 Chapter 2: a witness of your own, cups and a raisin, rows of coins, and the puzzles."""
import random
from fractions import Fraction as F
from itertools import product
from math import comb

SEED, THROWS = 4, 50


def word(yellow, a, b):
    """The chance of yellow, given the word yellow. Of ten yellow cabs he calls a yellow, of ten blue ones b."""
    yes, no = F(yellow * a, 10), F((100 - yellow) * b, 10)
    return yes / (yes + no)


def longest(row):
    best = run = 1
    for u, v in zip(row, row[1:], strict=False):
        run = run + 1 if u == v else 1
        best = max(best, run)
    return best


def thrown():
    rng = random.Random(SEED)
    return ''.join(rng.choice('HT') for _ in range(THROWS))


INVENTED = 'HTHHTHTTTHHTHTTHTHHHTTHTHTTHHTHTTTHTHHTTHTHHTHTTHH'


def with_run(n, k):
    """The chance that n throws of a good coin have k equal sides one after the other: count the rows without them by the length of the last run."""
    ends = [2] + [0] * (k - 2)
    for _ in range(n - 1):
        ends = [sum(ends), *ends[:-1]]
    return 1 - F(sum(ends), 2**n)


def binomial(n, p, low, high):
    return sum(comb(n, k) * p**k * (1 - p) ** (n - k) for k in range(low, high + 1))


if __name__ == '__main__':
    # 1. the witness
    assert [word(10, 9, b) for b in range(6)] == [1, F(1, 2), F(1, 3), F(1, 4), F(1, 5), F(1, 6)]
    assert word(10, 10, 2) == F(10, 28) == F(5, 14) < F(1, 2) and round(float(word(10, 10, 2)), 2) == .36
    assert word(10, 5, 0) == 1 and word(10, 8, 1) == F(8, 17)
    assert word(30, 9, 3) == F(27, 48) and word(30, 9, 4) == F(27, 55) < F(1, 2)
    assert word(10, 8, 2) == F(4, 13) and word(10, 9, 3) == F(1, 4) and word(10, 7, 1) == F(7, 16)
    # 2. cups: thirty rounds
    assert F(30) * F(2, 3) == 20
    p = binomial(30, F(2, 3), 15, 25)
    assert round(float(p), 2) == .97
    # 3. rows of fifty throws
    for k in (3, 4, 5, 6):
        small = sum(longest(r) >= k for r in product('HT', repeat=10))
        assert with_run(10, k) == F(small, 1024)
    assert [round(float(with_run(THROWS, k)), 2) for k in (4, 5, 6)] == [.98, .82, .54]
    assert longest(INVENTED) == 3 and longest(thrown()) == 5 and len(INVENTED) == THROWS
    # puzzles
    assert F(1) / (1 + F(1, 2)) == F(2, 3) and F(1) / (1 + F(1, 4)) == F(4, 5)
    dice = list(product(range(1, 7), repeat=2))

    def p2(t):
        return F(sum(map(t, dice)), 36)

    assert p2(lambda d: d == (6, 6)) / p2(lambda d: 6 in d) == F(1, 11) and p2(lambda d: d == (6, 6)) / p2(lambda d: d[0] == 6) == F(1, 6)
    assert p2(lambda d: d[0] % 2 == 0 and sum(d) == 7) == F(1, 12) == F(1, 2) * p2(lambda d: sum(d) == 7)
    assert p2(lambda d: d[0] % 2 == 0 and sum(d) == 6) == F(2, 36) != F(1, 2) * p2(lambda d: sum(d) == 6) == F(5, 72)
    assert F(5, 6) ** 13 < F(1, 10) < F(5, 6) ** 12 and [round(float(F(5, 6) ** n), 3) for n in (12, 13)] == [.112, .093]
    yes, no = 10 * F(4, 5) * F(7, 10), 90 * F(1, 5) * F(1, 10)
    assert (yes, no) == (F(56, 10), F(18, 10)) and yes / (yes + no) == F(28, 37) and round(28 / 37, 2) == .76
    x = F(1, 6) / (1 - F(25, 36))
    assert x == F(6, 11) and abs(sum(F(1, 6) * F(25, 36) ** k for k in range(200)) - x) < F(1, 10**9)
    assert F(1, 6**3) / (1 - F(1, 6)) == F(1, 180) and F(1, 6) / (1 - F(1, 6)) == F(1, 5)
    # Bodmur opens door 3 whenever he may: 300 mornings, the guest at door 1
    three, two = {1: 100, 2: 100}, {3: 100}
    assert F(three[2], sum(three.values())) == F(1, 2) and F(two[3], sum(two.values())) == 1 and F(three[2] + two[3], 300) == F(2, 3)
    # the next door: the number of heads in three throws
    heads = [r.count('H') for r in product('HT', repeat=3)]
    assert [heads.count(k) for k in range(4)] == [1, 3, 3, 1]
