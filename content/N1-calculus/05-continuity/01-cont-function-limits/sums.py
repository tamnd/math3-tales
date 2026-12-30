"""The numbers of N1 5.1: the sheet of Monday, the bet, the gate of Friday, the flood and the stone."""
from fractions import Fraction as F
from math import sqrt

BLOT, STEP = 318, 300
BETS = [(F(5), F(1)), (F(1), F(1, 5)), (F(1, 10), F(1, 50))]  # the closeness and the answer


def monday(t):
    """Height in centimetres, t hours after noon, for each t that is not 0."""
    return 240 + 4 * t + t * t


def window(eps):
    return min(F(1), F(eps) / 5)


def friday(t):
    return 230 if t < 0 else 238


def flood(t):
    """Height in centimetres, t days after the high water."""
    return 200 + F(90) / (t + 1)


def stone(t):
    """Mean speed in metres per second between second 1 and second t, for a stone that has fallen 5t^2 metres."""
    return (5 * t * t - 5) / (t - 1)


def inside(delta, n=400):
    """Many times in the window of noon, on both sides, and never noon itself."""
    return [s * delta * F(k, n) for k in range(1, n) for s in (-1, 1)]


if __name__ == '__main__':
    assert [float(monday(F(t))) for t in ('-1', '-0.5', '-0.1', '-0.01')] == [237, 238.25, 239.61, 239.9601]
    assert [float(monday(F(t))) for t in ('1', '0.5', '0.1', '0.01')] == [245, 242.25, 240.41, 240.0401]
    assert 40 * 365 + 10 == 14610 and BLOT - STEP == 18
    # The rule eps/5 wins, and the ends of the windows are the numbers of the table.
    for eps, d in BETS:
        assert window(eps) == d
    for eps in (F(20), F(5), F(2), F(1), F(1, 3), F(1, 10), F(1, 1000)):
        assert all(abs(monday(t) - 240) < eps for t in inside(window(eps)))
        assert all(abs(monday(t) - 240) <= 5 * abs(t) and 3 < 4 + t < 5 for t in inside(window(eps)))
    assert [(float(monday(-d)), float(monday(d))) for _, d in BETS] == [(237, 245), (239.24, 240.84), (239.9204, 240.0804)]
    assert F(1, 5) * 60 == 12 and F(1, 50) * 3600 == 72
    # The wrong order: the window of 12 minutes loses against 0.1.
    assert monday(F(1, 10)) - 240 > F(1, 10)
    # Friday: no number is nearer than 4 to both heights.
    assert not any(abs(F(n, 100) - 230) < 4 and abs(F(n, 100) - 238) < 4 for n in range(22000, 25000))
    assert all(abs(friday(t) - 234) < 10 for t in inside(F(1)))
    # The flood.
    assert [flood(t) for t in (0, 2, 8, 89)] == [290, 230, 210, 201]
    for eps in (F(10), F(1), F(1, 7)):
        m = 90 / eps - 1
        assert all(0 < flood(m + F(k, 9)) - 200 < eps for k in range(1, 500))
    assert flood(8) - 200 == 10 and 90 / F(10) - 1 == 8
    # The candle: twice as near is four times as bright.
    assert 1 / F(1, 2) ** 2 == 4 and 1 / F(1, 10) ** 2 == 100
    assert all(1 / (0.999 / sqrt(k)) ** 2 > k for k in (1, 100, 10000, 12345))
    # The stone.
    assert [float(stone(F(t))) for t in ('0.9', '0.99', '1.01', '1.1')] == [9.5, 9.95, 10.05, 10.5]
    assert all(stone(1 + t) == 5 * (2 + t) and abs(stone(1 + t) - 10) == 5 * abs(t) for t in inside(F(1)))
    # Think about it: the closeness 2, and a value at noon that is written by hand.
    assert window(F(2)) == F(2, 5) and F(2, 5) * 60 == 24
