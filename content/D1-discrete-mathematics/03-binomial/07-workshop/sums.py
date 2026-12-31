"""The numbers of the workshop of D1 3: a bucket of slips, 32 beans on step 5, the stair divided by its own number, ten puzzles."""
from fractions import Fraction
from itertools import combinations, pairwise, product
from math import comb, factorial, prod
from random import Random

STEPS, BEANS = 31, 32


def reading(yes, no, dice):
    slips = [1] * yes + [-1] * no
    dice.shuffle(slips)
    lead = [0]
    for s in slips:
        lead.append(lead[-1] + s)
    return lead


def ahead(lead):
    return min(lead[1:]) > 0


def tally(yes, no, times, seed):
    dice = Random(seed)
    return sum(ahead(reading(yes, no, dice)) for _ in range(times))


def evening(seed):
    """Five coins for each of the 32 beans; the number of heads is the place."""
    dice, out = Random(seed), [0] * 6
    for _ in range(BEANS):
        out[sum(dice.random() < .5 for _ in range(5))] += 1
    return out


def remainders(d, steps=STEPS):
    """The stair by adding only, and of each sum the remainder on division by d."""
    rows = [[1]]
    while len(rows) < steps:
        r = rows[-1]
        rows.append([1] + [(a + b) % d for a, b in pairwise(r)] + [1])
    return rows


def dark(d):
    """How many stones between the ends of step d are not divisible by d."""
    return sum(comb(d, k) % d != 0 for k in range(1, d))


READING = reading(60, 40, Random(264))
HANDS = tally(6, 4, 20, 3)
BEAN_ROW = evening(1)
CLEAN = [d for d in range(2, 31) if dark(d) == 0]
STEP5 = [comb(5, k) for k in range(6)]


def heaps(beans, places):
    """All ways to lay the beans on the places."""
    for bars in combinations(range(beans + places - 1), places - 1):
        cut = (-1, *bars, beans + places - 1)
        yield tuple(b - a - 1 for a, b in pairwise(cut))


def weight(heap):
    """How many of the 32 ** 32 evenings give this heap."""
    out = factorial(BEANS)
    for n, c in zip(heap, STEP5, strict=True):
        out = out // factorial(n) * c ** n
    return out


if __name__ == '__main__':
    # the bucket: always ahead in half of all readings needs three yes for each no
    assert HANDS == 4 and BEAN_ROW == [1, 7, 8, 9, 4, 3] and READING[-1] == 20 and min(READING) == -2
    assert READING.index(0, 1) == 22 and READING[22:27] == [0, -1, -2, -1, 0]
    for n in (4, 8, 10):
        for no in range(n // 2 + n % 2):
            yes = n - no
            if yes > no:
                orders = [[1 if i not in c else -1 for i in range(n)] for c in combinations(range(n), no)]
                good = sum(all(sum(o[:i + 1]) > 0 for i in range(n)) for o in orders)
                assert Fraction(good, len(orders)) == Fraction(yes - no, n)
    assert [y for y in range(51, 100) if Fraction(2 * y - 100, 100) == Fraction(1, 2)] == [75]
    assert [y for y in range(5, 8) if Fraction(2 * y - 8, 8) == Fraction(1, 2)] == [6]
    assert Fraction(55 - 45, 100) == Fraction(1, 10)
    # the beans
    assert STEP5 == [1, 5, 10, 10, 5, 1] and sum(STEP5) == BEANS and sum(BEAN_ROW) == BEANS and BEAN_ROW[2] + BEAN_ROW[3] == 17
    best = weight(tuple(STEP5))
    chance = Fraction(best, 32 ** 32)
    assert Fraction(9, 10000) < chance < Fraction(1, 1000)
    assert all(weight(h) < best for h in heaps(BEANS, 6) if list(h) != STEP5)
    # the stair divided by its own number
    assert remainders(6)[6] == [1, 0, 3, 2, 3, 0, 1] and dark(6) == 3
    for d in range(2, STEPS):
        assert [comb(d, k) % d for k in range(1, d)] == remainders(d)[d][1:-1]
        prime = all(d % q for q in range(2, d))
        assert (dark(d) == 0) == prime
        for p in range(2, d):
            if d % p == 0 and all(p % q for q in range(2, p)):
                assert comb(d, p) % d
    assert CLEAN == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29] and [dark(d) for d in (4, 6, 8, 9, 10, 12)] == [1, 3, 3, 2, 3, 6]
    # the puzzles
    assert [comb(8, k) for k in range(9)] == [1, 8, 28, 56, 70, 56, 28, 8, 1] and 2 ** 8 == 256
    assert sum(comb(k, 2) for k in range(2, 12)) == comb(12, 3) == 220 and comb(11, 2) == 55
    assert 4 * comb(8, 2) == 112 and comb(9, 3) == 84 and 84 - comb(5, 3) == 74
    assert sum(bool({0, 1, 2, 3} & set(c)) for c in combinations(range(9), 3)) == 74
    assert sum(comb(5, k) * 3 ** k for k in range(6)) == 4 ** 5 == 1024 == 2 ** 10
    assert [comb(5, k) * 3 ** k for k in range(6)] == [1, 15, 90, 270, 405, 243]
    same = sum(sum(a) == sum(b) for a in product((0, 1), repeat=5) for b in product((0, 1), repeat=5))
    assert same == 252 == comb(10, 5) == sum(c * c for c in STEP5)
    assert comb(8, 3) == 56 and comb(7, 2) == 21 and 56 - 21 - 21 == 14 and Fraction(5 - 3 + 1, 5 + 1) * 56 == 28
    votes = [[1 if i not in c else -1 for i in range(8)] for c in combinations(range(8), 3)]
    assert sum(all(sum(v[:i + 1]) > 0 for i in range(8)) for v in votes) == 14 and sum(all(sum(v[:i + 1]) >= 0 for i in range(8)) for v in votes) == 28
    for n in range(2, 12):
        for k in range(1, n):
            assert comb(n - 1, k - 1) * comb(n, k + 1) * comb(n + 1, k) == comb(n - 1, k) * comb(n + 1, k + 1) * comb(n, k - 1)
    assert 4 * 10 * 15 == 6 * 20 * 5 == 600 and prod((4, 6, 10, 20, 15, 5)) == 600 ** 2
    assert [k for k in range(21) if comb(20, k) % 2] == [0, 4, 16, 20] and bin(1000).count('1') == 6 and 512 + 256 + 128 + 64 + 32 + 8 == 1000
    assert 256 + 128 + 64 + 32 + 8 == 488 and comb(1000, 488) % 2 == 1 and sum(comb(1000, k) % 2 for k in range(1001)) == 64
    assert comb(15, 3) == 455 == 5 * 7 * 13 and 455 % 15 == 5
    print('ok')
