"""The numbers of N1 15.1: the lamp of the rope walk, the largest share, four habits at the edge, and a gentle curve."""
from fractions import Fraction as F
from math import factorial, sqrt


def total(label, x, wicks):
    """The height after so many wicks, if wick n has the label label(n)."""
    return sum((label(n) * x ** n for n in range(wicks)), F(0))


def ones(n):
    return 1


def gentle(n):
    """The labels 1, 0, -1, 0, 1, 0, -1 of the lamp that draws 1/(1 + x^2)."""
    return (1, 0, -1, 0)[n % 4]


def hidden(n):
    """A lamp that can be read at mark 2, but not at mark -2."""
    return F(6 * (-1) ** n, (n + 1) * 2 ** n)


MARKS = [F(1, 2), F(9, 10), F(1), F(11, 10), F(-1)]
SHOWN = [1, 2, 3, 6, 11, 21]
AT_TWO = [hidden(n) * 2 ** n for n in range(9)]
AT_ONE = [hidden(n) for n in range(9)]
CEILING = 20

if __name__ == '__main__':
    rows = [[f'{float(total(ones, x, k)):.2f}' for k in SHOWN] for x in MARKS]
    assert rows[0] == ['1.00', '1.50', '1.75', '1.97', '2.00', '2.00'] and rows[1] == ['1.00', '1.90', '2.71', '4.69', '6.86', '8.91']
    assert rows[2] == ['1.00', '2.00', '3.00', '6.00', '11.00', '21.00'] and rows[3] == ['1.00', '2.10', '3.31', '7.72', '18.53', '64.00']
    assert rows[4] == ['1.00', '0.00', '1.00', '0.00', '1.00', '1.00']
    assert total(ones, F(11, 10), 11) < CEILING < total(ones, F(11, 10), 12) and 1 / (1 - F(9, 10)) == 10
    assert all(abs(total(ones, x, 400) - 1 / (1 - x)) < F(1, 10 ** 15) for x in (F(1, 2), F(-1, 2), F(9, 10), F(-9, 10)))
    # the lamp with the hidden labels
    assert [str(v) for v in AT_TWO[:5]] == ['6', '-3', '2', '-3/2', '6/5'] and [str(v) for v in AT_ONE[:4]] == ['6', '-3/2', '1/2', '-3/16']
    assert max(abs(v) for v in AT_TWO) == 6 and all(abs(v) <= F(6, 2 ** n) for n, v in enumerate(AT_ONE))
    assert sum(F(6, 2 ** n) for n in range(60)) < 12 and 6 / (1 - F(9, 10)) == 60
    assert all(hidden(n) * (-2) ** n == F(6, n + 1) for n in range(30))
    # shares compared with the share before
    assert all(F(n + 1, 2 ** (n + 1)) / F(n, 2 ** n) == F(n + 1, 2 * n) for n in range(1, 40))
    assert all(abs(F(n + 1, 2 * n) - F(1, 2)) <= F(1, 2 * n) for n in range(1, 400))
    assert all(F(factorial(n), factorial(n + 1)) == F(1, n + 1) for n in range(20))
    assert 2 * .707 ** 2 < 1 < 2 * .708 ** 2 and round(1 / sqrt(2), 4) == .7071
    assert all(abs((2 ** n) ** (1 / (2 * n)) - sqrt(2)) < 1e-12 for n in range(1, 60))
    # the edge
    assert abs(float(total(lambda n: F((-1) ** (n + 1), n) if n else 0, F(1), 2000)) - .6931) < 4e-4
    assert abs(float(sum(F(1, n * n) for n in range(1, 400))) - 1.645) < 4e-3
    # the gentle curve, and the lamp above mark 2
    assert [total(gentle, F(1), k) for k in (1, 3, 5, 7)] == [1, 0, 1, 0]
    assert abs(total(gentle, F(9, 10), 400) - 1 / (1 + F(81, 100))) < F(1, 10 ** 12)
    assert 2 - 3 == -1 and 2 + 3 == 5
    # the answers
    assert F(0) == 2 - 2 and F(4) == 2 + 2
    assert all((2 + (-1) ** n) ** n in (1, 3 ** n) for n in range(12))
    print('ok')
