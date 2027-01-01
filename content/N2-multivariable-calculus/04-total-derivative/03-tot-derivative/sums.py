"""The numbers of tale 4.3: the slope with the height xy at the stake (2, 1), a board that fits, a board that does not, and the tip of a tent."""
from fractions import Fraction as F
from math import cos, hypot, pi, sin

STAKE = 2, 1


def ground(h, k):
    """The height in metres after the step (h, k) from the stake. One unit to the side is 10 metres."""
    return (STAKE[0] + h) * (STAKE[1] + k)


def good(h, k):
    return 2 + h + 2 * k


def bad(h, k):
    return 2 + h + k


STEPS = [F(1), F(1, 10), F(1, 100)]


def table(board):
    """The step, the true height, the height of the board, the gap, the gap divided by the distance."""
    return [(s, ground(s, s), board(s, s), ground(s, s) - board(s, s), float(ground(s, s) - board(s, s)) / hypot(s, s)) for s in STEPS]


GOOD, BAD = table(good), table(bad)


def tip(x, y):
    """The tip of a tent: the height falls by one metre for each metre that one goes away."""
    return -hypot(x, y)


if __name__ == '__main__':
    assert [q[1] for q in BAD] == [6, F('2.31'), F('2.0301')] and [q[2] for q in BAD] == [4, F('2.2'), F('2.02')]
    assert [q[3] for q in BAD] == [2, F('0.11'), F('0.0101')] and [round(q[4], 3) for q in BAD] == [1.414, .778, .714]
    assert [q[2] for q in GOOD] == [5, F('2.3'), F('2.03')]
    assert [q[3] for q in GOOD] == [1, F('0.01'), F('0.0001')] and [round(q[4], 4) for q in GOOD] == [.7071, .0707, .0071]
    assert [round(hypot(s, s), 4) for s in STEPS] == [1.4142, .1414, .0141]
    # the gap is hk exactly, and it is at most the square of the distance
    for h in (F(1, 3), F(-2, 7), F(5)):
        for k in (F(1, 9), F(-3, 4), F(2)):
            assert ground(h, k) - good(h, k) == h * k and abs(h * k) <= h * h + k * k
    for i in range(36):
        for d in (1, .1, .01):
            h, k = d * cos(pi * i / 18), d * sin(pi * i / 18)
            assert abs(ground(h, k) - good(h, k)) / d <= d / 2 + 1e-9
    # 24 directions give four different values of gap divided by distance
    assert sorted({round(abs(cos(pi * i / 12) * sin(pi * i / 12)), 4) for i in range(24)}) == [0, .25, .433, .5]
    # a bent way: the ratio still goes to 0
    assert abs(ground(.01, .0001) - good(.01, .0001)) / hypot(.01, .0001) < .0002
    # the board tells the slope in the direction (3/5, 4/5)
    t = F(1, 10 ** 6)
    assert F(3, 5) + 2 * F(4, 5) == F('2.2') and abs((ground(t * F(3, 5), t * F(4, 5)) - 2) / t - F('2.2')) < F(1, 10 ** 5)
    # the estimate
    assert good(F('0.03'), F('0.02')) == F('2.07') and F('2.03') * F('1.02') == F('2.0706')
    # the tip of the tent: with the level board the ratio is 1, and a board with the tilt a is worse on one side
    assert all(abs(tip(d * cos(i), d * sin(i))) / d - 1 < 1e-12 for d in (1, .1, .01) for i in range(7))
    for a in (-.5, 0, .3, 2):
        assert max(abs(tip(.01, 0) - a * .01), abs(tip(-.01, 0) + a * .01)) / .01 >= 1
    # the questions: x^2 + y^2 at (1, 2) and the sum of xy and x^2 at (2, 1)
    for h, k in ((F(1, 10), F(1, 10)), (F(-1, 5), F(1, 7))):
        assert (1 + h) ** 2 + (2 + k) ** 2 - (5 + 2 * h + 4 * k) == h * h + k * k
        assert (2 + h) ** 2 - (4 + 4 * h) == h * h
