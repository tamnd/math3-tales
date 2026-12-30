"""The numbers of tale 2.7. Heights are in metres above the bank, evenings are counted from the first flight."""
from fractions import Fraction as F
from math import isqrt, sqrt


def kite(n):
    return sqrt(n)


def tea(n):  # the kite of Oliver comes down for tea on odd evenings
    return n if n % 2 == 0 else 0


def first(high):  # the first evening on which the lamp is above a whole height
    return high ** 2 + 1


def anchor(n):
    return (-1) ** n * n


def pull(n):
    return F(n * n + 1, n + 5)


if __name__ == '__main__':
    for m in (3, 10, 100, 1000):
        assert isqrt(first(m) - 1) == m and first(m) > m * m
    assert [first(m) for m in (3, 10, 100, 1000)] == [10, 101, 10001, 1000001]
    assert 27.3 < 10001 / 365.25 < 27.5 and 2700 < 1000001 / 365.25 < 2800
    assert [(k + 1) ** 2 - k ** 2 for k in range(5)] == [1, 3, 5, 7, 9]
    assert round(kite(101) - kite(100), 2) == 0.05 and round(kite(10001) - kite(10000), 3) == 0.005
    assert [tea(n) for n in range(1, 9)] == [0, 2, 0, 4, 0, 6, 0, 8]
    assert [round(1 / kite(n), 3) for n in (1, 4, 100, 10000)] == [1, 0.5, 0.1, 0.01]
    assert [1 / F((-1) ** n, n) for n in range(1, 6)] == [-1, 2, -3, 4, -5] == [anchor(n) for n in range(1, 6)]
    # wind, factor
    assert (first(105), first(30), first(200)) == (11026, 901, 40001)
    # one neighbour from below
    assert pull(5) == F(26, 10) and all(pull(n) > F(n, 2) for n in range(5, 2000)) and pull(4) < 2
    assert [round(float(pull(n)), 1) for n in (10, 100, 1000)] == [6.7, 95.2, 995.0]
    # two kites, three differences
    assert [(n + 3) - n for n in (1, 10, 100)] == [3, 3, 3]
    assert [n * n - n for n in (1, 10, 100)] == [0, 90, 9900] and [n - n * n for n in (1, 10, 100)] == [0, -90, -9900]
    assert [n + (-1) ** n - n for n in (1, 2, 3)] == [-1, 1, -1]
    # answers
    assert all(n * n - 10 * n >= n for n in range(11, 1000))
    assert [n + 2 * (-1) ** n for n in range(1, 7)] == [-1, 4, 1, 6, 3, 8]
    print('ok')
