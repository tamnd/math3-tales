"""The numbers of N1 3.5: a lock that swings for ever, the highest and the lowest that is still to come."""
from fractions import Fraction as F
from itertools import accumulate
from math import log


def mark(n):
    """Lock eleven: low at odd bells, high at even bells, measured from the painted line."""
    return (-1) ** n * (1 + F(1, n))


def high(n):
    """The highest mark that comes from bell n on."""
    return 1 + F(1, n + n % 2)


def low(n):
    """The lowest mark that comes from bell n on."""
    return -1 - F(1, n + 1 - n % 2)


def wet(shelf, last=10 ** 4):
    """How often the water gets above the shelf up to a late bell."""
    return sum(mark(n) > shelf for n in range(1, last + 1))


if __name__ == '__main__':
    assert [f'{float(mark(n)):.3f}' for n in range(1, 9)] == ['-2.000', '1.500', '-1.333', '1.250', '-1.200', '1.167', '-1.143', '1.125']
    row = [mark(n) for n in range(1, 2001)]
    for n in range(1, 200):
        assert high(n) == max(row[n - 1:]) and low(n) == min(row[n - 1:])
        assert high(n + 1) <= high(n) and low(n + 1) >= low(n) and low(n) <= mark(n) <= high(n)
        assert abs(high(n) - 1) <= F(1, n) and abs(low(n) + 1) <= F(1, n)
    assert [f'{float(high(n)):.3f}' for n in range(1, 7)] == ['1.500', '1.500', '1.250', '1.250', '1.167', '1.167']
    assert [f'{float(low(n)):.3f}' for n in range(1, 7)] == ['-2.000', '-1.333', '-1.333', '-1.200', '-1.200', '-1.143']
    # how often a shelf gets wet
    assert [wet(F(s, 100)) for s in (150, 130, 120, 110, 105)] == [0, 1, 2, 4, 9]
    assert wet(1) == 5000 and wet(F(9, 10)) == 5000 and mark(1000) - 1 == F(1, 1000)
    assert mark(10) == F(11, 10) and all(mark(n) < F(11, 10) for n in range(11, 3000))
    assert [n for n in range(1, 3000) if mark(n) > F(11, 10)] == [2, 4, 6, 8] and mark(100) == F(101, 100) == high(99)
    assert .01 < float(-F(11, 10) - mark(9)) < .012 and all(mark(n) > F(-11, 10) for n in range(10, 3000))
    # Oliver at bell 6
    jump = [F(3) if n == 6 else mark(n) for n in range(1, 2001)]
    assert all(max(jump[n - 1:]) == 3 for n in range(1, 7)) and all(max(jump[n - 1:]) == high(n) for n in range(7, 200))
    # lock eight: both lines go to one place
    swing = list(accumulate(F((-1) ** (n + 1), n) for n in range(1, 301)))
    tops, floors = [float(max(swing[n:])) for n in range(200)], [float(min(swing[n:])) for n in range(200)]
    assert tops[0] == 1 and floors[0] == .5 and tops[199] - floors[199] < .0051 and floors[199] < log(2) < tops[199]
    # the questions
    first = [(-1) ** n + F(1, n) for n in range(1, 3000)]
    assert abs(max(first[1000:]) - 1) < F(1, 900) and abs(min(first[1000:]) + 1) < F(1, 900) and min(first) > -1 and max(first) == F(3, 2)
    second = [1 + F((-1) ** n, n) for n in range(1, 3000)]
    assert max(second) == F(3, 2) and second[0] == 0 and abs(max(second[1000:]) - 1) < F(1, 900)
    print('ok')
