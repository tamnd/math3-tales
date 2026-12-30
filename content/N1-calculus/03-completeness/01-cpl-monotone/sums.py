"""The numbers of N1 3.1: the marks of lock one, the free space below the edge, and the square cloth."""
from fractions import Fraction as F
from itertools import accumulate
from math import sqrt

EDGE = 2
POUR = [F(1, n * n) for n in range(1, 1001)]
MARKS = list(accumulate(POUR))          # MARKS[n - 1] is the mark after bell n, in metres


def mark(n):
    return float(MARKS[n - 1])


def cloth(steps, x=F(2)):
    """The sides of the rectangles of two square metres: the next side is half of x + 2/x."""
    sides = [x]
    for _ in range(steps):
        x = (x + 2 / x) / 2
        sides.append(x)
    return sides


CLOTH = cloth(3)

if __name__ == '__main__':
    assert [f'{mark(n):.3f}' for n in (1, 2, 3, 4, 5, 6, 7, 10, 100)] == ['1.000', '1.250', '1.361', '1.424', '1.464', '1.491', '1.512', '1.550', '1.635']
    for n in range(1, 1001):
        free = EDGE - MARKS[n - 1]
        assert free >= F(1, n)                                      # the promise of Alice
        if n > 1:
            assert F(1, n - 1) - F(1, n) == F(1, (n - 1) * n) > POUR[n - 1]   # what may be used, and what is poured
            assert MARKS[n - 1] > MARKS[n - 2]
    assert [f'{float(EDGE - MARKS[n - 1]):.3f}' for n in (1, 2, 3, 4)] == ['1.000', '0.750', '0.639', '0.576']
    assert EDGE - MARKS[2] == F(3, 4) - F(1, 9) == F(23, 36) > F(1, 3) and F(1, 9) < F(1, 2) - F(1, 3) == F(1, 6)
    # Oliver on the ladder: the first bell after which a height is wet
    wet = {h: next(n for n in range(1, 1001) if MARKS[n - 1] > h) for h in (F(3, 2), F(8, 5))}
    assert wet == {F(3, 2): 7, F(8, 5): 22}
    # the cloth
    assert CLOTH == [2, F(3, 2), F(17, 12), F(577, 408)]
    for x, y in zip(CLOTH, CLOTH[1:], strict=False):
        assert y * y - 2 == ((x - 2 / x) / 2) ** 2 and 1 < y < x
        assert 1 < 2 / y < y
    assert [f'{float(x):.6f}' for x in CLOTH] == ['2.000000', '1.500000', '1.416667', '1.414216']
    assert [f'{float(2 / x):.6f}' for x in CLOTH] == ['1.000000', '1.333333', '1.411765', '1.414211']
    assert abs(sqrt(2) - 1.414214) < 1e-6
    # question 1: a_1 = 1 and the next one is the root of 2 + a
    a, roots = 1.0, []
    for _ in range(6):
        roots.append(round(a, 3))
        assert a < 2 and sqrt(2 + a) > a
        a = sqrt(2 + a)
    assert roots[:4] == [1, 1.732, 1.932, 1.983]
    # Heron: the side of 720
    x = (27 + F(720, 27)) / 2
    assert x == 26 + F(5, 6) and x * x == 720 + F(1, 36)
    print('ok')
