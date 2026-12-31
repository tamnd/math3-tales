"""The numbers of P1 5.1: the cup with three lots and the 30 mornings of Lantern Street."""
from fractions import Fraction
from math import comb, sqrt

LOTS, STREET, DAYS = 500, 10, 30
P = Fraction(STREET, LOTS)


def binomial(n, p, k):
    return comb(n, k) * p ** k * (1 - p) ** (n - k)


CUP = [comb(4, k) * 2 ** (4 - k) for k in range(5)]  # ways of 81 with k crowns
MONTH = [binomial(DAYS, P, k) for k in range(DAYS + 1)]
THOUSAND = [round(1000 * m) for m in MONTH[:5]]
MEAN, SPREAD = DAYS * P, sqrt(DAYS * P * (1 - P))
SPREADS = {n: (float(n * P), sqrt(n * P * (1 - P)), sqrt(P * (1 - P) / n)) for n in (30, 120, 3000)}

if __name__ == '__main__':
    from itertools import product
    rows = list(product(range(3), repeat=4))  # lot 0 belongs to Lantern Street
    assert len(rows) == 81 and CUP == [sum(row.count(0) == k for row in rows) for k in range(5)] == [16, 32, 24, 8, 1]
    assert [comb(4, k) for k in range(5)] == [1, 4, 6, 4, 1] and Fraction(24, 81) == Fraction(8, 27)
    assert round(24 / 81, 3) == .296
    assert P == Fraction(1, 50) and sum(MONTH) == 1 and THOUSAND == [545, 334, 99, 19, 3] and sum(THOUSAND) == 1000
    assert round(float(1000 * sum(MONTH[5:])), 1) == .3 and round(1000 * (1 - MONTH[0])) == 455
    # a second way: add one morning at a time
    law = [Fraction(1)]
    for _ in range(DAYS):
        law = [(law[k] if k < len(law) else 0) * (1 - P) + (law[k - 1] * P if k else 0) for k in range(len(law) + 1)]
    assert law == MONTH
    assert sum(k * m for k, m in enumerate(THOUSAND)) == 334 + 198 + 57 + 12 == 601
    assert MEAN == Fraction(6, 10) == sum(k * m for k, m in enumerate(MONTH))
    assert sum(k * k * m for k, m in enumerate(MONTH)) - MEAN ** 2 == DAYS * P * (1 - P) == Fraction(588, 1000)
    assert round(SPREAD, 2) == .77 and P * (1 - P) == Fraction(196, 10000)
    assert [round(x, 2) for x in SPREADS[120][:2]] == [2.4, 1.53] and [round(x, 1) for x in SPREADS[3000][:2]] == [60, 7.7]
    assert [round(SPREADS[n][2], 4) for n in (30, 120, 3000)] == [.0256, .0128, .0026]
    # one step, one factor
    for k in range(DAYS):
        assert MONTH[k + 1] / MONTH[k] == Fraction(DAYS - k, k + 1) * Fraction(1, 49)
    assert [round(float(Fraction(30 - k, k + 1) / 49), 2) for k in range(4)] == [.61, .30, .19, .14]
    assert round(545 * 30 / 49) == 334 and round(334 * 29 / 98) == 99
    half = [binomial(30, Fraction(1, 2), k) for k in range(31)]
    tenth = [binomial(30, Fraction(1, 10), k) for k in range(31)]
    assert max(range(31), key=lambda k: half[k]) == 15 and max(range(31), key=lambda k: tenth[k]) == 3
    assert round(1000 * sum(MONTH[:2])) == 879 and round(1000 * sum(MONTH[:3])) == 978
    # one lot each day is not given back: the second draw is no longer the same
    assert Fraction(9, 499) < P < Fraction(10, 499)
    # the letters of Pepys and Newton
    six = Fraction(1, 6)
    least = [1 - sum(binomial(6 * m, six, k) for k in range(m)) for m in (1, 2, 3)]
    assert [round(float(x), 3) for x in least] == [.665, .619, .597]
    print('ok')
