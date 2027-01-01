"""The numbers of N2 3.1: the walk (t^2, t^3 - t), its arrows, the circle on a rope, and the tip (t^2, t^3). The time t is counted in hours from two o'clock."""
from fractions import Fraction as F
from math import cos, hypot, isclose, sin, sqrt


def walk(t):
    """The place of the mule on the first day."""
    return t**2, t**3 - t


def walk_arrow(t):
    return 2 * t, 3 * t**2 - 1


def tip(t):
    """The place on the day of the shut gate."""
    return t**2, t**3


def tip_arrow(t):
    return 2 * t, 3 * t**2


TIMES = [F(k, 2) for k in range(-3, 4)]
MARKS = [walk(t) for t in TIMES]
TRIPS = [F(1, 2), F(1, 10), F(1, 100)]


def trip(path, t, h):
    """What the coordinates gain in the time h, divided by h."""
    a, b = path(t), path(t + h)
    return tuple((v - u) / h for u, v in zip(a, b, strict=True))


if __name__ == '__main__':
    assert MARKS == [(F(9, 4), F(-15, 8)), (1, 0), (F(1, 4), F(3, 8)), (0, 0), (F(1, 4), F(-3, 8)), (1, 0), (F(9, 4), F(15, 8))]
    assert walk(-1) == walk(1) == (1, 0) and walk_arrow(-1) == (-2, 2) and walk_arrow(1) == (2, 2)
    # no other two times share a place: t^2 = s^2 gives s = -t, and then t^3 - t = 0
    assert [t for t in (F(k, 100) for k in range(1, 300)) if walk(t) == walk(-t)] == [1]
    assert [trip(walk, F(-1), h) for h in TRIPS] == [(F(-3, 2), F(3, 4)), (F(-19, 10), F(171, 100)), (F(-199, 100), F(19701, 10000))]
    assert isclose(hypot(2, 2), sqrt(8)) and round(sqrt(8), 2) == 2.83
    assert walk(F(-9, 10)) == (F(81, 100), F(171, 1000)) and walk(F(-99, 100)) == (F(9801, 10000), F(19701, 1000000))
    for path, arrow in ((walk, walk_arrow), (tip, tip_arrow)):  # the arrows a second way: with a small step to both sides
        for t in TIMES:
            h = F(1, 10000)
            middle = tuple((v - u) / (2 * h) for u, v in zip(path(t - h), path(t + h), strict=True))
            assert all(abs(a - b) < F(1, 10**6) for a, b in zip(middle, arrow(t), strict=True))
    assert [tip(t) for t in (-1, F(-1, 2), 0, F(1, 2), 1)] == [(1, -1), (F(1, 4), F(-1, 8)), (0, 0), (F(1, 4), F(1, 8)), (1, 1)]
    assert [tip_arrow(t) for t in (-1, F(-1, 2), 0, F(1, 2), 1)] == [(-2, 3), (-1, F(3, 4)), (0, 0), (1, F(3, 4)), (2, 3)]
    # the rope of length 5: at (3, 4) the arrow (-4, 3) is square to the rope
    assert 3**2 + 4**2 == 25 and 3 * -4 + 4 * 3 == 0
    t, h = .7, 1e-6  # the arrow of (5 cos t, 5 sin t) is square to it, and its length is 5
    arrow = [(5 * f(t + h) - 5 * f(t - h)) / (2 * h) for f in (cos, sin)]
    assert abs(arrow[0] * cos(t) + arrow[1] * sin(t)) < 1e-6 and isclose(hypot(*arrow), 5, rel_tol=1e-6)
    assert (F(-1, 2))**3 == F(-1, 8)
    # the questions: (1 + 3t, 2 - 4t) has the speed 5 and meets y = 0 at t = 1/2. (cos 2t, sin 2t) has the speed 2
    assert hypot(3, -4) == 5 and (1 + 3 * F(1, 2), 2 - 4 * F(1, 2)) == (F(5, 2), 0)
    # (t^2, t^4) has the arrow 0 at 0 and lies on y = x^2 with x >= 0: it turns round on its own track
    assert all((t**2)**2 == t**4 for t in TIMES)
    print('ok')
