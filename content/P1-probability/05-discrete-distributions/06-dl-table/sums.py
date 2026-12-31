"""The numbers of P1 5.6: six laws, the bridges between them, and a count without a card."""
from fractions import Fraction
from math import comb, exp, factorial


def binom(n, p, k):
    return comb(n, k) * p ** k * (1 - p) ** (n - k)


def negbin(r, p, n):
    return comb(n - 1, r - 1) * p ** r * (1 - p) ** (n - r)


def hyper(big, marked, n, k):
    return Fraction(comb(marked, k) * comb(big - marked, n - k), comb(big, n))


def poisson(m, k):
    return exp(-m) * m ** k / factorial(k)


def different(crowns=30, streets=50):
    """The exact law of the number of different streets that are king in a month."""
    row = [Fraction(1)] + [Fraction(0)] * crowns
    for _ in range(crowns):
        row = [row[j] * Fraction(j, streets) + (row[j - 1] * Fraction(streets - j + 1, streets) if j else 0) for j in range(crowns + 1)]
    return row


ONCE = 1 - Fraction(49, 50) ** 30
STREETS = [float(q) for q in different()]
CARD = [binom(50, float(ONCE), k) for k in range(51)]
THIRD = [negbin(3, 1 / 6, n) for n in range(3, 11)]
SIXES = [binom(10, 1 / 6, k) for k in range(11)]

if __name__ == '__main__':
    assert [round(x, 4) for x in SIXES[:3]] == [.1615, .3230, .2907] and round(sum(SIXES[3:]), 4) == .2248
    assert [round(x, 4) for x in THIRD] == [.0046, .0116, .0193, .0268, .0335, .0391, .0434, .0465] and round(sum(round(x, 4) for x in THIRD), 4) == .2248
    # one question, three cards
    rows = [[float(hyper(500, 10, 7, k)), binom(7, .02, k), poisson(.14, k)] for k in (0, 1)]
    assert [[round(q, 4) for q in row] for row in rows] == [[.8674, .8681, .8694], [.1254, .1240, .1217]]
    # the means of the sorted letters
    assert round(10 / 6, 2) == 1.67 and 3 * Fraction(6, 10) == Fraction(9, 5)
    # different streets in a month
    law = different()
    mean = sum(k * q for k, q in enumerate(law))
    assert sum(law) == 1 and mean == 50 * ONCE and round(float(mean), 1) == 22.7 and round(float(ONCE), 3) == .455
    parts = ((0, 21), (21, 26), (26, 31), (31, 51))
    assert [round(sum(CARD[a:b]), 3) for a, b in parts] == [.265, .520, .201, .014]
    assert [round(sum(STREETS[a:b]), 3) for a, b in parts] == [.111, .829, .060, 0]
    # Oliver's 47 mornings, and the answers
    assert round(1 - (1 - 1 / 500) ** 47, 2) == .09
    assert sum(comb(5, k) for k in (0, 1)) == 6 and Fraction(2) / Fraction(1, 2) == 4 == 2 * Fraction(1, 2) / Fraction(1, 4)
    print('ok')
