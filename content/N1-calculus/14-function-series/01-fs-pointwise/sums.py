"""Every number of N1 14.1 that a reader can check: the scraped models x**n and the long board x**n / (1 + x**n)."""
from fractions import Fraction as F

DAYS = (1, 5, 20, 100, 500)
PLACES = (F(1, 2), F(9, 10), F(99, 100), F(1))


def model(n, x):
    """The height in metres on day n at the place x."""
    return x**n


def cliff(n, x):
    """The height on the board of two metres."""
    return x**n / (1 + x**n)


def day(x, near):
    """The first day on which the height at x is less than near."""
    n = 1
    while model(n, x) >= near:
        n += 1
    return n


if __name__ == '__main__':
    table = [[round(float(model(n, x)), 3) for x in PLACES] for n in DAYS]
    assert table == [[.5, .9, .99, 1], [.031, .59, .951, 1], [0, .122, .818, 1], [0, 0, .366, 1], [0, 0, .007, 1]]
    assert [round(float(model(n, F(9, 10))), 2) for n in (1, 2, 3)] == [.9, .81, .73]
    # how long a half takes
    assert day(F(9, 10), F(1, 2)) == 7 and day(F(99, 100), F(1, 2)) == 69 and F(9, 10)**70 < F(1, 1024) < F(1, 1000)
    # the bet of a tenth
    assert [day(x, F(1, 10)) for x in PLACES[:3]] == [4, 22, 230] and day(F(999, 1000), F(1, 10)) == 2302
    # near the end each model is high
    assert round(float(model(100, F(9999, 10000))), 2) == .99 and round(float(model(20, F(999, 1000))), 2) == .98
    # beyond the first metre
    assert F(11, 10)**7 < 2 < F(11, 10)**8 and round(float(F(11, 10)**100)) == 13781
    rows = [[round(float(cliff(n, x)), 4) for x in (F(9, 10), F(1), F(11, 10))] for n in (1, 5, 20, 100)]
    assert rows == [[.4737, .5, .5238], [.3713, .5, .6169], [.1084, .5, .8706], [0, .5, .9999]]
    assert all(cliff(n, x) == 1 / (1 + (1 / x)**n) for n in range(1, 30) for x in (F(1, 3), F(1), F(5, 4), F(2)))
    # the questions
    assert all(0 <= F(k, 10) / n <= F(1, n) for k in range(11) for n in range(1, 40))
    assert [(-1)**n for n in (1, 2, 3, 4)] == [-1, 1, -1, 1]
    print('ok')
