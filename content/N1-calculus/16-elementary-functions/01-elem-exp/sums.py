"""Every number of N1 16.1 that a reader can check: the pipes behind the first tap, their sums and the table of products."""
from fractions import Fraction as F
from math import comb, exp, factorial, sqrt

MINUTES = (0, 1, 2, 3, 5, 10)


def pipe(n, x):
    """What pipe n brings until minute x: x^n / n!, as an exact fraction if x is one."""
    return F(x)**n / factorial(n)


def sums(x, last):
    """The partial sums up to pipe 0, 1, ..., last."""
    out, total = [], F(0)
    for n in range(last + 1):
        total += pipe(n, x)
        out.append(total)
    return out


THREE = [float(pipe(n, 3)) for n in range(7)]
FOUR = [float(s) for s in sums(-4, 16)]

if __name__ == '__main__':
    assert [round(exp(x), 2) for x in MINUTES[:5]] == [1, 2.72, 7.39, 20.09, 148.41] and round(exp(10)) == 22026
    assert round(exp(9)) == 8103 and round(exp(8)) == 2981
    assert 485e6 < exp(20) < 486e6
    # the pipes at minutes 1 and 3
    one = [round(float(pipe(n, 1)), 4) for n in range(7)]
    assert one == [1, 1, .5, .1667, .0417, .0083, .0014] and round(exp(1) - float(sums(1, 6)[-1]), 4) == .0002
    print('minute 3', THREE, 'rest', exp(3) - sum(THREE))
    assert THREE == [1, 3, 4.5, 4.5, 3.375, 2.025, 1.0125] and round(exp(3) - sum(THREE), 3) == .673
    assert round(exp(3) - sum(THREE[:6]), 3) == 1.686 < 2.025
    assert all(pipe(n + 1, 3) <= pipe(n, 3) / 2 for n in range(5, 60)) and all(pipe(n + 1, 100) <= pipe(n, 100) / 2 for n in range(199, 400))
    assert abs(float(sums(1, 20)[-1]) - exp(1)) < 1e-14 and [round(float(s), 4) for s in sums(1, 6)] == [1, 2, 2.5, 2.6667, 2.7083, 2.7167, 2.7181]
    # adding minutes is multiplying litres: the diagonals of the table of products
    assert round(exp(2) * exp(1), 3) == 20.086 == round(exp(3), 3) and round(exp(2), 3) == 7.389 and round(exp(1), 3) == 2.718
    for n in range(8):
        diagonal = sum(pipe(k, 2) * pipe(n - k, 1) for k in range(n + 1))
        assert diagonal == pipe(n, 3) and all(factorial(n) // (factorial(k) * factorial(n - k)) == comb(n, k) for k in range(n + 1))
    assert [pipe(k, 2) * pipe(2 - k, 1) for k in (2, 1, 0)] == [2, 2, F(1, 2)]
    # before minute 0
    print('minute -4', [round(s, 2) for s in FOUR])
    assert [round(s, 2) for s in FOUR[:7]] == [1, -3, 5, -5.67, 5, -3.53, 2.16] and round(exp(-4), 3) == .018 and round(exp(4), 1) == 54.6
    assert round(exp(-1), 3) == .368 and abs(FOUR[16] - exp(-4)) < .001
    # e
    assert round((1 + 1 / 1000)**1000, 4) == 2.7169 and round(sqrt(exp(1)), 4) == 1.6487 == round(exp(.5), 4)
    # the questions
    assert round(exp(-2), 3) == .135 and round(exp(2.5), 2) == 12.18
