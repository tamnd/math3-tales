"""The numbers of N1 7.5: the sacks after t hours, the wait for one more, the book of the grandmother."""
from fractions import Fraction as F
from math import sqrt


def sacks(t):
    return t * t / 4


def hours(s):
    return 2 * sqrt(s)


def grandmother(t):
    return t + t ** 3


def back(s, low=0.0, high=10.0):
    """The hour at which the grandmother had s sacks, by halving."""
    for _ in range(60):
        middle = (low + high) / 2
        low, high = (middle, high) if grandmother(middle) < s else (low, middle)
    return low


def root(y, n):
    return y ** (1 / n)


if __name__ == '__main__':
    assert [sacks(F(t)) for t in (2, 4, 6, 8)] == [1, 4, 9, 16] and [hours(s) for s in (1, 4, 9, 16)] == [2, 4, 6, 8]
    assert [round(60 * (hours(s + 1) - hours(s)), 1) for s in (8, 9)] == [20.6, 19.5]
    # the speed at 6 is 3 sacks an hour, 1/3 of an hour for a sack; Oliver put 9 and got 4.5
    assert F(6, 2) == 3 and F(60, 3) == 20 and F(9, 2) == F(45, 10) and round(60 / 4.5, 1) == 13.3
    # shorter pieces: hours for a sack, after 9
    assert [round(60 * (hours(9 + k) - 6) / k, 2) for k in (1, .1, .01)] == [19.47, 19.94, 19.99]
    assert round(60 * (hours(9 - .01) - 6) / -.01, 2) == 20.01
    # near the start: a hundredth of a sack takes 12 minutes, that is 20 hours for a sack
    assert abs(hours(.01) - .2) < 1e-12 and abs(hours(.0001) - .02) < 1e-12 and round(.2 / .01) == 20 and round(.02 / .0001) == 200
    # the book of the grandmother
    assert [grandmother(t) for t in (0, 1, 2)] == [0, 2, 10] and 1 + 3 == 4 and 1 + 3 * 2 ** 2 == 13
    assert abs(back(2) - 1) < 1e-12 and [round((back(2 + k) - 1) / k, 4) for k in (.1, .01, .001)] == [.2454, .2495, .25]
    # roots and fractional powers
    for y in (.5, 2.0, 27.0):
        for n in (2, 3, 5):
            assert abs((root(y + 1e-6, n) - root(y - 1e-6, n)) / 2e-6 - root(y, n) / (n * y)) < 1e-6
    assert abs((8.001 ** (1 / 3) - 7.999 ** (1 / 3)) / .002 - 1 / 12) < 1e-6
    # questions
    f = lambda x: x ** 5 + 2 * x - 1
    assert f(1) == 2 and 5 + 2 == 7
    assert abs((8.001 ** (2 / 3) - 7.999 ** (2 / 3)) / .002 - 1 / 3) < 1e-6
    print('ok')
