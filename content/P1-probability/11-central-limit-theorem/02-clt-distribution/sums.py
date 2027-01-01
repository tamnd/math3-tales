"""Check of the numbers of the tale "When Are Two Curves Nearly One?"."""
from fractions import Fraction
from itertools import product
from math import comb, erfc, sqrt

COINS = (4, 16, 64, 256)
MARKS = 9


def below(x):
    """The area under the normal curve to the left of x."""
    return erfc(-x / sqrt(2)) / 2


def jumping(n, x):
    """The chance that a hand with n marks stands at most at the place x of the round, x from 0 up to 1."""
    return Fraction(min(int(x * n) + 1, n), n)


def baker(n, x):
    """1 if a baker who opens 1/n hour after nine is open at the time x, in hours after nine."""
    return int(x >= Fraction(1, n))


def stair(n):
    """The steps of the total of n signs, divided by the root of n: (place, height before the step, height after it)."""
    out, height = [], Fraction(0)
    for k in range(n + 1):
        p = Fraction(comb(n, k), 2 ** n)
        out.append(((2 * k - n) / sqrt(n), float(height), float(height + p)))
        height += p
    return out


def gap(n):
    """The largest distance between the stair and the normal area, and its place. It lies at an end of a step, because both only rise."""
    return max((max(abs(a - below(x)), abs(b - below(x))), x) for x, a, b in stair(n))


if __name__ == '__main__':
    q, h, t = Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)
    assert [jumping(60, x) for x in (q, h, t)] == [Fraction(16, 60), Fraction(31, 60), Fraction(46, 60)]
    assert [jumping(600, x) for x in (q, h, t)] == [Fraction(151, 600), Fraction(301, 600), Fraction(451, 600)]
    assert [round(float(jumping(60, x)), 3) for x in (q, h, t)] == [.267, .517, .767]
    assert [round(float(jumping(600, x)), 4) for x in (q, h, t)] == [.2517, .5017, .7517]
    # the stair is never lower than the ramp and never more than one step above it
    for n in (60, 600):
        assert all(0 <= jumping(n, Fraction(i, 7919)) - Fraction(i, 7919) <= Fraction(1, n) for i in range(7920))
    # the baker: at nine always 0, six minutes later 1 from day 10 on
    assert [baker(n, 0) for n in (1, 2, 10, 60, 3600)] == [0] * 5
    assert [baker(n, Fraction(1, 10)) for n in (1, 2, 9, 10, 60, 3600)] == [0, 0, 0, 1, 1, 1]
    assert [Fraction(60, n) for n in (1, 2, 3, 10, 60)] == [60, 30, 20, 6, 1] and Fraction(3600, 3600) == 1
    # the coins
    assert [round(comb(n, n // 2) / 2 ** n, 4) for n in COINS] == [.375, .1964, .0993, .0498]
    for n, g in zip(COINS, (.1875, .0982, .0497, .0249), strict=True):
        size, place = gap(n)
        assert abs(place) < 1e-9 and round(size, 4) == g and abs(size - comb(n, n // 2) / 2 ** (n + 1)) < 1e-12
    # a second way for 4 and 16 coins: all rows of signs
    for n in (4, 16):
        assert sum(sum(row) == 0 for row in product((1, -1), repeat=n)) == comb(n, n // 2)
    # nine marks: the largest gap is at most the largest gap at the marks and 1/10
    for n in COINS:
        marks = []
        for j in range(1, MARKS + 1):
            lo, hi = -9.0, 9.0
            for _ in range(80):
                mid = (lo + hi) / 2
                lo, hi = (mid, hi) if below(mid) < j / 10 else (lo, mid)
            x = hi
            marks.append(abs(max((b for place, a, b in stair(n) if place <= x), default=0) - below(x)))
        assert gap(n)[0] <= max(marks) + .1
    # the spread of the mean number of buns
    assert round(sqrt(2.4 / 100), 3) == .155 and round(sqrt(2.4 / 10000), 4) == .0155
    # 100 coins: heads and tails have the same law, and the counts agree only at 50
    assert all(comb(100, k) == comb(100, 100 - k) for k in range(101)) and [k for k in range(101) if k == 100 - k] == [50]
    # question 3
    assert all(abs(jumping(12, Fraction(i, 1000)) - Fraction(i, 1000)) <= Fraction(1, 12) for i in range(1001))
    print('ok')
