"""The numbers of S5 1.3: a cake of five pieces, sold one by one."""
from fractions import Fraction

CAKE, PARTS = 60, 5
ONE = Fraction(CAKE, PARTS)                                  # one piece in cm
LEFT = [5, 4, 3, 2, 1, 0]                                    # pieces on the tray during the day
WRONG = Fraction(3, 2)                                       # the tag of Oliver: 3 are there, 2 are sold
READ = WRONG * CAKE                                          # what the man reads on it, in cm

if __name__ == '__main__':
    assert ONE == 12 and ONE * PARTS == CAKE
    assert [n * ONE for n in LEFT] == [60, 48, 36, 24, 12, 0]
    assert READ == 90 == 3 * Fraction(CAKE, 2) and READ > CAKE
    assert Fraction(5, 5) == Fraction(8, 8) == 1             # question 3
    assert 5 - 3 == 2 and 6 - 4 == 2                         # questions 1 and 2
    print('S5 1.3: the numbers are right')
