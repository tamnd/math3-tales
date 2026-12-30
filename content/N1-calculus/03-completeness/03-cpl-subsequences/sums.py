"""The numbers of N1 3.3: the landings of a gull, lines that are kept, a wall that is halved, lookouts."""
from fractions import Fraction as F
from math import isqrt


def first(n):
    """The gull with a rule: left at odd bells, right at even bells."""
    return (-1) ** n * (F(1, 2) + F(1, n))


def wide(n):
    """A gull who goes a little further each time, so that nobody is a lookout."""
    return (-1) ** n * (F(3, 2) - F(1, n))


def wild(n):
    """The gull of the second day, for the picture: a place on the wall that looks as if there were no rule."""
    r = n * 7919 + isqrt(3 * n * n * 10 ** 8)
    return F((r * r + 101 * r) % 9973, 9973) * 4 - 2


# the wall and its pieces in the first list, each the left half if both halves would do
PIECES = [(F(-2), F(2)), (F(-2), F(0)), (F(-1), F(0)), (F(-1), F(-1, 2)), (F(-3, 4), F(-1, 2)), (F(-5, 8), F(-1, 2))]
CHOSEN = [1, 3, 5, 7, 9]


def lookouts(row):
    """The bells of a finite list after which nobody lands further to the right."""
    return [n for n, v in enumerate(row, 1) if all(v >= w for w in row[n:])]


if __name__ == '__main__':
    assert [first(n) for n in range(1, 7)] == [F(-3, 2), 1, F(-5, 6), F(3, 4), F(-7, 10), F(2, 3)]
    assert [f'{float(first(n)):.3f}' for n in (7, 8, 9, 10)] == ['-0.643', '0.625', '-0.611', '0.600']
    assert all(-2 <= first(n) <= 2 for n in range(1, 500))
    # the lines that are kept: line k has the bell 2k - 1, which is at least k
    for k in range(1, 300):
        assert 2 * k - 1 >= k and abs(first(2 * k - 1) + F(1, 2)) == F(1, 2 * k - 1)
        assert abs(first(2 * k) - F(1, 2)) == F(1, 2 * k)
    assert abs(first(101) + F(1, 2)) < F(1, 100)
    # halving in the first list
    for k, (a, b) in enumerate(PIECES):
        assert b - a == F(4, 2 ** k)
        if k:
            c, d = PIECES[k - 1]
            assert (a, b) in ((c, (c + d) / 2), ((c + d) / 2, d))
            assert a <= first(CHOSEN[k - 1]) <= b
        assert a <= F(-1, 2) <= b and all(a <= first(n) <= b for n in range(2 ** (k + 1) + 1, 400, 2))
    assert F(4, 2 ** 10) == F(1, 256) and 3.9 < 4000 / 1024 < 3.91
    # the lookouts of the first list are the even bells; a gull who goes further each time has none
    row = [first(n) for n in range(1, 401)]
    assert lookouts(row)[:60] == list(range(2, 121, 2)) and first(2) > first(4) > first(6)
    assert all(wide(n + 2) > wide(n) for n in range(2, 300, 2)) and all(wide(n) < 0 for n in range(1, 300, 2))
    assert all(-2 <= wild(n) <= 2 for n in range(1, 400))
    assert [f'{float(first(n)):.3f}' for n in (2, 4, 6, 8)] == ['1.000', '0.750', '0.667', '0.625'] and all(abs(first(n)) > F(1, 2) for n in range(1, 500))
    assert [f'{float(wide(n)):.3f}' for n in range(1, 7)] == ['-0.500', '1.000', '-1.167', '1.250', '-1.300', '1.333']
    assert all(any(wide(m) > wide(n) for m in range(n + 1, n + 3)) for n in range(1, 300))      # nobody is a lookout
    # the questions: 1, 2, 1/3, 4, 1/5 ...; the place of the bells 6k in cos(n pi / 3)
    odd = [F(1, n) for n in range(1, 40, 2)]
    assert odd == sorted(odd, reverse=True)
    print('ok')
