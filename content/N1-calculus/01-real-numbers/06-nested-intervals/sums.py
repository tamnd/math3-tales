"""The numbers of N1 1.6: boxes in boxes, open boxes, and decimals as boxes."""
from fractions import Fraction as F
from math import isqrt

ROOT = 2 ** .5


def boxes(k):
    """The first k boxes of the parcel, by halving around the square root of 2."""
    a, b, rows = F(1), F(2), []
    for _ in range(k):
        rows.append((a, b))
        m = (a + b) / 2
        a, b = (m, b) if m * m < 2 else (a, m)
    return rows


def lost(x):
    """The number of the first box (0, 1/n) that does not hold x."""
    n = 1
    while 0 < x < F(1, n):
        n += 1
    return n


def cut(k):
    """The square root of 2, cut off after k decimals."""
    return F(isqrt(2 * 10 ** (2 * k)), 10 ** k)


def digits(p, q, k):
    out, r = [], p % q
    for _ in range(k):
        r *= 10
        out.append(r // q)
        r %= q
    return out


if __name__ == '__main__':
    row = boxes(12)
    assert [(float(a), float(b)) for a, b in row[:5]] == [(1, 2), (1, 1.5), (1.25, 1.5), (1.375, 1.5), (1.375, 1.4375)]
    assert all(a < d for a, _ in row for _, d in row)
    assert row[4][1] - row[4][0] == F(1, 16) and row[10][1] - row[10][0] == F(1, 1024) < F(1, 1000) < row[9][1] - row[9][0]
    assert lost(F(1, 10)) == 10 and lost(F(1, 100)) == 100 and lost(F(3, 1000)) == 334 and lost(F(0)) == 1
    assert [cut(k) for k in range(5)] == [1, F('1.4'), F('1.41'), F('1.414'), F('1.4142')]
    for k in range(9):
        assert cut(k) ** 2 < 2 < (cut(k) + F(1, 10 ** k)) ** 2
        assert cut(k) <= cut(k + 1) and cut(k + 1) + F(1, 10 ** (k + 1)) <= cut(k) + F(1, 10 ** k)
        assert 1 - F(10 ** k - 1, 10 ** k) == F(1, 10 ** k)
    assert digits(1, 7, 12) == [1, 4, 2, 8, 5, 7] * 2 and digits(2, 3, 4) == [6] * 4
    print('ok')
