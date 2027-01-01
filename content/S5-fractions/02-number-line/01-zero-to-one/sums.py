"""Each number of S5 2.1."""
from fractions import Fraction as F

CAKE, NAILS, STRIP = 60, 5, 24

if __name__ == '__main__':
    assert CAKE * NAILS == 300 and F(NAILS, 2) * CAKE == 150 and 2 < F(NAILS, 2) < 3    # the blue candle
    assert F(1, 2) * CAKE == 30 and F(1, 3) * CAKE == 20 and F(2, 3) * CAKE == 40
    assert F(5, 2) == 2 + F(1, 2)                                                   # two cakes, and a half one behind them
    assert F(7, 2) != F(5, 2)                                                       # the longer counter has another middle
    assert 0 < F(1, 4) < F(1, 3) < F(1, 2) < 1 and F(0, 2) == 0 and F(2, 2) == 1
    assert [STRIP * F(1, n) for n in (4, 3, 2)] == [6, 8, 12] and 1 < F(3, 2) < 2
    assert 3 * STRIP == 72 < 200                                                    # the string is long enough
