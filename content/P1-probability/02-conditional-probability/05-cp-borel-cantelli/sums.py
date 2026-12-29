"""The numbers of P1 2.5: one drum, two drums, the old case of the umbrella, the lazy clerk, the puzzles, the play and the card."""
from fractions import Fraction as F
from math import log, prod


def quiet(first, last, power):
    """The chance that no day from first to last is red, if day d is red with chance 1 / d**power."""
    return prod((1 - F(1, d**power) for d in range(first, last + 1)), start=F(1))


if __name__ == '__main__':
    # one drum: a half between a day and twice this day, and m / n in general
    assert all(quiet(n + 1, 2 * n, 1) == F(1, 2) for n in (1, 2, 10, 100, 365)) and quiet(101, 1000, 1) == F(1, 10)
    assert quiet(101, 101, 1) == F(100, 101) and F(1, 2)**10 < F(1, 1000)
    # two drums: from day n on never again has the chance n / (n + 1)
    for n in (1, 2, 9, 99):
        for last in (200, 400): assert quiet(n + 1, last, 2) == F(n, last) * F(last + 1, n + 1)
    assert [1 - F(n, n + 1) for n in (1, 4, 9, 99, 100)] == [F(1, 2), F(1, 5), F(1, 10), F(1, 100), F(1, 101)]
    assert quiet(2, 2, 2) == F(3, 4) and quiet(2, 3, 2) == F(4, 6) and quiet(2, 4, 2) == F(5, 8)
    # what is still to come: each block of one drum has more than a half, all blocks of two drums stay below one
    assert all(sum(F(1, d) for d in range(n + 1, 2 * n + 1)) >= F(1, 2) for n in (1, 2, 4, 8, 100))
    assert sum(F(1, d * d) for d in range(2, 2000)) < F(645, 1000) and all(F(1, d * d) < F(1, d - 1) - F(1, d) for d in range(2, 50))
    assert sum(1 / d**2 for d in range(101, 100000)) < .01
    # the umbrella: ten red days up to day 9,110, and one expects about so many
    red = [1, 2, 5, 14, 33, 120, 371, 1002, 2999, 9110]
    gaps = [b - a for a, b in zip(red, red[1:], strict=False)]
    assert len(red) == 10 and gaps == sorted(gaps) and 9.5 < log(9110) + .5772 < 9.8 and 9110 // 365 == 24
    # the lazy clerk: he draws one place on the dial; day n is red if it lies in the first 1/n
    u = F(3, 100); assert [n for n in range(1, 100) if u < F(1, n)][-1] == 33
    # puzzles
    assert quiet(11, 40, 1) == F(1, 4) and 2**-5 + 2**-6 < sum(2**-n for n in range(5, 40)) < 2**-4
    assert 26**4 == 456976
    # orders of the play: rows are the days 2^(j-1) + 1 to 2^j
    assert 2**14 == 16384 and min(n for n in range(1, 300) if F(1, n + 1) < F(1, 100)) == 100
    # the card
    assert [p for p in range(3, 20000) if all(p % d for d in range(2, int(p**.5) + 1)) and pow(2, p - 1, p * p) == 1] == [1093, 3511]
    print('P1 2.5: all numbers agree')
