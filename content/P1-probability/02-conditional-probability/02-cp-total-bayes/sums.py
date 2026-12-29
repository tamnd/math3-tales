"""Checks each number of P1 2.2: the thirty cabs, the witness, the bill, the puzzles, the play and the question on the card."""
from fractions import Fraction as F


def says(yellow, k, cabs=30, of=10):
    """Evenings on which the witness says "yellow": those with a yellow cab, those with a blue one."""
    return yellow * k, (cabs - yellow) * (of - k)


def sure(yellow, k, cabs=30, of=10):
    a, b = says(yellow, k, cabs, of)
    return F(a, a + b)


def bayes(prior, hit, false):
    return prior * hit / (prior * hit + (1 - prior) * false)


if __name__ == '__main__':
    # the test in the morning: 25 yellow cards and 25 blue ones, 20 right of each
    assert F(20, 25) == F(40, 50) == F(4, 5)
    # the middle of a sixth and four fifths
    assert (F(1, 6) + F(4, 5)) / 2 == F(29, 60) < F(1, 2)
    # the thirty evenings
    assert (5 * F(4, 5), 25 * F(1, 5), 25 * F(4, 5), 5 * F(1, 5)) == (4, 5, 20, 1)
    assert sure(5, 8) == F(4, 9) == bayes(F(1, 6), F(4, 5), F(1, 5)) < F(1, 2)
    assert F(4 + 20, 30) == F(4, 5) and F(20, 21) == 1 - bayes(F(1, 6), F(1, 5), F(4, 5)) and F(1, 21) < F(1, 20)
    assert F(1, 6) * F(4, 5) == F(4, 30) and F(1, 6) * F(4, 5) + F(5, 6) * F(1, 5) == F(9, 30) == F(3, 10)
    assert F(4, 30) / F(9, 30) == F(4, 9) and F(1, 6) < F(4, 9) and 2 * F(5, 9) > 1
    # puzzles
    assert bayes(F(1, 4), F(9, 10), F(1, 10)) == F(3, 4) and 40 * F(1, 4) * F(9, 10) == 9 and 40 * F(3, 4) * F(1, 10) == 3
    assert bayes(F(1, 100), F(99, 100), F(1, 100)) == F(1, 2) and 10000 * F(1, 100) * F(99, 100) == 99 == 10000 * F(99, 100) * F(1, 100)
    # the play
    assert [y for y in range(31) if sure(y, 8) > F(1, 2)][0] == 7 and sure(6, 8) == F(1, 2)
    assert [y for y in range(1, 31) if sure(y, 9) < F(1, 2)] == [1, 2] and sure(3, 9) == F(1, 2)
    assert [k for k in range(11) if sure(5, k) == F(1, 6)] == [5] and sure(5, 0) == 0 and sure(5, 10) == 1
    assert [k for k in range(11) if sure(5, k) in (0, 1)] == [0, 10]
    # the card
    assert round(float(bayes(F(15, 100), F(4, 5), F(1, 5))), 2) == .41
    print('P1 2.2: all numbers agree')
