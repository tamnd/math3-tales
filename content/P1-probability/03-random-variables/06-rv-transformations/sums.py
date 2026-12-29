"""The numbers of P1 3.6. The delay X of the salt boat is spread evenly from -1 to 1 hour, and the fee is 10 X^2."""
from fractions import Fraction as F
from math import isclose, sqrt

COINS = [60 * sqrt(k / 10) for k in range(11)]          # minutes after which the fee is k coins
STEPS = [round(m) for m in COINS]                       # the same, in whole steps on the quay


def below(z):
    """P(fee <= z)"""
    return sqrt(min(max(z, 0), 10) / 10)


def thick(z):
    """The density of the fee, per coin."""
    return 1 / (2 * sqrt(10 * z))


def fee(minutes):
    return 10 * F(minutes, 60) ** 2


# The play: the quay in tenths of an hour. Window of the fee, the stretches that belong to it.
PLAY = [((F(0), F(36, 10)), [(-6, 6)]), ((F(16, 10), F(49, 10)), [(-7, -4), (4, 7)]), ((F(81, 10), F(10)), [(-10, -9), (9, 10)])]

if __name__ == '__main__':
    assert STEPS == [0, 19, 27, 33, 38, 42, 46, 50, 54, 57, 60]
    assert [STEPS[k + 1] - STEPS[k] for k in range(10)] == [19, 8, 6, 5, 4, 4, 4, 4, 3, 3]
    # one side only, and both sides
    assert F(38, 120) < F(1, 3) and F(38, 120) < F(4, 10) and round(38 / 120, 3) == .317
    assert F(76, 120) < F(2, 3) and round(76 / 120, 3) == .633
    assert round(below(4), 3) == .632 and round(below(1), 3) == .316 and round(1 - below(9), 3) == .051 and F(6, 120) == F(1, 20) and F(38, 120) == F(19, 60)
    # a fine grid of delays gives the same
    n = 200000
    grid = [10 * ((2 * k + 1) / n - 1) ** 2 for k in range(n)]
    for z in (.1, 1, 4, 9):
        assert abs(sum(g <= z for g in grid) / n - below(z)) < 1e-4
    # thickness of a window at the beginning
    assert isclose(below(1), .3162, abs_tol=1e-4) and isclose(below(.1) / .1, 1) and isclose(below(.001) / .001, 10)
    assert isclose(60 * sqrt(.1 / 10), 6) and isclose(60 * sqrt(.001 / 10), .6)
    assert isclose(thick(4), (below(4.0001) - below(3.9999)) / .0002, rel_tol=1e-6) and round(thick(4), 3) == .079 and round(thick(10), 2) == .05
    # the table
    assert [round(below(b) - below(a), 3) for a, b in ((0, 1), (1, 2), (3, 4), (6, 7), (9, 10))] == [.316, .131, .085, .062, .051]
    # the boats: eel half an hour early, salt 57 minutes early
    assert fee(-30) == F(5, 2) and fee(-57) == 9 + F(1, 40) and 12 * 60 - 57 == 11 * 60 + 3 and 10 + 4 - 9 == 5 and 30 * 52 * 4 == 6240
    # the mean of the fee, only for the writer: the choice was right
    assert abs(sum(grid) / n - 10 / 3) < 1e-6
    # discrete: -2 .. 2
    sq = [v * v for v in range(-2, 3)]
    assert [F(sq.count(v), 5) for v in (0, 1, 4)] == [F(1, 5), F(2, 5), F(2, 5)]
    # puzzles: ten coins per hour; only late; salt cubes with a side from 0 to 2 cm
    assert F(4, 10) == F(2, 5) and round(sqrt(.4), 3) == .632 and F(1, 2) ** 3 * 8 == 1 and F(1, 2) * F(1, 3) == F(1, 6)
    # at home: slips from -10 to 10
    sq = [v * v for v in range(-10, 11)]
    assert len(sq) == 21 and sum(v <= 50 for v in sq) == 15 and sum(v > 50 for v in sq) == 6
    # play
    for (a, b), parts in PLAY:
        want = {c for c in range(-10, 10) if a <= 10 * F(2 * c + 1, 20) ** 2 <= b}
        assert want == {c for lo, hi in parts for c in range(lo, hi)}
    assert [sum(h - lo for lo, h in p) for _, p in PLAY] == [12, 6, 2]
    print('P1 3.6: all numbers agree')
