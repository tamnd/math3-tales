"""Each number of S5 2.3."""
from fractions import Fraction as F

CAKE, NAILS = 60, 6
PLATES = [(3, 1), (15, 3), (7, 3), (0, 4), (9, 3), (12, 3), (3, 3), (15, 5), (6, 3)]

if __name__ == '__main__':
    assert len(PLATES) == 9 and len(PLATES) > NAILS
    assert [p for p in PLATES if F(*p) == 3] == [(3, 1), (9, 3), (15, 5)]
    assert [F(*p) for p in ((0, 4), (3, 3), (6, 3), (12, 3), (15, 3))] == [0, 1, 2, 4, 5]
    assert [p for p in PLATES if F(*p).denominator != 1] == [(7, 3)] and 2 < F(7, 3) < 3 and F(7, 3) * CAKE == 140
    assert F(8, 4) == F(4, 2) == F(2, 1) == 2 and F(4, 1) == F(8, 2) == F(16, 4) == 4
    assert F(4, 4) == F(5, 5) == F(99, 99) == 1 and all(F(3 * n, n) == 3 for n in range(1, 200))
    assert F(5, 4).denominator > 1 and F(7, 2).denominator > 1 and max(F(5, 4), F(7, 2)) < 4
