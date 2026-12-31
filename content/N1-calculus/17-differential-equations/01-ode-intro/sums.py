"""N1 17.1: the numbers of the basin with the rule y' = y - x, and of the small trough with y' = 2x."""
from fractions import Fraction
from math import exp, log

LONG, WIDE = 3, 7            # the basin in metres: along the water (x) and across it (y)
STARTS = (1.1, 1.0, 0.9)     # the two loose corks, and Lummane's cork between them


def rule(x, y):
    """Metres to the north for each metre to the east."""
    return y - x


def path(start, x):
    """The way of a loose cork that begins at the west wall."""
    return x + 1 + (start - 1) * exp(x)


def trough(start, x):
    return start + x * x


def slope(f, x, h=1e-5):
    return (f(x + h) - f(x - h)) / (2 * h)


TABLE = [[rule(x, y) for x in range(LONG + 1)] for y in range(5)]
ENDS = [round(path(s, LONG), 1) for s in STARTS]
STRAIGHT = [round(s + LONG * rule(0, s), 1) for s in STARTS]

if __name__ == '__main__':
    assert TABLE[0] == [0, -1, -2, -3] and TABLE[4] == [4, 3, 2, 1] and TABLE[2] == [2, 1, 0, -1]
    # the line y = x + 2 fails the test, the line y = x + 1 passes it
    for x in range(LONG + 1):
        assert rule(x, x + 2) == 2 != 1 and rule(x, x + 1) == 1
    # each curve x + 1 + C e^x obeys the rule, and its gap to the line has a slope equal to itself
    for s in (0.5, 0.9, 1.0, 1.1, 1.5):
        for k in range(31):
            x = k / 10
            assert abs(slope(lambda u, s=s: path(s, u), x) - rule(x, path(s, x))) < 1e-6
            assert abs(slope(lambda u, s=s: path(s, u) - u - 1, x) - (path(s, x) - x - 1)) < 1e-6
    assert ENDS == [6.0, 4.0, 2.0] and STRAIGHT == [4.4, 4.0, 3.6]
    assert abs(exp(3) - 20.1) < .02 and abs(path(1.1, 3) - path(.9, 3) - 4.0) < .02 and all(0 < path(s, k / 100) < WIDE for s in STARTS for k in range(301))
    assert [round(path(1.1, x) - x - 1, 2) for x in range(4)] == [.10, .27, .74, 2.01]
    # the lower cork turns to the south where y = x, that is after ln 10 metres
    assert abs(path(.9, 2.302585) - 2.302585) < 1e-5 and rule(2.2, path(.9, 2.2)) > 0 > rule(2.4, path(.9, 2.4))
    # a cork from 0.99 turns only after 4.6 metres, behind the grating
    assert round(path(.99, 4.605), 1) == 4.6 and round(log(10), 1) == 2.3 and round(log(100), 1) == 4.6 > LONG
    # the small trough
    assert [trough(1, x) for x in range(2)] == [1, 2]
    for s in (Fraction(1, 2), 1, 2):
        assert all(trough(s, Fraction(k, 10)) - trough(0, Fraction(k, 10)) == s for k in range(11))
        assert abs(slope(lambda u, s=float(s): trough(s, u), .7) - 1.4) < 1e-8
    # question 1
    assert round(path(.5, 1), 2) == .64 and round(path(.5, 2), 2) == -.69
    # question 2: y' = 2y - 2 stands still at 1. Question 3: y' = 1 + y*y
    assert 2 * 1 - 2 == 0
    from math import pi, tan
    assert all(abs(slope(tan, k / 10) - 1 - tan(k / 10)**2) < 1e-4 for k in range(15)) and tan(1.57) > 1000 and round(pi / 2, 2) == 1.57
    print('ok')
