"""The numbers of tale 10.3: the price from inside and from outside, the bet, and two rows of posts put together."""
import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from meadow import equal, inside, outside, whole

PRICE = 3 * whole(0, 100) / 100


def low(posts):
    return 3 * inside(posts) / 100


def high(posts):
    return 3 * outside(posts) / 100


TABLE = {n: (low(equal(n)), high(equal(n))) for n in (10, 100, 1000)}
BETS = {F(1): 301, F(1, 100): 30001, F(1, 1000): 300001}
P, Q = equal(300), equal(301)

if __name__ == '__main__':
    assert PRICE == 160
    assert TABLE[10] == (F('145.5'), F('175.5')) and TABLE[100] == (F('158.505'), F('161.505'))
    assert TABLE[1000] == (F('159.85005'), F('160.15005'))
    for n in range(1, 80):
        assert low(equal(n)) == 160 - F(150, n) + F(50, n * n) and high(equal(n)) == 160 + F(150, n) + F(50, n * n)
        assert high(equal(n)) - low(equal(n)) == F(300, n)
    assert 160 - F(150, 10 ** 4) + F(50, 10 ** 8) == F('159.9850005') and F(300, 10 ** 4) == F('0.03')
    for named, n in BETS.items():
        assert F(300, n) < named <= F(300, n - 1)
    assert low([0, 20, 50, 80, 100]) == F('124.5') and high([0, 20, 50, 80, 100]) == F('202.5')
    # two different rows, each good on one side, and all their posts together
    assert low(P) > F('159.5') and high(P) > F('160.5') and high(Q) < F('160.5')
    assert round(float(low(P)), 4) == 159.5006 and round(float(high(P)), 4) == 160.5006
    R = sorted({*P, *Q})
    assert low(P) <= low(R) <= 160 <= high(R) <= high(Q) and high(R) - low(R) < 1 and len(R) == 601
    # the straight meadow, and the questions
    assert 3 * 20 * 100 / 100 == 60
    for n in range(1, 40):
        assert F(sum(range(n)), n * n) == F(1, 2) - F(1, 2 * n) and F(sum(range(1, n + 1)), n * n) == F(1, 2) + F(1, 2 * n)
    print('ok')
