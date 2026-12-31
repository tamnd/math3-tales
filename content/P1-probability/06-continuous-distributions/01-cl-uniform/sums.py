"""The numbers of P1 6.1: a kettle that sings at any moment between eight and nine. Minutes are counted from eight."""
from fractions import Fraction as F
from math import sqrt
from random import Random

HOUR = 60
OLIVER, ALICE = [(25, 35)], [(5, 15)]
ABEL = [(2, 4), (16, 18), (20, 22), (44, 46), (56, 58)]
SEED, EVENINGS = 3, 600


def chance(pieces, length=HOUR):
    """The chance of a union of pieces that do not overlap: the total length divided by the length of the interval."""
    return sum(F(b - a, length) for a, b in pieces)


def evenings():
    """The moments of 600 evenings, made by a computer with a fixed start."""
    r = Random(SEED)
    return [60 * r.random() for _ in range(EVENINGS)]


def count(moments, pieces):
    return sum(any(a <= m < b for a, b in pieces) for m in moments)


def left(gone, wait=10):
    """The chance to hear the kettle within the next minutes, if it has been silent so far, and the mean of the rest."""
    rest = HOUR - gone
    return F(min(wait, rest), rest), F(rest, 2)


LIST = evenings()
SIXTHS = [count(LIST, [(a, a + 10)]) for a in range(0, 60, 10)]
BETS = [count(LIST, b) for b in (OLIVER, ALICE, ABEL)]
SILENT = sum(m >= 30 for m in LIST)
NEXT = sum(30 <= m < 40 for m in LIST)

if __name__ == '__main__':
    assert chance(OLIVER) == chance(ALICE) == chance(ABEL) == F(1, 6) and F(1, 6) * 600 == 100
    assert sum(SIXTHS) == 600
    assert SIXTHS == [88, 103, 103, 103, 106, 97] and BETS == [97, 96, 100] and (SILENT, NEXT) == (306, 103)
    assert chance([(10, 25)]) == F(1, 4) == F(1, 60) * 15
    # the small kettle: a quarter of an hour, height 4 for each hour; in minutes 1/15
    assert F(1) / F(1, 4) == 4 and 4 * F(1, 4) == 1
    # the average distance from the guess: 15 minutes for the middle, 30 for an end
    def miss(g):
        return F(g * g + (60 - g) ** 2, 2 * 60)
    assert miss(30) == 15 and miss(0) == 30 and min(range(61), key=miss) == 30
    # the mean square distance from the middle, exact and with thin boards
    assert F(30 ** 2, 3) == 300 == F(60 ** 2, 12) and round(sqrt(300), 1) == 17.3 and round(1 / sqrt(12), 2) == .29
    boards = sum(((k + .5) / 100 - 30) ** 2 for k in range(6000)) / 6000
    assert abs(boards - 300) < .01
    assert sum((k + .5) ** 2 for k in range(10)) / 10 == 33.25
    # the wet guest
    assert [left(g)[0] for g in (0, 20, 30, 40, 50)] == [F(1, 6), F(1, 4), F(1, 3), F(1, 2), 1]
    assert [left(g)[1] for g in (0, 20, 30, 40, 50)] == [30, 20, 15, 10, 5]
    # the honey cake: a side between 0 and 10 centimetres
    cakes = [(10 * (k + .5) / 10000) ** 2 for k in range(10000)]
    assert sum(c <= 25 for c in cakes) == 5000 and abs(sum(cakes) / 10000 - 100 / 3) < .01
    assert [sum(c <= 25 * (q + 1) for c in cakes) - sum(c <= 25 * q for c in cakes) for q in range(4)] == [5000, 2071, 1589, 1340]
    # a letter on any day
    assert 1001 * F(1, 1000) > 1
    # the index of Vancouver
    assert round((1098.892 - 520) / .0005, -5) == 1200000
