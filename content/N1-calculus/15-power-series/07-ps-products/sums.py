"""The numbers of N1 15.7: products by slanted lines, a lamp that cancels another one, and the rabbits."""
from fractions import Fraction as F
from math import sqrt


def slant(a, b, n):
    """Label number n of the product: the pairs k and n - k."""
    return sum((a[k] if k < len(a) else 0) * (b[n - k] if n - k < len(b) else 0) for k in range(n + 1))


def product(a, b, count):
    return [slant(a, b, n) for n in range(count)]


def cancel(b, count):
    """The labels e with (b times e) = 1."""
    e = [F(1) / b[0]]
    for n in range(1, count):
        e.append(-sum((b[k] if k < len(b) else 0) * e[n - k] for k in range(1, n + 1)) / b[0])
    return e


ONES = [F(1)] * 40
SIGNS = [F((-1) ** n) for n in range(40)]
RABBITS = cancel([1, -1, -1], 40)
EDGE = (sqrt(5) - 1) / 2


if __name__ == '__main__':
    half = [(n + 1) * F(1, 2) ** n for n in range(40)]
    assert product(ONES, ONES, 6) == [1, 2, 3, 4, 5, 6]
    assert [float(sum(half[:n])) for n in (1, 2, 3, 4, 5, 6)] == [1, 2, 2.75, 3.25, 3.5625, 3.75] and 4 - sum(half) < F(1, 10 ** 9)
    assert product(ONES, SIGNS, 6) == [1, 0, 1, 0, 1, 0] and product(ONES, [1, -1], 6) == [1, 0, 0, 0, 0, 0]
    hn = product(ONES, [F(0)] + [F(1, n) for n in range(1, 10)], 5)
    assert hn == [0, 1, F(3, 2), F(11, 6), F(25, 12)]
    assert RABBITS[:10] == [1, 1, 2, 3, 5, 8, 13, 21, 34, 55] and all(v <= 2 ** n for n, v in enumerate(RABBITS))
    assert product(RABBITS, [1, -1, -1], 30) == [1] + [0] * 29
    assert f'{1 / .9899:.13f}' == '1.0102030508132' and f'{1 / .89:.7f}' == '1.1235955'
    assert [str(10 ** 20 // 9899)[:17]] == ['10102030508132134'], str(10 ** 20 // 9899)
    assert abs(1 - EDGE - EDGE ** 2) < 1e-15 and f'{EDGE:.3f}' == '0.618' and abs(float(RABBITS[38] / RABBITS[39]) - EDGE) < 1e-12
    line = [1 / sqrt((k + 1) * (4 - k)) for k in range(4)]
    assert [round(v, 3) for v in line] == [.5, .408, .408, .5] and f'{sum(line):.2f}' == '1.82' and min(line) >= .4
    # the lamp 1, -1/sqrt 2, 1/sqrt 3, ... at mark 1: a slanted line of its square is never smaller than 1
    for n in range(300):
        assert sum(1 / sqrt((k + 1) * (n - k + 1)) for k in range(n + 1)) >= 2 * (n + 1) / (n + 2) - 1e-12 >= 1 - 1e-9
    assert sum(F(1, 4) ** n for n in range(40)) - F(4, 3) < F(1, 10 ** 9)
    # answers
    assert product(ONES, [1, 0] * 10, 6) == [1, 1, 2, 2, 3, 3] and cancel([1, -1, 1], 8) == [1, 1, 0, -1, -1, 0, 1, 1]
    assert cancel([2, 1], 4) == [F(1, 2), F(-1, 4), F(1, 8), F(-1, 16)]
    print('ok')
