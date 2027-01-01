"""Each number of the workshop of S5 Chapter 2."""
from fractions import Fraction as F

STRIP, FINGERS = 24, 4                                              # one cake on the counter of paper; two fingers are less than 4 cm

if __name__ == '__main__':
    assert [STRIP * F(1, n) for n in (2, 3, 4)] == [12, 8, 6] and 5 * STRIP == 120
    cases = [(2, 3), (3, 3), (4, 5), (3, 5), (2, 4)]
    places = [F(turns, n) for n, turns in cases]
    assert [p for p in places if p.denominator == 1] == [1, 2] and [1 < p < 2 for p in places] == [True, False, True, True, False]
    assert len(set(places)) == 5                                    # no two wheels stop at one place: that is the question of Chapter 3
    assert [STRIP * F(1, n) for n in (2, 3, 4, 6, 8, 12)] == [12, 8, 6, 4, 3, 2]
    assert F(7, 3) == 2 + F(1, 3) and STRIP * F(1, 3) == 8 and STRIP * abs(F(11, 4) - F(7, 3)) > FINGERS
    assert 29.7 > STRIP + 3 and 3 * 6 <= 21 and 2 * 3 >= 5          # five strips of 6 cm from two sheets of A4
    assert STRIP * F(1, 2) == 12 and 60 * F(1, 2) == 30
    assert [F(i, 3) for i in (2, 4, 5, 8)] == [F(2, 3), F(4, 3), F(5, 3), F(8, 3)]
    assert [i for i in (5, 7, 8, 10) if i % 5 == 0] == [5, 10]
    assert [F(3, 5), F(3, 4), F(2, 4), F(3, 2)].count(F(3, 4)) == 1
    six = [(4, 2), (12, 4), (5, 5), (8, 4), (3, 3), (10, 5)]
    assert [sum(F(*p) == n for p in six) for n in (1, 2, 3)] == [2, 3, 1] and F(6, 2) == F(9, 3) == 3
    assert 60 * F(1, 3) == 20 and F(13, 10) == 1 + F(3, 10)
    assert F(2, 3) + F(2, 3) / 2 == 1
    assert [q for q in range(5, 8) if 2 - F(q, 4) < F(q, 4) - 1] == [7] and F(5, 2) == (F(2) + 3) / 2
