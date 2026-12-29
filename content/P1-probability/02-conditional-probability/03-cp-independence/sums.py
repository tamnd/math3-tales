"""Checks each number of P1 2.3: the book of the hotel, the two witnesses, the test book, the cup, the puzzles and the play."""
from fractions import Fraction as F
from itertools import combinations, product


def alone(n, a, b, both):
    """Do two facts with these counts among n know nothing of each other?"""
    return F(both, n) == F(a, n) * F(b, n)


if __name__ == '__main__':
    # the book of the hotel
    assert F(9, 20) == F(45, 100) and F(9, 45) == F(20, 100) == F(1, 5) == F(20 - 9, 100 - 45) and alone(100, 20, 45, 9)
    # two witnesses who know nothing of each other
    y, b = 5 * F(4, 5)**2, 25 * F(1, 5)**2
    assert (y, b) == (F(16, 5), 1) and y / (y + b) == F(16, 21) and .76 < float(F(16, 21)) < .77 and F(16, 21) > F(3, 4)
    assert (5 * y, 5 * b, 5 * 5, 5 * 25) == (16, 5, 25, 125) and 25 * F(4, 5) == 20 and 20 * F(4, 5) == 16 and 125 * F(1, 5) == 25 and 25 * F(1, 5) == 5
    # the test book: fifty cards
    assert 50 * F(4, 5)**2 == 32 and 50 * F(1, 5)**2 == 2 and 50 * F(4, 5) * F(1, 5) == 8 and 32 + 8 + 8 + 2 == 50
    assert not alone(50, 40, 40, 40) and alone(50, 40, 40, 32)
    # the coin of the porter, the coin of the cook, and the ring on the cup
    four = [(p, c, p == c) for p, c in product((True, False), repeat=2)]
    def P(f):
        return F(sum(1 for w in four if f(w)), 4)
    for i, j in combinations(range(3), 2):
        assert P(lambda w, i=i, j=j: w[i] and w[j]) == F(1, 4) == P(lambda w, i=i: w[i]) * P(lambda w, j=j: w[j])
    assert P(all) == F(1, 4) != F(1, 8)
    # the opposite
    assert alone(100, 20, 55, 11) and 20 - 9 == 11
    # puzzles
    even, five, four_up = {2, 4, 6}, {5, 6}, {4, 5, 6}
    assert alone(6, 3, 2, len(even & five)) and not alone(6, 3, 3, len(even & four_up)) and F(2, 3) > F(1, 2)
    assert not alone(100, 20, 45, 0)
    a, c = 5 * F(4, 5) * F(1, 5), 25 * F(1, 5) * F(4, 5)
    assert (a, c) == (F(4, 5), 4) and a / (a + c) == F(1, 6)
    # the play
    assert [k for k in range(21) if alone(100, 20, 45, k)] == [9] and [k for k in range(31) if alone(100, 30, 50, k)] == [15]
    assert [k for k in range(30, 41) if alone(50, 40, 40, k)] == [32] and [k for k in range(11) if alone(100, 10, 15, k)] == []
    # the card
    guesses = (10, 4, 10, 3, 10, 1000); n = 1
    for g in guesses:
        n *= g
    assert n == 12_000_000
    print('P1 2.3: all numbers agree')
