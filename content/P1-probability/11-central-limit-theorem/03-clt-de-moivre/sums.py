"""Check of the numbers of the tale "A Thousand Coins by Hand"."""
from fractions import Fraction
from math import comb, e, erfc, exp, factorial, lgamma, log, pi, prod, sqrt

COINS, HALF = 1000, 500
SPREAD = sqrt(250)
EDGE = Fraction(2, 1000)                 # the chance that a thrown coin comes to rest on its edge
STEPS = (1, 10, 16, 32, 50)


def hill(x):
    """The normal curve."""
    return exp(-x * x / 2) / sqrt(2 * pi)


def below(x):
    """The area under the normal curve to the left of x."""
    return erfc(-x / sqrt(2)) / 2


def heads(k):
    """The exact chance of k heads with a thousand coins."""
    return Fraction(comb(COINS, k), 2 ** COINS)


def edges(k):
    """The exact chance that k of a thousand coins stand on their edge."""
    return comb(COINS, k) * EDGE ** k * (1 - EDGE) ** (COINS - k)


def stirling(m):
    """The formula of Stirling, for m that is not too large."""
    return sqrt(2 * pi * m) * (m / e) ** m


def share(d):
    """The bar at 500 + d as a part of the bar at 500, step by step."""
    return prod((Fraction(HALF - j + 1, HALF + j) for j in range(1, d + 1)), start=Fraction(1))


if __name__ == '__main__':
    middle = float(heads(HALF))
    assert round(middle, 5) == .02523 or round(middle, 4) == .0252
    assert round(1 / middle, 1) == 39.6 and round(1 / sqrt(500 * pi), 4) == .0252
    assert abs(1 / sqrt(500 * pi) / middle - 1) < .0003
    assert round(sqrt(500 * pi), 1) == 39.6
    assert round(SPREAD, 2) == 15.81 and abs(hill(0) / SPREAD - 1 / sqrt(500 * pi)) < 1e-15
    # the giants
    digits = [len(str(x)) for x in (2 ** COINS, comb(COINS, HALF), factorial(COINS), factorial(HALF))]
    assert digits == [302, 300, 2568, 1135], digits
    # Stirling
    table = [(m, factorial(m), round(stirling(m), 1), round(100 * stirling(m) / factorial(m), 1)) for m in (1, 2, 5, 10)]
    assert table == [(1, 1, .9, 92.2), (2, 2, 1.9, 96.0), (5, 120, 118.0, 98.3), (10, 3628800, 3598695.6, 99.2)], table
    big = exp(.5 * log(2 * pi * 1000) + 1000 * log(1000) - 1000 - lgamma(1001))
    assert .9999 < big < 1
    # the way down, by the ratios and by the bars themselves
    assert [share(d) for d in (1, 2, 3)] == [Fraction(500, 501), Fraction(500 * 499, 501 * 502), Fraction(500 * 499 * 498, 501 * 502 * 503)]
    assert all(share(d) == heads(HALF + d) / heads(HALF) for d in range(60))
    assert all(Fraction(HALF - j + 1, HALF + j) == 1 - Fraction(2 * j - 1, HALF + j) for j in range(1, 60))
    assert all(sum(range(1, 2 * d, 2)) == d * d for d in range(60))
    assert [round(float(share(d)), 4) for d in STEPS] == [.9980, .8189, .5996, .1291, .0067]
    assert [round(exp(-d * d / 500), 4) for d in STEPS] == [.9980, .8187, .5993, .1290, .0067]
    # four coins: 6 rows with two heads, 12 turns, each row with three heads is reached 3 times
    assert comb(4, 2) * 2 == 12 == comb(4, 3) * 3 and round(exp(-.01), 5) == .99005
    # far from the middle the walk is wrong
    assert 5 < exp(-200 * 200 / 500) / float(share(200)) < 12
    # 490 to 510
    exact = float(sum(heads(k) for k in range(490, 511)))
    x = 10.5 / SPREAD
    assert round(x, 3) == .664 and round(exact, 4) == .4933 and round(below(x) - below(-x), 4) == .4934
    # the coin on its edge
    assert [round(float(edges(k)), 3) for k in range(6)] == [.135, .271, .271, .181, .090, .036]
    assert abs(sum(edges(k) for k in range(COINS + 1)) - 1) == 0
    s = sqrt(1000 * .002 * .998)
    assert round(s, 2) == 1.41
    rare = float(1 - sum(edges(k) for k in range(8)))
    smooth = 1 - below((7.5 - 2) / s)
    assert round(rare, 4) == .0011 and round(1 / rare, -1) == 930 and round(1 / smooth, -3) == 20000 and round(rare / smooth) == 22, (1 / rare, 1 / smooth)
    assert round(below((-.5 - 2) / s), 3) == .038
    # another coin: 100 throws with the chance 3/10
    p = [comb(100, k) * .3 ** k * .7 ** (100 - k) for k in range(101)]
    sd = sqrt(21)
    gap = max(abs(a - hill((k - 30) / sd) / sd) for k, a in enumerate(p))
    assert round(gap, 4) == .0018 and round(p[30], 3) == .087
    # questions: 100 coins, exactly 50 heads; 10 000 coins
    assert round(hill(0) / 5, 4) == .0798 and round(comb(100, 50) / 2 ** 100, 4) == .0796
    assert round(1 / sqrt(2 * pi * 2500), 5) == .00798
    print('ok')
