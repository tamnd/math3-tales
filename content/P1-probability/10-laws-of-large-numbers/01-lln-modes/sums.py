"""The numbers of P1 10.1: a lamp that lights smaller and smaller pieces of the water, and three ways to say that it goes out."""
from fractions import Fraction as F

PLACE = F(6, 10)  # where the ferry lies on the strip of one mile


def flash(n):
    """The piece of the strip that minute n lights: (round, left end, right end)."""
    k, first = 1, 1
    while n >= first + 2 ** k:
        first += 2 ** k
        k += 1
    j = n - first
    return k, F(j, 2 ** k), F(j + 1, 2 ** k)


def chance(n):
    """The chance that minute n is light for a ferry whose place is uniform: the length of the piece."""
    _, a, b = flash(n)
    return b - a


def lit(n, place=PLACE):
    _, a, b = flash(n)
    return a <= place < b


SEEN = [n for n in range(1, 541) if lit(n)]  # the minutes from nine in the evening to six in the morning
PAUSES = [b - a for a, b in zip(SEEN, SEEN[1:], strict=False)]


if __name__ == '__main__':
    assert SEEN == [2, 5, 11, 24, 50, 101, 203, 408]
    assert PAUSES == [3, 6, 13, 26, 51, 102, 205]
    assert [flash(n)[0] for n in SEEN] == list(range(1, 9))
    # each round lights each place exactly once, and its chances have the sum 1
    for k in range(1, 9):
        minutes = [n for n in range(1, 511) if flash(n)[0] == k]
        assert len(minutes) == 2 ** k and sum(map(chance, minutes)) == 1
        assert all(sum(lit(n, F(p, 997)) for n in minutes) == 1 for p in range(0, 997, 7))
    assert chance(408) == F(1, 256) and flash(408)[1:] == (F(153, 256), F(154, 256))
    assert [chance(n) for n in (1, 2, 3, 6, 7, 14, 15, 30, 31)] == [F(1, 2)] * 2 + [F(1, 4)] * 2 + [F(1, 8)] * 2 + [F(1, 16)] * 2 + [F(1, 32)]
    # the same chance by counting 256 ferries, one in the middle of each of 256 equal pieces
    assert sum(lit(408, F(2 * i + 1, 512)) for i in range(256)) == 1
    # sixteen ferries of Figure 3: in minute 20 one of them has light
    assert sum(lit(20, F(2 * i + 1, 32)) for i in range(16)) == 1
    # the second lamp: 1/n^2 is at most 1/(n-1) - 1/n, so the sum stays below 2
    total = F(0)
    for n in range(1, 400):
        total += F(1, n * n)
        assert n == 1 or F(1, n * n) < F(1, n - 1) - F(1, n)
        assert total <= 2 - F(1, n)
    assert round(float(sum(1 / n ** 2 for n in range(1, 200000))), 3) == 1.645
    assert F(1) + F(1, 4) + F(1, 9) + F(1, 16) == F(205, 144)
    # n with the chance 1/n, else 0: the mean is always 1
    assert all(n * F(1, n) == 1 for n in range(1, 50))
    print('ok')
