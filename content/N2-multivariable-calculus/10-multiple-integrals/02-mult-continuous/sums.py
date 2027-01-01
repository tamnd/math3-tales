"""The numbers of tale 10.2: the snow of the height e^(x+y) decimetres on a floor of 1 by 1 metre, and the steps of the heap 1/x."""
from fractions import Fraction as F
from math import e, exp

LITRES = 100  # one square metre of snow that is one decimetre deep
CUPS = (10, 1, .2, .05, .002)
TRUE = (e - 1)**2


def snow(x, y):
    return exp(x + y)


def rods(n, where):
    """The sum of height times area. where = 0 is the south-west corner of each field, 1/2 its middle and 1 its north-east corner."""
    return (sum(exp((i + where) / n) for i in range(n)) / n)**2


def promise(n):
    """The gap that Alice can promise, in litres: the height changes by at most 7.4 * 2/n in one field."""
    return 7.4 * 2 / n * LITRES


def step(x):
    """To the left of x, within this step, the height 1/x changes by at most 1."""
    return x * x / (1 + x)


def gap(n):
    return LITRES * (rods(n, 1) - rods(n, 0))


if __name__ == '__main__':
    assert e**2 < 7.4 and round(e, 2) == 2.72 and round(e**2, 2) == 7.39
    assert round(7.4 * 2, 1) == 14.8 and round(promise(150), 1) == 9.9 and round(promise(1500), 2) == .99 and round(promise(7500), 3) == .197
    assert round(promise(100), 1) == 14.8 and promise(100) > 10 > promise(150) and promise(1500) < 1 and promise(7500) < .2
    assert round(gap(150), 1) == 3.9 and round(gap(1500), 2) == .39
    # the long way for the gap: all fields one by one
    n = 30
    long = sum(snow((i + 1) / n, (j + 1) / n) - snow(i / n, j / n) for i in range(n) for j in range(n)) / n**2
    assert abs(LITRES * long - gap(n)) < 1e-9 and LITRES * long < promise(n)
    # the heap 1/x: one step to the left changes the height by exactly 1
    table = {F(1): F(1, 2), F(1, 2): F(1, 6), F(1, 4): F(1, 20), F(1, 8): F(1, 72), F(1, 100): F(1, 10100)}
    for x, s in table.items():
        assert step(x) == s and 1 / (x - s) - 1 / x == 1
    # four rods
    assert [round(exp(v), 2) for v in (.5, 1, 1.5)] == [1.65, 2.72, 4.48]
    assert round(rods(2, .5), 3) == 2.892 == round((exp(.5) + 2 * e + exp(1.5)) / 4, 3)
    assert round((1.65 + 2 * 2.72 + 4.48) / 4, 2) == 2.89
    assert round(TRUE, 3) == 2.952 and round(TRUE - rods(2, .5), 2) == .06
    rows = {n: [round(rods(n, w), 3) for w in (0, .5, 1)] for n in (2, 10, 100)}
    assert rows == {2: [1.754, 2.892, 4.768], 10: [2.669, 2.95, 3.26], 100: [2.923, 2.952, 2.982]}, rows
    assert round(LITRES * (rods(10, 1) - rods(10, 0))) == 59 and round(LITRES * (rods(100, 1) - rods(100, 0)), 1) == 5.9
    # the true value, in a second way: a net of 1000 by 1000 middles
    assert abs(rods(1000, .5) - TRUE) < 1e-6
    # question 2: x + 2y on 1 by 1 with strips of 1/n: in one field the height changes by 3/n
    assert min(n for n in range(1, 200) if 3 / n < .05) == 61
    print('ok')
