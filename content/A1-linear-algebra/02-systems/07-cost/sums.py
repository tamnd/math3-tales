"""The numbers of A1 2.7: how many steps elimination takes, and what three digits can spoil."""
from decimal import Context, Decimal, localcontext
from fractions import Fraction as F
from math import floor, log10

MINUTE = 10  # steps in one minute
SPARSE = 5


def first(n):
    """The steps of the elimination, right side included: with k rows left, k - 1 rows get 1 + 2(k - 1) + 2 steps."""
    return sum((k - 1) * (2 * k + 1) for k in range(2, n + 1))


def back(n):
    return n * n


def total(n):
    return (n - 1) * n * (4 * n + 7) // 6 + n * n


def again(n):
    """The steps for one more right side, when the multipliers are kept."""
    return n * (n - 1) + n * n


def street(n):
    """The steps when each unknown meets only its two neighbours."""
    return 5 * (n - 1) + 3 * (n - 1) + 1


def fill(n, hub_first):
    """The places that are not 0 in a star of n unknowns, before and after the elimination."""
    hub = 0 if hub_first else n - 1
    m = [[i == j or hub in (i, j) for j in range(n)] for i in range(n)]
    before = sum(map(sum, m))
    for k in range(n):
        for i in range(k + 1, n):
            if m[i][k]:
                for j in range(k + 1, n):
                    m[i][j] = m[i][j] or m[k][j]
    return before, sum(map(sum, m)), m


def three(x):
    """x with three digits."""
    x = F(x)
    if not x:
        return x
    place = 2 - floor(log10(abs(x)))
    return F(round(x * F(10) ** place)) / F(10) ** place


def pencil(rows):
    """Two equations, solved with three digits. rows = [[a, b, e], [c, d, f]]"""
    (a, b, e), (c, d, f) = [[F(str(v)) for v in r] for r in rows]
    m = three(c / a)
    y = three(three(f - three(m * e)) / three(d - three(m * b)))
    return three(three(e - three(b * y)) / a), y


if __name__ == '__main__':
    assert all(total(n) == first(n) + back(n) for n in range(2, 60))
    assert (total(2), total(3), total(10), total(20)) == (9, 28, 805, 5910)
    assert (first(10), back(10), first(20), back(20)) == (705, 100, 5510, 400)
    assert (total(40), total(100), total(1000)) == (45020, 681550, 668165500)
    assert total(10) / MINUTE == 80.5 and total(20) / MINUTE == 591 == 9 * 60 + 51
    assert 7.3 < total(20) / total(10) < 7.4 and 7.6 < total(40) / total(20) < 7.7 and 7.99 < total(2000) / total(1000) < 8
    # the tower: squares with sides n - 1, n - 2, ..., 1, and a third of the cube
    assert [k * k for k in range(9, 0, -1)] == [81, 64, 49, 36, 25, 16, 9, 4, 1] and sum(k * k for k in range(10)) == 285
    assert abs(3 * sum(k * k for k in range(1000)) / 1000**3 - 1) < .002
    # the first unknown of Alice, and the double time
    assert 19 * 41 == 779 and 2 * 805 == 1610 < 779 + 702 + 629
    assert 20 * 19 / MINUTE == 38 and 80.5 + 38 < 161
    # a second pile, and a street
    assert again(20) == 780 and again(20) / MINUTE == 78
    assert first(20) - 380 == 5130 and 5130 + 380 + 400 == 5910 and 190 * 2 == 380
    assert street(100000) == 799993
    days = total(100000) / 1e9 / 86400
    assert 7.7 < days < 7.8
    # the star
    assert fill(6, True)[:2] == (16, 36) and fill(6, False)[:2] == (16, 16)
    # three digits
    assert pencil([[.0001, 1, 1], [1, 1, 2]]) == (0, 1) and pencil([[1, 1, 2], [.0001, 1, 1]]) == (1, 1)
    x = F(10000, 9999)
    assert x / 10000 + (2 - x) == 1 and abs(x - 1) < F(2, 10000)
    with localcontext(Context(prec=5)):
        assert +(Decimal(10000) / Decimal(9999)) == Decimal('1.0001')
    # nearly the same line
    assert 1 + F('1.01') == F('2.01') and 0 + F('1.01') * 2 == F('2.02')
    # think about it
    assert 8 * 2 == 16 and pencil([[.001, 1, 2], [1, 1, 3]]) == (0, 2)
    assert back(100) == 10000 and again(100) == 19900
    print('ok')
