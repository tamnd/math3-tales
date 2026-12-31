"""The numbers of P1 4.1: the umbrella policy, the grand umbrella, the first head and the hiccups."""
from fractions import Fraction as F
from math import log

BOOK = {0: 90, 10: 6, 50: 4}                 # payment in pennies: how many of 100 umbrellas
GRAND = {0: 89, 10: 6, 50: 4, 500: 1}


def mean(table):
    """The mean of a table value -> weight, where the weights can have any sum."""
    return sum(F(v) * w for v, w in table.items()) / sum(table.values())


MEAN, BIG = mean(BOOK), mean(GRAND)


def first_head(n):
    """Hooks 1 to n of the first head: the sum of k / 2^k."""
    return sum(F(k, 2 ** k) for k in range(1, n + 1))


def hiccups(n):
    """Hooks 1 to n of the hiccup table: value k with the weight 1/(k(k+1))."""
    return sum(1 / (k + 1) for k in range(1, n + 1))


def two_clerks(steps=200_000):
    """Gains 1/2, 1/4, ... and losses 1/3, 1/5, ...: one by one, and two gains for each loss."""
    a = sum(1 / (2 * k) - 1 / (2 * k + 1) for k in range(1, steps))
    b = sum(1 / (4 * k - 2) + 1 / (4 * k) - 1 / (2 * k + 1) for k in range(1, steps))
    return a, b


if __name__ == '__main__':
    assert sum(BOOK.values()) == 100 and sum(v * w for v, w in BOOK.items()) == 260 and MEAN == F(26, 10)
    assert 90 * MEAN == 234 and 6 * (10 - MEAN) == F(444, 10) and 4 * (50 - MEAN) == F(1896, 10)
    assert 6 * (10 - MEAN) + 4 * (50 - MEAN) == 234
    # the second way: the marks counted from the other end
    assert mean({50 - v: w for v, w in BOOK.items()}) == 50 - MEAN
    # the wrong guesses: finger at 0 and at 25
    assert sum(w * (v - 0) for v, w in BOOK.items()) == 260
    assert 90 * 25 + 6 * 15 == 2340 and 4 * 25 == 100
    # the grand umbrella
    assert sum(GRAND.values()) == 100 and BIG == F(76, 10)
    # one penny if anything happens
    assert mean({0: 90, 1: 10}) == F(1, 10)
    # by customers: the list of a hundred lines has the same sum
    lines = [v for v, w in BOOK.items() for _ in range(w)]
    assert len(lines) == 100 and sum(lines) == 260
    # the first head: what is missing to 2 after n hooks is (n + 2)/2^n
    assert [first_head(n) for n in (1, 2, 3, 4, 5)] == [F(1, 2), 1, F(11, 8), F(13, 8), F(57, 32)]
    assert all(2 - first_head(n) == F(n + 2, 2 ** n) for n in range(1, 60))
    assert round(float(first_head(5)), 2) == 1.78 and round(float(first_head(10)), 3) == 1.988
    # the hiccups: the weights have the sum 1 - 1/(n + 1), and the pulls have no bound
    assert all(sum(F(1, k * (k + 1)) for k in range(1, n + 1)) == 1 - F(1, n + 1) for n in range(1, 60))
    assert [round(hiccups(n), 1) for n in (10, 100, 1000, 10_000)] == [2.0, 4.2, 6.5, 8.8]
    assert round(hiccups(1_000_000), 1) == 13.4
    assert F(1, 3) + F(1, 4) > F(1, 2) and sum(F(1, k) for k in range(5, 9)) > F(1, 2) and sum(F(1, k) for k in range(9, 17)) > F(1, 2)
    a, b = two_clerks()
    assert abs(a - (1 - log(2))) < 1e-5 and abs(b - (1 - log(2) / 2)) < 1e-5
    assert round(a, 2) == .31 and round(b, 2) == .65
    # think about it
    assert mean({0: 90, 20: 6, 100: 4}) == 2 * MEAN and mean({4: 90, 14: 6, 54: 4}) == MEAN + 4 == F(66, 10)
    assert mean({0: 96, 50: 4}) == 2 and mean({0: 999, 1000: 1}) == 1
    print('ok')
