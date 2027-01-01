"""Each number of S5 2.2."""
from fractions import Fraction as F

CAKE, NAILS, TURN = 60, 5, F(1, 4)


def stars(turns):
    """The stars on the paper: one at the start, and one after each full turn."""
    return len([TURN * i for i in range(turns + 1)])


if __name__ == '__main__':
    assert TURN * CAKE == 15 and 4 * 15 == CAKE and 4 * TURN == 1 and stars(4) == 5
    assert 5 * TURN == F(5, 4) == 1 + F(1, 4) and 5 * 15 == 75 and 6 * 15 == 90
    assert 8 * TURN == 2 and stars(8) == 9 and stars(3) == 4 and 3 * TURN == F(3, 4)
    assert 20 * TURN == NAILS and stars(20) == 21
    assert F(20, CAKE) == F(1, 3) and 3 * 20 == CAKE and 4 * F(1, 3) == F(4, 3)     # the larger wheel
    assert 5000 / 400 == 12.5                                                       # Vitruvius: 12 1/2 feet for one turn, 5000 feet for a mile
