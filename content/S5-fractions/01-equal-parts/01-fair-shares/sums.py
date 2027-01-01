"""The numbers of S5 1.1: one cake in two equal parts, with a straight cut and with a slanting cut."""
from fractions import Fraction

CAKE, WIDE = 60, 10                                          # the long cake in cm, as wide as a hand
NAILS = 5                                                    # the counter is five trays long
HALF = Fraction(CAKE, 2)
FRONT, BACK = 40, 20                                         # the slanting cut: how much the left piece has at the front edge and at the back edge
LEFT = [(0, 0), (FRONT, 0), (BACK, WIDE), (0, WIDE)]         # from above, in cm; y = 0 is the front edge
RIGHT = [(FRONT, 0), (CAKE, 0), (CAKE, WIDE), (BACK, WIDE)]
HOME = {2: 12, 3: 8, 4: 6}                                   # a strip of 24 cm


def area(points):
    return abs(sum(Fraction(x1 * y2 - x2 * y1) for (x1, y1), (x2, y2) in zip(points, points[1:] + points[:1], strict=True))) / 2


if __name__ == '__main__':
    assert HALF == 30 and 300 == NAILS * CAKE
    assert area(LEFT) == area(RIGHT) == Fraction(CAKE * WIDE, 2) == 300
    half_turn = sorted((CAKE - x, WIDE - y) for x, y in RIGHT)
    assert half_turn == sorted(LEFT)                         # one turn, and the right piece is exactly the left one
    assert CAKE - FRONT == BACK and CAKE - BACK == FRONT
    assert all(Fraction(24, n) == cm for n, cm in HOME.items())
    assert 20 + 40 == CAKE and 20 != 40                      # question 1
    print('S5 1.1: the numbers are right')
