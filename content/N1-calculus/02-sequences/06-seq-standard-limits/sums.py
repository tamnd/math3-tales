"""The numbers of tale 2.6: the little book of the pilot."""
from fractions import Fraction as F
from math import comb


def left(r, n):
    return r ** n


def bound(h, n):  # Bernoulli: (1 + h)^n is at least this
    return 1 + n * h


def root(c, n):
    return c ** (1 / n)


def race(k, r, n):  # n^k against r^n
    return F(n ** k) / F(r) ** n


if __name__ == '__main__':
    half, nine = F(1, 2), F(9, 10)
    assert [left(half, n) for n in (1, 2, 5, 10)] == [half, F(1, 4), F(1, 32), F(1, 1024)]
    assert 0.9 < 2 ** -20 * 1e6 < 1  # milligrams of a cake of one kilogram
    assert [round(float(left(nine, n)), 3) for n in (1, 2, 5, 10, 20, 50)] == [0.9, 0.81, 0.59, 0.349, 0.122, 0.005]
    assert [round(float(left(half, n)), 6) for n in (5, 10, 20)] == [0.03125, 0.000977, 0.000001]
    # Bernoulli for the cheese: 10/9 = 1 + 1/9
    assert 1 / nine == 1 + F(1, 9)
    for h in (F(1, 9), F(1, 4), F(1), F(1, 10)):
        assert all((1 + h) ** n >= bound(h, n) for n in range(1, 120))
    assert all(left(nine, n) <= F(9, 9 + n) for n in range(1, 300))
    assert F(9, 9 + 90) == F(1, 11) and left(nine, 90) < F(1, 10000)
    assert (F(5, 4)) ** 8 > 5.9 and bound(F(1, 4), 8) == 3
    # roots of 1,000
    assert [round(root(1000, n), 4) for n in (1, 3, 10, 100, 1000)] == [1000, 10, 1.9953, 1.0715, 1.0069]
    assert all(root(1000, n) - 1 <= 999 / n for n in range(1, 3000))
    # roots of n
    assert [round(root(n, n), 3) for n in (1, 2, 3, 4, 5, 10, 100, 1000)] == [1, 1.414, 1.442, 1.414, 1.38, 1.259, 1.047, 1.007]
    assert max(range(1, 2000), key=lambda n: root(n, n)) == 3
    assert all(root(n, n) - 1 <= (2 / (n - 1)) ** .5 for n in range(2, 3000))
    assert (2 / 200) ** .5 == 0.1 and round(root(201, 201), 3) == 1.027
    assert comb(5, 2) == 10
    # n^2 against 2^n
    assert [race(2, 2, n) for n in (1, 2, 3, 4, 5)] == [half, 1, F(9, 8), 1, F(25, 32)]
    assert round(float(race(2, 2, 10)), 3) == 0.098 and round(float(race(2, 2, 20)), 5) == 0.00038
    assert all(2 ** n >= comb(n, 3) for n in range(3, 200)) and comb(10, 3) == 120
    # n^10 against 1.1^n
    tenth = F(11, 10)
    assert max(range(1, 2000), key=lambda n: race(10, tenth, n)) == 105
    assert 3.8e9 < race(10, tenth, 10) < 3.9e9 and 7.2e15 < race(10, tenth, 105) < 7.4e15 and 4.0e-12 < race(10, tenth, 1000) < 4.1e-12
    assert 2.2e12 < race(10, tenth, 300) < 2.4e12 and round(100 * float(race(10, tenth, 300) / race(10, tenth, 105)), 2) == 0.03
    assert (1 + 7) ** 3 == 1 + 3 * 7 + 3 * 7 ** 2 + 7 ** 3 and comb(3, 2) == 3 and round(1000 ** .5, 1) == 31.6
    # question 1
    assert left(nine, 44) < F(1, 100) < left(nine, 43) and F(9, 9 + 891) == F(1, 100)
    # the example (3 * 2^n + n^2) / (2^n + 5)
    assert [round((3 * 2 ** n + n * n) / (2 ** n + 5), 3) for n in (1, 5, 10, 20)] == [1, 3.27, 3.083, 3.0]
    # the note on Malthus
    assert [7 * 2 ** k for k in range(5)] == [7, 14, 28, 56, 112] and [7 * (k + 1) for k in range(5)] == [7, 14, 21, 28, 35]
    assert 2 ** 9 == 512 and 2 ** 12 == 4096
    print('ok')
