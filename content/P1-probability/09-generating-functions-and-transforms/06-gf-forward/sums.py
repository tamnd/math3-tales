"""The numbers of P1 9.6: a hundred stamps, the bound from the hanger at one point s, and the exact chances."""
from fractions import Fraction as F
from math import comb, exp, log

UMBRELLAS = (F(2, 10), F(4, 10), F(1, 10), F(3, 10))


def tail(a, n=100):
    """The exact chance of at least a heads in n tosses."""
    return F(sum(comb(n, k) for k in range(a, n + 1)), 2 ** n)


def bound(s, a=75, n=100):
    """The hanger of n coins at s, divided by the power a of s."""
    return ((1 + F(s)) / 2) ** n / F(s) ** a


def best(a, n=100):
    return F(a, n - a)


def promise(a, n=100):
    """The promise of chapter 4 from the mean and the variance, for both sides together."""
    return F(n, 4) / (a - F(n, 2)) ** 2


def near(x, want, digits=2):
    return f'{float(x):.{digits}e}' == f'{want:.{digits}e}'


if __name__ == '__main__':
    assert promise(75) == F(4, 100) and 365 * .04 == 14.6
    assert near(tail(75), 2.82e-7) and 3.5e6 < 1 / tail(75) < 3.6e6 and len(str(comb(100, 75))) == 24
    # the umbrellas
    g = sum(p * 2 ** k for k, p in enumerate(UMBRELLAS))
    assert g == F(38, 10) and [p * 2 ** k for k, p in enumerate(UMBRELLAS)] == [F(1, 5), F(4, 5), F(2, 5), F(12, 5)] and g / 8 == F(475, 1000)
    # the letters
    assert near(1.5 ** 100, 4.07e17) and near(2 ** 75, 3.78e22) and near(bound(2), 1.08e-5) and 250 < 1 / bound(2) / 365 < 256
    assert near(bound(F(3, 2)), 3.05e-4) and near(bound(3), 2.08e-6) and bound(3) == F(2 ** 100, 3 ** 75) and .107 < bound(10) < .109
    assert [round(1 / bound(s)) for s in (F(3, 2), 2, 3, 4, 10)] == [3280, 92923, 479838, 229350, 9]
    assert round(1 / tail(75) / 1000) == 3548 and round(1 / tail(60)) == 35 and near(1 / tail(90), 6.5e16, 1)
    assert round(1 / bound(best(60), 60), 1) == 7.5 and near(1 / bound(9, 90), 9.7e15, 1) and 1 / promise(90) == 64
    assert 7 < bound(3) / tail(75) < 7.5 and round(F(4, 100) / tail(75) / 1000) == 142 and round(F(2, 100) / tail(75) / 1000) == 71
    assert round(100 * 10 / 11) == 91
    # the best s, by trying many values, and the balance of slopes
    for a in (60, 69, 75, 90):
        assert all(bound(best(a), a) <= bound(F(i, 50), a) for i in range(51, 700)) and F(100) / (1 + best(a)) == a / best(a)
        assert bound(best(a), a) >= tail(a)
    assert F(3, 4) * 100 == 75
    # the table
    assert promise(60) == F(1, 4) and round(float(promise(90)), 4) == .0156
    assert round(float(bound(best(60), 60)), 3) == .134 and round(float(tail(60)), 3) == .028
    assert near(bound(9, 90), 1.04e-16) and near(tail(90), 1.5e-17, 1)
    # ten times as many letters
    assert promise(750, 1000) == F(4, 1000) and bound(3, 750, 1000) == bound(3) ** 10 and len(str(int(1 / bound(3) ** 10))) == 57
    assert round(2 / 3 ** .75, 3) == .877 and abs((2 / 3 ** .75) ** 100 / float(bound(3)) - 1) < 1e-9
    # one coin for all letters: the bound holds, and it is never below one half
    assert min((1 + s ** 100) / 2 / s ** 75 for s in (1 + i / 1000 for i in range(1, 200))) > .87
    # the questions
    assert round(float(bound(best(69), 69)), 4) == .0006 and round(float(tail(69)), 5) == .00009 and .0013 < bound(best(68), 68) < .0014
    assert round(exp(3) / 256, 3) == .078 and round(1 - exp(-1) * (1 + 1 + 1 / 2 + 1 / 6), 3) == .019
    t = 4 / 15
    assert abs(exp(-15 * t) / (1 - 3 * t) - 5 * exp(-4)) < 1e-12 and round(5 * exp(-4), 3) == .092 and round(exp(-5), 3) == .007 and log(1) == 0
