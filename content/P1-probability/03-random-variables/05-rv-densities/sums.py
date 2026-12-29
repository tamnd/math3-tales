"""Checks each number of P1 3.5: the mail boat, its windows, the three boards, the puzzles and the slices of the play."""
from fractions import Fraction as F


def thick(x):
    """The density at x hours after 4.10, per hour."""
    return F(3, 2) - 6 * F(x) ** 2 if abs(F(x)) <= F(1, 2) else F(0)


def by(x):
    x = F(x)
    return F(0) if x < -F(1, 2) else F(1) if x > F(1, 2) else F(1, 2) + F(3, 2) * x - 2 * x ** 3


def around(minutes):
    """The chance of a window of this length with 4.10 in the middle."""
    h = F(minutes, 120)
    return by(h) - by(-h)


WINDOWS = [60, 30, 12, 2]
PLAY = [(F(1), F(1)), (F(1, 2), F(2)), (F(2), F(1, 2))]    # hours and thickness


if __name__ == '__main__':
    assert by(-F(1, 2)) == 0 and by(F(1, 2)) == 1 and by(0) == F(1, 2)
    # it is the density 6u(1 - u) of the handbook, moved
    assert all(thick(u - F(1, 2)) == 6 * u * (1 - u) and by(u - F(1, 2)) == 3 * u ** 2 - 2 * u ** 3 for u in (F(k, 20) for k in range(21)))
    # the area under it, by many thin strips
    n = 2000
    assert abs(sum(thick(-F(1, 2) + F(2 * k + 1, 2 * n)) for k in range(n)) / n - 1) < F(1, 10 ** 5)
    # windows around ten past four
    assert [around(m) for m in WINDOWS[:3]] == [1, F(11, 16), F(37, 125)] and around(30) == F(6875, 10000) and around(12) == F(296, 1000)
    rates = [around(m) * F(60, m) for m in WINDOWS]
    assert rates[0] == 1 and rates[1] == F(1375, 1000) and rates[2] == F(148, 100) and round(float(rates[3]), 4) == 1.4994
    assert round(float(around(2)), 5) == .04998
    assert 0 < F(3, 2) - around(F(1, 30)) * 1800 < F(1, 10 ** 6)
    # windows of twelve minutes around 4.40: nearly nothing, and the thickness there is nought
    assert thick(F(1, 2)) == 0 and thick(0) == F(3, 2) and by(F(1, 2)) - by(F(1, 2) - F(1, 30)) < F(1, 150)
    # one butter, three boards
    assert F(3, 2) / 60 == F(25, 1000) and F(3, 2) * 24 == 36
    assert abs(around(1) - F(25, 1000)) < F(1, 10 ** 5)
    # evenly on half an hour
    assert 2 * F(1, 2) == 1
    # 4.23, thirteen minutes late
    assert round(float(thick(F(13, 60))), 2) == 1.22
    # puzzles
    assert F(60, 20) == 3 and F(3, 60) == F(5, 100)
    assert 1 - by(F(1, 4)) == F(5, 32) and by(F(1, 4)) - by(-F(1, 4)) == F(11, 16) and F(11, 16) + 2 * F(5, 32) == 1
    assert F(1, 4) * 3 == F(3, 4)                    # the ship with the lamps: thickness 1/4 for three hours, and a bar of 1/4
    # the play
    assert all(a * b == 1 for a, b in PLAY)
    assert (1 - F(1, 2) * F(3, 2)) / F(1, 2) == F(1, 2)          # half an hour with 3/2 is there already, half an hour is still bare
    print('P1 3.5: all numbers agree')
