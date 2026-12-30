"""The numbers of tale 2.4. Places are in metres along the quay, the evenings are counted from the day of the rope."""
from fractions import Fraction as F


def mail(n):
    return 14 + F(2, n)


def second(n):
    return 26 - F(3, n)


def rope(n):
    return second(n) - mail(n)


WIDE, LONG = 2, F(3, 2)  # the tarpaulin in the end
WIDE_N, LONG_N = F(23, 10), F(17, 10)  # and today
SOUP = 12


def ratio(n):
    return F(3 * n * n + n, n * n + 5)


if __name__ == '__main__':
    assert [rope(n) for n in (1, 2, 5, 10, 100)] == [7, F(19, 2), 11, F(23, 2), F(1195, 100)]
    assert [mail(n) for n in (1, 2, 5, 10, 100)] == [16, 15, F(144, 10), F(142, 10), F(1402, 100)]
    assert [second(n) for n in (1, 2, 5, 10, 100)] == [23, F(245, 10), F(254, 10), F(257, 10), F(2597, 100)]
    half = F(5, 100)
    assert mail(40) - 14 == half and all(mail(n) - 14 < half for n in range(41, 500))
    assert 26 - second(60) == half and all(26 - second(n) < half for n in range(61, 500))
    assert 12 - rope(50) == F(1, 10) and all(12 - rope(n) < F(1, 10) for n in range(51, 500))
    # the tarpaulin: two strips
    today, end = WIDE_N * LONG_N, WIDE * LONG
    assert (today, end, today - end) == (F(391, 100), 3, F(91, 100))
    assert WIDE_N * (LONG_N - LONG) == F(46, 100) and LONG * (WIDE_N - WIDE) == F(45, 100)
    assert (WIDE_N - WIDE) * (LONG_N - LONG) == F(6, 100)
    # the soup
    assert [SOUP / F(x) for x in ('0.5', '0.4', '0.25', '0.01')] == [24, 30, 48, 1200]
    # the long formula
    assert [round(float(ratio(n)), 4) for n in (1, 10, 100, 1000)] == [0.6667, 2.9524, 3.0085, 3.001]
    print('ok')
