"""The numbers of tale 10.1: boards inside and sheets outside a meadow with one crooked side, and the one number between them all."""
import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from meadow import depth, equal, inside, outside, whole

FOUR, TEN = equal(4), equal(10)
AREA = whole(0, 100)
ROWS = {n: (inside(equal(n)), outside(equal(n))) for n in (4, 10, 100, 1000)}
SKINS = [(3 * (k - 1) ** 2, k ** 3 - (k - 1) ** 3, 3 * k ** 2) for k in range(1, 5)]


def price(area):
    return 3 * F(area) / 100


if __name__ == '__main__':
    assert [depth(x) for x in FOUR] == [20, F('26.25'), 45, F('76.25'), 120]
    assert ROWS[4] == (F('4187.5'), F('6687.5')) and ROWS[10] == (4850, 5850)
    assert ROWS[100] == (F('5283.5'), F('5383.5')) and ROWS[1000] == (F('5328.335'), F('5338.335'))
    assert sum(ROWS[4]) / 2 == F('5437.5') and sum(ROWS[10]) / 2 == 5350 and sum(ROWS[100]) / 2 == F('5333.5')
    assert price(ROWS[4][0]) == F('125.625') and price(ROWS[4][1]) == F('200.625')
    for n in range(1, 60):
        low, high = inside(equal(n)), outside(equal(n))
        assert high - low == F(10000, n) and low < AREA < high
        # the corner without the strip of 20 metres, as a share of the square of 100 by 100
        share = F(sum(k * k for k in range(n)), n ** 3), F(sum(k * k for k in range(1, n + 1)), n ** 3)
        assert low == 2000 + 10000 * share[0] and high == 2000 + 10000 * share[1]
        assert share[0] == F(1, 3) - F(1, 2 * n) + F(1, 6 * n * n) and share[1] - share[0] == F(1, n)
        assert all(3 * (k - 1) ** 2 <= k ** 3 - (k - 1) ** 3 <= 3 * k ** 2 for k in range(1, n + 1))
        assert sum(k ** 3 - (k - 1) ** 3 for k in range(1, n + 1)) == n ** 3
    assert SKINS == [(0, 1, 3), (3, 7, 12), (12, 19, 27), (27, 37, 48)]
    assert [sum(c) for c in zip(*SKINS, strict=True)] == [42, 64, 90]
    assert AREA == F(16000, 3) and price(AREA) == 160
    assert F(10000, 20001) < F(1, 2) and 10000 * F(1, 3) + 2000 == AREA
    assert sum(ROWS[1000]) / 2 - AREA == F(1, 600)
    print('ok')
