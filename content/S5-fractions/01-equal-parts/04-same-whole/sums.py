"""The numbers of S5 1.4: a half of a small roll, a quarter of a long cake, and two halves of a napkin."""
from fractions import Fraction

CAKE, ROLL = 60, 20                                          # cm
HIS = Fraction(ROLL, 2)
HERS = Fraction(CAKE, 4)
MORE = Fraction(CAKE, 2)                                     # the half that the man buys at the end
A = 12                                                       # the side of the napkin on the sheet, any length
TRIANGLE = [(0, 0), (A, 0), (0, A)]                          # a half from corner to corner; y goes up
LOWER = [(0, 0), (A, 0), (A // 2, A // 2), (0, A // 2)]      # what stays after the tear along the middle
SMALL = [(0, A // 2), (A // 2, A // 2), (0, A)]              # the piece that turns
TURNED = [(A - x, A - y) for x, y in SMALL]                  # a half turn round the point (A/2, A/2)


def area(points):
    return abs(sum(Fraction(x1 * y2 - x2 * y1) for (x1, y1), (x2, y2) in zip(points, points[1:] + points[:1], strict=True))) / 2


if __name__ == '__main__':
    assert HIS == 10 and HERS == 15 and HERS > HIS and MORE == 30
    assert area(TRIANGLE) == Fraction(A * A, 2) == area([(0, 0), (A, 0), (A, A // 2), (0, A // 2)])
    assert area(LOWER) + area(SMALL) == area(TRIANGLE)
    assert sorted(TURNED) == sorted([(A, A // 2), (A // 2, A // 2), (A, 0)])   # it fills the corner that is missing in the oblong
    assert 2 * HERS == 30                                    # question 2
    print('S5 1.4: the numbers are right')
