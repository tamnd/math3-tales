"""Every number of A1 8.6 that a reader can check."""
from cmath import phase
from fractions import Fraction as F
from math import atan2, degrees, hypot, sqrt


def tick(v, a, b):
    """One tick of the clockwork with `a` straight and `b` across."""
    return (a * v[0] - b * v[1], b * v[0] + a * v[1])


def ticks(v, a, b, n):
    out = [v]
    for _ in range(n):
        out.append(tick(out[-1], a, b))
    return out


# the last gust of the storm goes round in four ticks, and two ticks turn it straight round
assert ticks((1, 0), 0, 1, 4) == [(1, 0), (0, 1), (-1, 0), (0, -1), (1, 0)]
assert all(ticks(v, 0, 1, 2)[2] == (-v[0], -v[1]) for v in ((1, 0), (0, 1), (3, 5)))

# the road of i and the road of -i
assert tick((1, -1j), 0, 1) == (1j, 1) and (1j * 1, 1j * -1j) == (1j, 1)
assert tick((1, 1j), 0, 1) == (-1j * 1, -1j * 1j)

# the screws at 0.8 and 0.6, and the screws at 0 and 0.6
assert F(8, 10) ** 2 + F(6, 10) ** 2 == 1
home = ticks((F(1), F(0)), F(0), F(6, 10), 5)
assert [float(max(abs(x), abs(y))) for x, y in home] == [1, .6, .36, .216, .1296, .07776]
assert home[5][0] == 0 and float(home[5][1]) == .07776

# the play: which settings of the screws bring the button into the small ring in five ticks
good = {(a, b) for a in range(11) for b in range(6, 11) if hypot(a / 10, b / 10) ** 5 < .1}
assert good == {(0, 6), (1, 6)}

# the table of the secret
assert round(hypot(.9, .6), 2) == 1.08
assert round(degrees(atan2(.6, .8))) == 37 and round(degrees(atan2(.6, .9))) == 34

# puzzle 1, puzzle 2 and puzzle 3
assert ticks((1, 0), 0, 1, 99)[99] == (0, -1) and 99 == 4 * 24 + 3
lam = 1 + 2j
assert 3 + -1 == 2 and 3 * -1 - -2 * 4 == 5 and lam ** 2 - 2 * lam + 5 == 0
assert round(sqrt(5), 2) == 2.24 and round(.42 * sqrt(5), 2) == .94
assert [a for a in range(11) if F(a, 10) ** 2 + F(36, 100) < 1] == list(range(8))

# a steady wind (1, 0) with the screws at 0 and 0.6: the button rests at 1/(1 - 0.6i)
rest = 1 / (1 - .6j)
assert round(degrees(phase(rest))) == 31 and abs(rest - (1 + .6j * rest)) < 1e-12

# the red boat on Friday
boat = (F(6), F(0))
days = [boat]
for _ in range(4):
    x, y = days[-1]
    days.append(((5 * x + 2 * y) / 6, (x + 4 * y) / 6))
assert days[4] == (4 + F(1, 8), 1 + F(7, 8)) and days[3][0] - days[4][0] == F(1, 8) and days[2][0] - days[3][0] == F(1, 4)
