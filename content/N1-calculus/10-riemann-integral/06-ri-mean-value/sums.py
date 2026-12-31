"""The numbers of tale 10.6: the bank of earth, 60 metres long, 10 metres wide and x(60 - x)/100 decimetres high, its level, the level meadow and the terrace.

A piece of the bank that is one metre long and one decimetre high is one cubic metre of earth, because the bank is 10 metres wide."""
import os
import sys
from fractions import Fraction as F
from math import isclose, sqrt

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from meadow import depth, equal, garden, whole


def table(n):
    """The mean of the heights at the n + 1 posts of n equal strips."""
    return sum(garden(x) for x in equal(n, 0, 60)) / (n + 1)


def dig(level):
    """The earth above a level between 0 and 9 decimetres, in cubic metres."""
    half = 10 * sqrt(9 - level)
    return 2 * ((9 - level) * half - half ** 3 / 300)


def fill(level):
    """The room below the level."""
    return dig(level) - (360 - 60 * level)


CALM = (30 - sqrt(300), 30 + sqrt(300))

if __name__ == '__main__':
    assert F(360, 60) == 6 and 0 * 60 <= 360 <= 9 * 60 == 540
    assert [garden(x) for x in range(0, 61, 10)] == [0, 5, 8, 9, 8, 5, 0] and garden(5) == F('2.75')
    assert {n: table(n) for n in (6, 12, 60, 600)} == {6: 5, 12: F('5.5'), 60: F('5.9'), 600: F('5.99')}
    assert all(table(n) == F(6 * (n - 1), n) for n in range(1, 200))
    assert [round(dig(x), 1) for x in (4.5, 6, 7)] == [127.3, 69.3, 37.7] and [round(fill(x), 1) for x in (4.5, 6, 7)] == [37.3, 69.3, 97.7]
    # the same earth, added up in thin slices
    n = 60000
    assert abs(sum(max(0, float(garden(F(60 * k, n))) - 6) for k in range(n)) * 60 / n - dig(6)) < 1e-3
    assert [round(x, 2) for x in CALM] == [12.68, 47.32] and all(isclose(x * (60 - x) / 100, 6) for x in CALM)
    # the string at 4.5 and at 6, by hand
    assert round(sqrt(450), 2) == 21.21 and round(2 * sqrt(450), 2) == 42.43 and round(2 / 3 * 42.43 * 4.5, 1) == 127.3
    assert round(360 - 127.3, 1) == 232.7 and round(270 - 232.7, 1) == 37.3
    assert all(garden(30 + d) == 9 - F(d * d, 100) for d in range(-30, 31)) and round(sqrt(300), 2) == 17.32 and 1080 - 720 == 360
    # the meadow
    assert whole(0, 100) / 100 == F(160, 3) and round(sqrt(F(10000, 3)), 1) == 57.7 and depth(50) == 45 and isclose(20 + (10000 / 3) / 100, 160 / 3)
    assert depth(0) < F(160, 3) < depth(100)
    # the terrace
    assert 30 * 3 + 30 * 5 == 240 and F(240, 60) == 4
    # land with two prices, and the questions
    assert F(1, 2) * 100 * 100 == 5000
    assert whole(0, 30) / 30 == 23 and round(sqrt(300), 1) == 17.3 and isclose(20 + 300 / 100, 23)
    assert F(1, 3) == F(1, 3) and round(sqrt(1 / 3), 3) == 0.577
    assert F(20 * 2 + 10 * 5, 30) == 3 and F(2 + 5, 2) == F('3.5')
    print('ok')
