"""The numbers of N1 3.2: one hundred percent interest in n parts, one part too many, and the number between."""
from fractions import Fraction as F
from math import e, exp, expm1, log1p


def low(n):
    """The height after one year, with n parts."""
    return exp(n * log1p(1 / n))


def high(n):
    """The same with one part too many."""
    return exp((n + 1) * log1p(1 / n))


def year(n):
    """The heights during the year, exactly: after 0, 1, ..., n parts."""
    return [(1 + F(1, n)) ** k for k in range(n + 1)]


SECONDS = 365 * 24 * 60 * 60
LOSS = [(1 - F(1, 9)) ** k for k in range(4)]     # one ninth is taken away three times

if __name__ == '__main__':
    assert year(1) == [1, 2] and year(2) == [1, F(3, 2), F(9, 4)] and year(3)[-1] == F(64, 27)
    assert [f'{low(n):.4f}' for n in (1, 2, 4, 12, 365)] == ['2.0000', '2.2500', '2.4414', '2.6130', '2.7146']
    assert f'{low(3):.4f}' == '2.3704'
    # Bernoulli: with interest on interest there is at least 1 + mx, also for a loss of at most everything
    for m in range(1, 30):
        for k in range(-20, 41):
            x = F(k, 20)
            assert (1 + x) ** m >= 1 + m * x
            assert m == 1 or x == 0 or (1 + x) ** m > 1 + m * x
    assert LOSS[3] == F(512, 729) > F(2, 3)
    assert [f'{float(v):.3f}' for v in LOSS] == ['1.000', '0.889', '0.790', '0.702']
    lows, highs = [(1 + F(1, n)) ** n for n in range(1, 81)], [(1 + F(1, n)) ** (n + 1) for n in range(1, 81)]
    assert lows[2] == F(3, 2) ** 3 * (1 - F(1, 9)) ** 3 > F(3, 2) ** 3 * F(2, 3) == lows[1]
    assert highs[1] == F(4, 3) ** 3 * (1 + F(1, 8)) ** 3 > F(4, 3) ** 3 * F(4, 3) == highs[2]
    for n in range(1, 80):
        assert lows[n] == (1 + F(1, n)) ** (n + 1) * (1 - F(1, (n + 1) ** 2)) ** (n + 1) > lows[n - 1]
        assert highs[n] < highs[n - 1] and lows[n] < 3 and highs[n - 1] - lows[n - 1] == lows[n - 1] / n
        if n > 1:
            assert highs[n - 2] == (1 + F(1, n)) ** n * (1 + F(1, n * n - 1)) ** n and 1 + F(n, n * n - 1) > 1 + F(1, n)
    assert highs[:2] == [4, F(27, 8)] and f'{high(3):.4f}' == '3.1605'
    assert f'{high(5):.3f}' == '2.986' and high(5) < 3 and all(lows[k] < lows[4] < 3 for k in range(4))
    # the general steps: the multipliers of n and n + 1 parts, for the honest and the dishonest year
    for n in range(1, 80):
        assert (1 + F(1, n + 1)) / (1 + F(1, n)) == F(n * (n + 2), (n + 1) ** 2) == 1 - F(1, (n + 1) ** 2)
        assert (1 - F(1, n + 1)) * (1 + F(1, n)) == 1 and F(n + 1, n * (n + 2)) > F(1, n + 1)
        assert highs[n - 1] == ((1 + F(1, n + 1)) * (1 + F(1, n * (n + 2)))) ** (n + 1)
    # the table of the two columns
    assert [f'{high(n):.4f}' for n in (1, 10, 100, 1000)] == ['4.0000', '2.8531', '2.7319', '2.7196']
    assert [f'{low(n):.4f}' for n in (1, 10, 100, 1000)] == ['2.0000', '2.5937', '2.7048', '2.7169']
    assert [f'{high(n) - low(n):.4f}' for n in (1, 10, 100, 1000)] == ['2.0000', '0.2594', '0.0270', '0.0027']
    assert abs(e - 2.71828) < 5e-6
    # from one form a day to one form a second
    assert SECONDS == 31_536_000 and 0.0036 < low(SECONDS) - low(365) < 0.0038
    assert 0.10 < low(365) - low(12) < 0.102
    # the quick sum: 14 numbers give ten decimals
    total = term = F(1)
    for k in range(1, 14):
        term /= k
        total += term
    assert abs(float(total) - e) < 5e-11
    # the questions
    assert abs(low(10 ** 7) ** 2 - e * e) < 1e-5 and abs(e * e - 7.389) < 5e-4
    assert expm1(1) > 1.718
    print('ok')
