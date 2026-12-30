"""The numbers of N1 5.4: a wheel, a pond and a mill, and the hand that must be careful enough."""
from fractions import Fraction as F
from math import sqrt


def pond(x):
    """The height of the pond in centimetres when the wheel stands at x notches."""
    return 10 * sqrt(x)


def notch(y):
    """The notch that gives the height y."""
    return F(y) ** 2 / 100


def mill(y):
    """The turns of the mill in a minute when the pond stands at y centimetres."""
    return y * y / 80


def hand(a, e):
    """The window that the rule of the tale names at the notch a for the closeness e."""
    return e * sqrt(a) / 10 if a else (e / 10) ** 2


def near(a, d, n=2000):
    return [a + s * d * k / n for k in range(n) for s in (-1, 1) if a + s * d * k / n >= 0]


if __name__ == '__main__':
    assert [pond(x) for x in (0, 1, 4, 16, 25, 100)] == [0, 10, 20, 40, 50, 100]
    assert round(pond(16.1), 2) == 40.12
    # Around 16 for one centimetre and for a millimetre.
    assert [notch(39), notch(41)] == [F('15.21'), F('16.81')] and [notch(F('39.9')), notch(F('40.1'))] == [F('15.9201'), F('16.0801')]
    # The rule of the hand works at each place.
    assert [round(hand(a, 1), 4) for a in (0, 1, 16, 100)] == [.01, .1, .4, 1]
    for a in (0, .01, .5, 1, 4, 16, 77, 100):
        for e in (.01, .1, 1, 3):
            assert all(abs(pond(x) - pond(a)) < e for x in near(a, min(hand(a, e), 1e9)))
    # The same hand of 0.4 is too rough near the bottom.
    assert round(pond(1.4) - pond(1), 1) == 1.8 and round(pond(.4), 1) == 6.3
    assert [notch(9), notch(11), notch(99), notch(101), notch(1)] == [F('0.81'), F('1.21'), F('98.01'), F('102.01'), F('0.01')]
    assert pond(.25) == 5
    # The chain from the wheel to the mill.
    assert mill(40) == 20 and round(sqrt(19 * 80), 2) == 38.99 and round(sqrt(21 * 80), 2) == 40.99
    assert mill(39.1) > 19 and mill(40.9) < 21 and [notch(F('39.1')), notch(F('40.9'))] == [F('15.2881'), F('16.7281')]
    assert [round(mill(y), 1) for y in (39.1, 40.9)] == [19.1, 20.9] and [round(pond(x), 1) for x in (15.3, 16.7)] == [39.1, 40.9]
    assert all(abs(pond(x) - 40) < .9 and abs(mill(pond(x)) - 20) < 1 for x in near(16, .7))
    assert all(abs(mill(pond(x)) - 1.25 * x) < 1e-9 for x in near(16, 16)) and 1.25 * .8 == 1
    # The margin of the duck.
    assert all(pond(x) < 41 for x in near(16, .4)) and notch(F('40.5')) == F('16.4025')
    # A wheel that clicks: within half a notch of 16 there is only 16.
    assert [k for k in range(100) if abs(k - 16) < .5] == [16]
    # The root of 2 with two digits.
    assert round(10 * 1.41, 1) == 14.1 and round(pond(2), 2) == 14.14
    print('N1 5.4: all numbers are right')
