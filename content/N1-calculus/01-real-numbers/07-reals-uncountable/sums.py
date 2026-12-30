"""The numbers of N1 1.7: a list of fractions, the thirds that avoid a list, and the diagonal."""
from fractions import Fraction as F
from math import gcd

LIST = [F('0.2'), F('0.5'), F('0.35'), F('0.39')]
PAGE = ['27182', '35355', '14159', '50000', '57735']


def fractions(count):
    """The fractions from 0 to 1, by their denominators, each one once."""
    out, q = [F(0), F(1)], 2
    while len(out) < count:
        out += [F(p, q) for p in range(1, q) if gcd(p, q) == 1]
        q += 1
    return out[:count]


def thirds(places):
    """The boxes that avoid the places, one after the other: always the leftmost third that does."""
    a, b, rows = F(0), F(1), []
    for x in places:
        h = (b - a) / 3
        k = next(i for i in range(3) if not a + i * h <= x <= a + (i + 1) * h)
        a, b = a + k * h, a + (k + 1) * h
        rows.append((k, a, b))
    return rows


def diagonal(page):
    """The digits that differ from the diagonal of the page."""
    return ''.join('4' if line[i] == '5' else '5' for i, line in enumerate(page))


if __name__ == '__main__':
    row = fractions(16)
    assert row[:8] == [0, 1, F(1, 2), F(1, 3), F(2, 3), F(1, 4), F(3, 4), F(1, 5)] and row[15] == F(3, 7)
    r = thirds(LIST)
    assert [(k, a, b) for k, a, b in r] == [(1, F(1, 3), F(2, 3)), (0, F(1, 3), F(4, 9)), (1, F(10, 27), F(11, 27)), (0, F(10, 27), F(31, 81))]
    assert [round(float(v), 3) for v in (r[2][1], r[2][2], r[3][1], r[3][2])] == [.37, .407, .37, .383]
    assert thirds([*LIST, F('0.38')])[4] == (0, F(90, 243), F(91, 243)) and F('0.38') > F(92, 243)
    # a second page that begins with a place of the last box
    second = thirds([F('0.375'), *LIST])
    assert all(not a <= x <= b for x, (_, a, b) in zip([F('0.375'), *LIST], second, strict=True))
    # 0.5 lies in both halves, but not in all three thirds, and 1/3 lies in two of them
    assert sum(F(i, 3) <= F(1, 3) <= F(i + 1, 3) for i in range(3)) == 2
    assert diagonal(PAGE) == '54554'
    roots = (2.718281828 / 10, 2 ** .5 / 4, 3.14159265 - 3, .5, 3 ** -.5)
    assert [f'{int(v * 10 ** 5):05d}' for v in roots] == PAGE
    # the roots by the sum of their three numbers: for each sum there are finitely many, and the first is the root of 1
    by_sum = [[(n, p, q) for n in range(1, k) for p in range(1, k) for q in range(1, k) if n + p + q == k] for k in range(3, 9)]
    assert by_sum[0] == [(1, 1, 1)] and [len(r) for r in by_sum] == [1, 3, 6, 10, 15, 21]
    print('ok')
