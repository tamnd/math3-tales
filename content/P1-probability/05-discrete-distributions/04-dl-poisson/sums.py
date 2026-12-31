"""The numbers of P1 5.4: letters to the king, towns with the same mean, and hooks."""
from fractions import Fraction
from math import comb, exp, factorial

MEAN = 2.5
TOWNS = [10, 50, 500, 5000]


def binom(n, p, k):
    return comb(n, k) * p ** k * (1 - p) ** (n - k) if k <= n else 0


def poisson(m, k):
    return exp(-m) * m ** k / factorial(k)


def distance(n, m=MEAN):
    """Half of the sum of all differences; what is left above 60 is far below the last digit."""
    return sum(abs(binom(n, m / n, k) - poisson(m, k)) for k in range(60)) / 2


ROWS = {n: [round(1000 * binom(n, MEAN / n, k), 1) for k in range(9)] for n in TOWNS}
LAW = [poisson(MEAN, k) for k in range(12)]
UPTO = [sum(LAW[:k + 1]) for k in range(12)]
STREETS = [(10 * k, binom(50, 1 / 200, k)) for k in range(4)]

if __name__ == '__main__':
    import random
    assert ROWS[10][:8] == [56.3, 187.7, 281.6, 250.3, 146.0, 58.4, 16.2, 3.1]
    assert ROWS[50][:8] == [76.9, 202.5, 261.1, 219.9, 136.0, 65.8, 26.0, 8.6]
    assert ROWS[500][:8] == [81.6, 205.0, 257.0, 214.4, 133.8, 66.7, 27.7, 9.8]
    assert ROWS[5000][:8] == [82.0, 205.2, 256.6, 213.8, 133.6, 66.8, 27.8, 9.9]
    assert [round(1000 * p, 1) for p in LAW[:8]] == [82.1, 205.2, 256.5, 213.8, 133.6, 66.8, 27.8, 9.9]
    assert [round(p, 4) for p in LAW[:7]] == [.0821, .2052, .2565, .2138, .1336, .0668, .0278]
    # the first line and the steps
    assert [round((1 - MEAN / n) ** n, 4) for n in TOWNS] == [.0563, .0769, .0816, .082] and round(exp(-2.5), 4) == .0821
    # the factor turned upside down: 1 / (1 - p), multiplied 1 / p times, and that 2.5 times over
    turned = [(m / (m - 1)) ** m for m in (4, 20, 200, 2000)]
    assert [round(q, 3) for q in turned] == [3.160, 2.790, 2.725, 2.719] and [round(1000 / q ** 2.5, 1) for q in turned] == [56.3, 76.9, 81.6, 82.0]
    assert round(1 / 2.725 ** 2.5, 4) == .0816 and distance(10) > 50 * distance(500)
    assert all(abs(LAW[k] - LAW[k - 1] * MEAN / k) < 1e-15 for k in range(1, 12))
    assert abs(binom(500, 1 / 200, 1) / binom(500, 1 / 200, 0) - 500 / 199) < 1e-9 and round(500 / 199, 4) == 2.5126 and round(499 / 398, 4) == 1.2538
    # hooks
    assert [round(u, 4) for u in UPTO[:9]] == [.0821, .2873, .5438, .7576, .8912, .9580, .9858, .9958, .9989]
    assert round(1 - UPTO[3], 3) == .242 and round(1 - UPTO[6], 4) == .0142 and round(1 - UPTO[8], 4) == .0011
    # sum, mean, variance
    many = [poisson(MEAN, k) for k in range(80)]
    assert abs(sum(many) - 1) < 1e-12 and abs(sum(k * p for k, p in enumerate(many)) - 2.5) < 1e-12
    assert abs(sum(k * k * p for k, p in enumerate(many)) - 2.5 ** 2 - 2.5) < 1e-12
    assert round(MEAN ** .5, 2) == 1.58
    assert Fraction(500, 200) == Fraction(5, 2) and Fraction(500, 200) * Fraction(199, 200) == Fraction(199, 80) and round(199 / 80, 2) == 2.49
    # how far, and the bound of Le Cam
    assert [round(distance(n), 4) for n in TOWNS] == [.0740, .0131, .0013, .0001] and all(distance(n) <= MEAN ** 2 / n for n in TOWNS)
    assert 500 * (1 / 200) ** 2 == .0125
    # streets that write together: the same mean, another law
    assert [round(p, 3) for _, p in STREETS] == [.778, .196, .024, .002] and 50 * 10 / 200 == 2.5 and round(100 * 50 / 200 * 199 / 200, 1) == 24.9
    # a second way: 4000 mornings with 500 people, fixed start; the error of a share is at most 0.008
    rng = random.Random(504)
    seen = [sum(rng.randrange(200) == 0 for _ in range(500)) for _ in range(4000)]
    assert all(abs(seen.count(k) / 4000 - LAW[k]) < .032 for k in range(9)) and abs(sum(seen) / 4000 - 2.5) < .1
    # the answers and the history notes
    assert round(poisson(2, 0), 3) == .135 and round(1 - 3 * exp(-2), 3) == .594
    assert abs(poisson(3, 2) - poisson(3, 3)) < 1e-12 and round(poisson(3, 3), 3) == .224
    assert sum(k * c for k, c in enumerate([109, 65, 22, 3, 1])) == 122 and [round(200 * poisson(.61, k), 1) for k in range(5)] == [108.7, 66.3, 20.2, 4.1, .6]
    print('ok')
