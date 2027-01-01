"""Each number of S5 3.1."""
from fractions import Fraction

TRAY, HOME = 60, 24

if __name__ == '__main__':
    notes = [Fraction(1, 2), Fraction(2, 4), Fraction(3, 6), Fraction(4, 8)]
    assert {TRAY * n for n in notes} == {30}                                       # four notes, one place, 30 cm
    assert TRAY / 4 == 15 and 1 * 30 == 2 * 15 == 3 * 10 == 30 and 4 * 75 == 300    # the last one in millimetres: 4 x 7 cm 5 mm
    assert TRAY == 15 * 4 and 7 * 4 < 30 < 8 * 4                                   # 15 boards of 4 cm, and the place is on the eighth
    assert TRAY * Fraction(3, 2) == TRAY * Fraction(6, 4) == 90 == 3 * 30 == 6 * 15 # the spare key
    assert 60 < 90 < 120 and 90 - 60 == 30                                         # between nail 1 and nail 2, in the middle
    assert {HOME * n for n in notes} == {12} and HOME * Fraction(1, 4) == HOME * Fraction(2, 8) == 6     # at home
    assert (Fraction(1, 4) * 6).denominator != 1                                   # no fold of the sixths lies at 1/4
    assert Fraction(5, 10) == Fraction(1, 2) and 5 * 6 == 30                       # question 1
    assert TRAY * Fraction(1, 3) == 20 and TRAY * Fraction(2, 3) == 40 and (Fraction(1, 2) * 3).denominator != 1     # question 2
    assert Fraction(12, 24) == Fraction(5, 10) == Fraction(1, 2) and 10 * 100 == 1000     # history: midday on both dials
