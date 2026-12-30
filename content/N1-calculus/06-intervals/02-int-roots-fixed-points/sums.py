"""Every number of N1 6.2 that a reader can check: two walks, a rope, a polynomial and a round walk."""
from fractions import Fraction as F
from math import cos

# metres from the bridge at each hour. Monday goes up, Tuesday goes down and is at the bridge at half past twelve
UP = {8: 0, 9: 700, 10: 1300, 11: 1600, 12: 1600, 13: 2100, 14: 2500, 15: 2900, 16: 3200}
DOWN = {8: 3200, 9: 2600, 10: 1900, 11: 1000, 12: 300, F(25, 2): 0, 16: 0}
LONG = 10                                                                        # the rope, in metres
ROUND = {0: 1000, 1: 1120, 2: 1080, 3: 940, 4: 1000}                             # height in metres at each kilometre of the Sunday walk


def between(table, x):
    """The value at x, when it changes evenly from one entry of the table to the next."""
    keys = sorted(table)
    for a, b in zip(keys, keys[1:], strict=False):
        if a <= x <= b:
            return table[a] + (F(x) - a) / (F(b) - a) * (table[b] - table[a])
    raise ValueError(x)


def apart(t):
    return between(UP, t) - between(DOWN, t)


def rope(x):
    """The new place of the bit of rope that was at x."""
    return 4 - x if x <= 3 else x - 2


CHEATS = [lambda x: x + 5 if x < 5 else x - 5, lambda x: x + 1, lambda x: x / 2]


def p(x):
    return x**3 - 10 * x**2 - 5


def climb(x):
    return between(ROUND, x)


def higher(x):
    return climb(x + 2) - climb(x)


SAME = F(80, 260)                                                                # km after which the two walkers stand equally high

if __name__ == '__main__':
    assert [UP[t] - DOWN[t] for t in (8, 9, 10, 11, 12)] == [-3200, -1900, -600, 600, 1300] and all(UP[t] != DOWN.get(t) for t in UP)
    assert apart(16) == 3200 and apart(F(21, 2)) == 0 and between(UP, F(21, 2)) == between(DOWN, F(21, 2)) == 1450
    assert [t for t in (8 + F(k, 60) for k in range(481)) if apart(t) == 0] == [F(21, 2)]
    # the rope
    assert [rope(x) for x in (0, 1, 2, 3, 5, 10)] == [4, 3, 2, 1, 3, 8] and [rope(x) - x for x in (0, 1, 2, 3, 5, 10)] == [4, 2, 0, -2, -2, -2]
    line = [F(k, 100) for k in range(1001)]
    assert all(0 <= rope(x) <= 10 for x in line) and [x for x in line if rope(x) == x] == [2] and 4 - 3 == 3 - 2
    assert rope(F(5, 2)) == F(3, 2) and rope(F(3, 2)) == F(5, 2)
    cut, over, short = CHEATS
    assert all(0 <= cut(x) <= 10 and abs(cut(x) - x) == 5 for x in line) and over(10) == 11 and all(0 < short(x) < x for x in line if x)
    # cosine takes 0 to 1 into itself, and its fixed point is about 0.739
    assert .54 < cos(1) < .5404 and cos(0) == 1
    x = 1.0
    for _ in range(100):
        x = cos(x)
    assert round(x, 3) == .739 and abs(cos(x) - x) < 1e-12
    # the polynomial
    assert [p(v) for v in (0, 5, 10, 11)] == [-5, -130, -5, 116] and (p(16), p(-16)) == (1531, -6661)
    assert 16**3 == 4096 and 15 * 16**2 == 3840 < 4096
    assert all(10 * v * v + 5 <= 15 * v * v < abs(v)**3 for v in list(range(-400, -15)) + list(range(16, 400)))
    assert (p(30), p(-30)) == (17995, -36005)
    # the round walk
    assert [higher(v) for v in (0, 1, 2)] == [80, -180, -80] and higher(SAME) == 0 and round(float(SAME) * 1000) == 308
    assert 1036 < climb(SAME) == climb(SAME + 2) < 1037
    # the questions
    f = [lambda v: 1 - v**3 - v][0]
    assert (f(0), f(F(1, 2)), f(F(3, 4)), f(1)) == (1, F(3, 8), F(-11, 64), -1)
    # the race of the history note, in seconds
    whole, end, middle = 65 * 60 + 50, 27 * 60, 11 * 60 + 50
    assert 2 * end + middle == whole and end + middle == 38 * 60 + 50 and abs(9.1 * 2 + 2.9 - 21.1) < 1e-9 and round(whole / 21.1 * 12) == 37 * 60 + 26
