"""The numbers of tale 11.3: a share of a loaf in flags 1/n, and coins."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, pairwise

LOAF = 1200  # grams
SHARE = F(7, 15)
SUGAR = 342.3 * 1.66054e-24  # the weight of one molecule of sugar in grams


def greedy(x):
    """The numbers n of the largest flags 1/n that fit, and the rests."""
    flags, rests = [], []
    while x:
        n = -(-x.denominator // x.numerator)
        x -= F(1, n)
        flags.append(n)
        rests.append(x)
    return flags, rests


def pay(amount, coins):
    """The largest coin that fits, again and again. The second value is what stays unpaid."""
    out = []
    while any(c <= amount for c in coins):
        out.append(max(c for c in coins if c <= amount))
        amount -= out[-1]
    return out, amount


def fewest(amount, coins):
    """The least number of coins that pay the amount."""
    for k in range(amount + 1):
        if any(sum(c) == amount for c in combinations_with_replacement(coins, k)):
            return k
    return None


if __name__ == '__main__':
    assert SHARE * LOAF == 560
    # halving: three pieces, and the rest is the same share, sixteen times smaller
    halves = [F(1, 4), F(1, 8), F(1, 16)]
    assert [h * LOAF for h in halves] == [300, 150, 75] and LOAF / 2 > 560
    rest = SHARE - sum(halves)
    assert rest * LOAF == 35 and rest == SHARE / 16 and F(1, 32) > rest > F(1, 64)
    # the largest flag first
    assert greedy(SHARE) == ([3, 8, 120], [F(2, 15), F(1, 120), 0])
    assert [LOAF * r for r in greedy(SHARE)[1]] == [160, 10, 0] and LOAF // 120 == 10
    assert F(LOAF, 7) > 160 > F(LOAF, 8) == 150
    assert greedy(F(4, 13)) == ([4, 18, 468], [F(3, 52), F(1, 468), 0])
    assert greedy(F(3, 7))[0] == [3, 11, 231] and [r.numerator for r in greedy(F(3, 7))[1]] == [2, 1, 0]
    assert greedy(F(4, 5))[0] == [2, 4, 20]
    assert greedy(F(4, 17))[0] == [5, 29, 1233, 3039345] and [r.numerator for r in greedy(F(4, 17))[1]] == [3, 2, 1, 0]
    assert F(35, LOAF) == F(7, 240)
    # the top number falls, the pieces are all different, and there are at most as many as the top number
    for q in range(2, 90):
        for p in range(1, q):
            flags, rests = greedy(F(p, q))
            tops = [F(p, q).numerator] + [r.numerator for r in rests]
            assert all(a > b for a, b in pairwise(tops)) and len(flags) <= p and flags == sorted(set(flags))
    # three portions laid end to end
    assert 3 * SHARE - 1 == F(6, 15) and F(6, 15) / 3 == F(2, 15) and 2 * SHARE < 1
    for n in range(2, 50):
        assert F(1, n - 1) - F(1, n) == F(1, n * (n - 1)) <= F(1, n)
    # other ways
    assert F(1, 3) + F(1, 10) + F(1, 30) == SHARE and [LOAF // n for n in (3, 10, 30)] == [400, 120, 40]
    assert not any((SHARE - F(1, n)).numerator == 1 for n in (3, 4)) and F(1, 5) * 2 < SHARE
    flags = greedy(F(5, 121))[0]
    assert flags == [25, 757, 763309, 873960180913, 1527612795642093418846225] and len(str(flags[-1])) == 25
    assert F(1, 33) + F(1, 121) + F(1, 363) == F(5, 121)
    assert SUGAR < LOAF / flags[-1] < 2 * SUGAR
    # coins
    assert pay(6, (1, 3, 4)) == ([4, 1, 1], 0) and fewest(6, (1, 3, 4)) == 2 and pay(6, (3, 4)) == ([4], 2)
    assert [n for n in range(1, 13) if len(pay(n, (1, 3, 4))[0]) > fewest(n, (1, 3, 4))] == [6, 10]
    assert all(len(pay(n, (1, 2, 5, 10))[0]) == fewest(n, (1, 2, 5, 10)) for n in range(1, 41))
    print('ok')
