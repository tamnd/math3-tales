"""The numbers of P1 2.5: a bowl with the chance 1/n and a board with the chance 1/n^2 on evening n. The long rows of evenings have a fixed start."""
import random
from fractions import Fraction as F
from math import exp, pi

ROWS, LAST, SEED = 12, 200, 5
SLIP = F(3, 100)


def bowl(n):
    return F(1, n)


def board(n):
    return F(1, n * n)


def quiet(chance, m, n):
    """The chance of no win on the evenings m + 1 to n, if they are independent."""
    out = F(1)
    for k in range(m + 1, n + 1):
        out *= 1 - chance(k)
    return out


def runs(chance):
    """For each of the rows the evenings with a win. The first evening is always a win."""
    rng = random.Random(SEED)
    return [[n for n in range(1, LAST + 1) if rng.random() < chance(n)] for _ in range(ROWS)]


if __name__ == '__main__':
    assert [bowl(n) for n in (1, 2, 10, 100)] == [1, F(1, 2), F(1, 10), F(1, 100)]
    assert [board(n) for n in (1, 2, 10, 100)] == [1, F(1, 4), F(1, 100), F(1, 10000)]
    # the board: what comes after evening m has together less than 1/m
    for m in (1, 10, 100):
        tail = sum(board(k) for k in range(m + 1, 1200))
        assert tail < sum(F(1, (k - 1) * k) for k in range(m + 1, 1200)) == F(1, m) - F(1, 1199) < F(1, m)
    assert round(pi**2 / 6, 3) == 1.645 and sum(1 / k**2 for k in range(1, 5000)) < pi**2 / 6 < 2
    # the bowl: no win from evening 101 to N has the chance 100/N
    assert [quiet(bowl, 100, n) for n in (200, 1000)] == [F(1, 2), F(1, 10)] and quiet(bowl, 7, 90) == F(7, 90)
    assert all(sum(bowl(k) for k in range(m + 1, 2 * m + 1)) >= F(1, 2) for m in (100, 200, 400))
    assert [round(sum(1 / k for k in range(1, n + 1)), 2) for n in (10, 100, 1000)] == [2.93, 5.19, 7.49]
    # 1 - x is never above e to the power -x
    assert all(1 - x / 100 <= exp(-x / 100) for x in range(-300, 301)) and round(exp(-.5), 3) == .607
    # the slip: a win on evening n if the number on it is below 1/n
    assert [n for n in range(1, 1000) if bowl(n) > SLIP] == list(range(1, 34))
    # the pictures
    a, b = runs(bowl), runs(board)
    assert all(r[0] == 1 for r in a + b)
    print([r[-1] for r in a], sum(map(len, a)), [r[-1] for r in b], sum(map(len, b)))
    # think about it
    assert 26**4 == 456_976
