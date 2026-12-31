"""The numbers of N1 15.3: the slopes and the areas of the first lamp, wick by wick."""
from fractions import Fraction as F
from math import comb, log


def slope(x, wicks):
    """The slopes of the wicks 1 to wicks - 1 at mark x, added."""
    return sum(n * F(x) ** (n - 1) for n in range(1, wicks))


def area(x, wicks):
    """The areas of the wicks 0 to wicks - 1 from mark 0 to mark x, added."""
    return sum(F(x) ** (n + 1) / (n + 1) for n in range(wicks))


HALF = F(1, 2)
SLOPES = [n * HALF ** (n - 1) if n else F(0) for n in range(6)]
AREAS = [HALF ** (n + 1) / (n + 1) for n in range(6)]

if __name__ == '__main__':
    assert SLOPES == [0, 1, 1, F(3, 4), F(1, 2), F(5, 16)]
    assert [slope(HALF, k) for k in range(1, 7)] == [0, 1, 2, F(11, 4), F(13, 4), F(57, 16)]
    assert round(float(slope(HALF, 11)), 2) == 3.98 and round(float(slope(HALF, 21)), 4) == 4
    assert 1 / (1 - HALF) ** 2 == 4
    for x in (F(-7, 10), F(1, 3), F(3, 5)):
        assert abs(slope(x, 200) - 1 / (1 - x) ** 2) < F(1, 10 ** 12)
    # the lath: from mark 0 on the floor through the height 2 at mark 1/2, and always below the curve
    assert all(4 * F(k, 100) <= 1 / (1 - F(k, 100)) for k in range(100)) and 4 * HALF == 2
    assert AREAS == [F(1, 2), F(1, 8), F(1, 24), F(1, 64), F(1, 160), F(1, 384)]
    assert [f'{float(area(HALF, k)):.4f}' for k in range(1, 7)] == ['0.5000', '0.6250', '0.6667', '0.6823', '0.6885', '0.6911']
    # the thin strip: 11 wicks, a hair high, half a mark long
    assert F(1, 1024) * HALF < F(1, 2000)
    ten = area(HALF, 10)
    assert f'{float(ten):.6f}' == '0.693065' and f'{log(2):.6f}' == '0.693147' and log(2) - float(ten) < 1 / (11 * 1024) < 9e-5
    twenty = area(HALF, 20)
    assert 0 < log(2) - float(twenty) < F(1, 21 * 2 ** 20) < 5e-8
    # Newton's number in the letter
    assert abs(0.6931471805597 - log(2)) < 3e-13 and f'{log(2):.13f}' == '0.6931471805599'
    # n q^n: the factor from one share to the next, q = 9/10
    q = F(9, 10)
    assert all((q * (n + 1) / n < 1) == (n > 9) for n in range(1, 50)) and q * F(20, 19) < F(95, 100)
    assert [f'{n * .9 ** n:.2f}' for n in (1, 5, 10, 20, 50)] == ['0.90', '2.95', '3.49', '2.43', '0.26'] and f'{100 * .9 ** 100:.3f}' == '0.003'
    # wave n: height at most 1/n, slope at mark 0 is 1
    # labels from slopes at 0: 2/(1-x)^3 has the labels (n+1)(n+2)
    x = F(1, 5)
    assert abs(sum((n + 1) * (n + 2) * x ** n for n in range(60)) - 2 / (1 - x) ** 3) < F(1, 10 ** 30)
    assert [comb(n + 2, 2) * 2 for n in range(4)] == [2, 6, 12, 20]
    # answers
    assert slope(F(1, 3), 200) - F(9, 4) < F(1, 10 ** 30) and 1 / (1 - F(1, 3)) ** 2 == F(9, 4)
    assert abs(sum(F(n, 2 ** n) for n in range(100)) - 2) < F(1, 10 ** 20)
    print('ok')
