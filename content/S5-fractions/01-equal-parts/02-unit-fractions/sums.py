"""The numbers of S5 1.2: the same cake for more and more guests."""
from fractions import Fraction

CAKE, STRIP = 60, 24                                         # cm
GUESTS = [2, 3, 4, 6, 12]                                    # so many people are in the shop after each ring of the bell
COME = [2, 1, 1, 2, 6]                                       # Oliver and Alice, Abel, the post lady, two with one umbrella, six bell ringers
PIECE = {n: Fraction(CAKE, n) for n in GUESTS}
HOME = {n: Fraction(STRIP, n) for n in (2, 3, 4, 6, 8, 12)}  # squares for each guest

if __name__ == '__main__':
    assert [sum(COME[:i + 1]) for i in range(5)] == GUESTS
    assert [PIECE[n] for n in GUESTS] == [30, 20, 15, 10, 5]
    assert all(a > b for a, b in zip(PIECE.values(), list(PIECE.values())[1:], strict=False))
    assert PIECE[2] / PIECE[12] == 6                         # so many twelfths are as long as the first piece of Oliver
    assert list(HOME.values()) == [12, 8, 6, 4, 3, 2]
    assert Fraction(CAKE, 5) == 12 and Fraction(CAKE, 8) < 12  # question 1
    assert 12 - 1 == 11                                      # question 2: wires of the frame for 12
    assert Fraction(20, 2) == 10 < PIECE[3] == 20            # question 3
    print('S5 1.2: the numbers are right')
