"""The numbers of P1 4.7: panes with the side 1 or 3, a postman with the wind, and curves like a bowl or a hill."""
from fractions import Fraction as F
from math import sqrt

HALF = F(1, 2)
PANES = {1: HALF, 3: HALF}
WIND = {3: HALF, 6: HALF}


def mean(table, g=lambda x: x):
    return sum(g(x) * p for x, p in table.items())


def square(x):
    return x * x


def stick(x):
    """The straight line that touches the square curve at 2."""
    return 4 * x - 4


if __name__ == '__main__':
    assert mean(PANES) == 2 and square(mean(PANES)) == 4 and mean(PANES, square) == 5 and 2 * 5 == 1 + 9 == 10
    assert mean(PANES, square) - 4 == mean(PANES, lambda x: (x - 2) ** 2) == 1
    assert square(3) - square(2) == 5 and square(2) - square(1) == 3
    # the stick under the bowl, and the prices per span to the left and to the right of 2
    assert [((4 - square(2 - h)) / h, (square(2 + h) - 4) / h) for h in (F(1), HALF, F(1, 10))] == [(3, 5), (F(7, 2), F(9, 2)), (F(39, 10), F(41, 10))]
    assert all(square(F(k, 10)) - stick(F(k, 10)) == (F(k, 10) - 2) ** 2 for k in range(-50, 90))
    assert (stick(1), stick(2), stick(3)) == (0, 4, 8) and mean(PANES, stick) == 4
    # the postman
    assert mean(WIND) == F(9, 2) and 12 / mean(WIND) == F(8, 3) and F(8, 3) * 60 == 160
    assert (F(12, 3), F(12, 6)) == (4, 2) and mean(WIND, lambda v: F(12, v)) == 3
    assert all(F(12) / x - (F(24) / m - 12 * F(x) / m ** 2) == F(12) * (x - m) ** 2 / (m ** 2 * x) >= 0 for x in range(1, 20) for m in range(1, 20))
    # the hill: areas 1 and 9
    assert mean({1: HALF, 9: HALF}) == 5 and mean({1: HALF, 9: HALF}, lambda a: int(sqrt(a))) == 2 and round(sqrt(5), 2) == 2.24
    # a straight price
    assert mean(PANES, lambda x: 3 * x + 2) == 3 * 2 + 2 == 8 and (3 * 1 + 2, 3 * 3 + 2) == (5, 11)
    # the cube
    assert mean({-1: HALF, -3: HALF}) == -2 and mean({-1: HALF, -3: HALF}, lambda x: x ** 3) == -14 and (-2) ** 3 == -8
    assert mean(PANES, lambda x: x ** 3) == 14 and 2 ** 3 == 8
    assert mean({-1: HALF, 1: HALF}) == 0 and mean({-1: HALF, 1: HALF}, square) == 1
    # think about it
    four = {k: F(1, 4) for k in (1, 2, 3, 4)}
    assert mean(four) == F(5, 2) and mean(four) ** 2 == F(25, 4) and mean(four, square) == F(15, 2) and F(15, 2) - F(25, 4) == F(5, 4)
    print('ok')
