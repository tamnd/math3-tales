"""The numbers of N2 5.4: a kilometre to the east, a wheel, a ramp round a tower, and two meadows."""
from fractions import Fraction as F
from math import atan2, cos, hypot, isclose, pi, sin, sqrt


def height(x, y=0):
    """Metres above the sea on the map of the hut, x and y in kilometres."""
    return 1200 + 100 * (3 * x - x ** 3 + 3 * y - y ** 3)


def slopes(x, y=0):
    return 300 * (1 - x * x), 300 * (1 - y * y)


def rope(x):
    """The straight rope from the start of the way to its end."""
    return 1200 + 200 * x


MEAN = height(1) - height(0)
SAME = 1 / sqrt(3)          # here the ground is as steep as the rope
GAP = height(SAME) - rope(SAME)
# the straight ways of the table: start, end
WAYS = [((0, 0), (1, 0)), ((1, 0), (1, 1)), ((0, 0), (1, 1)), ((0, 0), (1, -1))]


def along(a, b, t):
    """The slope of the height along the straight way, in metres per kilometre."""
    d = hypot(b[0] - a[0], b[1] - a[1])
    e, n = slopes(a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1]))
    return (e * (b[0] - a[0]) + n * (b[1] - a[1])) / d


RADIUS = 2                  # the great wheel, in metres, one turn in a minute
RIM = 2 * pi * RADIUS
CHORD, ARC = RADIUS * sqrt(2), RIM / 4
INNER, MIDDLE, OUTER = 10, 15, 20
TURN = 9.42                 # the height of one turn of the ramp


def ramp(x, y):
    """The height on the ramp. The wall stands due east, and the turn is counted from it."""
    return TURN * (atan2(y, x) % (2 * pi)) / (2 * pi)


LOW, HIGH = ramp(MIDDLE, .5), ramp(MIDDLE, -.5)

if __name__ == '__main__':
    assert [height(F(k, 4)) for k in range(5)] == [1200, F('1273.4375'), F('1337.5'), F('1382.8125'), 1400]
    assert [slopes(F(k, 4))[0] for k in range(5)] == [300, F('281.25'), 225, F('131.25'), 0]
    assert MEAN == 200 and isclose(slopes(SAME)[0], 200) and round(SAME, 3) == .577 and round(GAP, 1) == 38.5
    # the gap is largest there: compare with a thousand other places
    assert all(height(k / 1000) - rope(k / 1000) <= GAP for k in range(1001))
    rows = []
    for a, b in WAYS:
        d = hypot(b[0] - a[0], b[1] - a[1])
        most = max(abs(along(a, b, k / 400)) for k in range(401))
        rise = height(*b) - height(*a)
        assert abs(rise) <= most * d + 1e-9
        # the sum of many small slopes gives the same rise
        assert isclose(sum(along(a, b, (k + .5) / 400) for k in range(400)) * d / 400, rise, abs_tol=.01)
        rows.append((round(d, 2), round(most), round(most * d), rise))
    assert rows == [(1, 300, 300, 200), (1, 300, 300, 200), (1.41, 424, 600, 400), (1.41, 0, 0, 0)]
    # the wheel
    assert round(RIM, 2) == 12.57 and round(CHORD, 2) == 2.83 and round(ARC, 2) == 3.14
    assert round(CHORD / .25, 1) == 11.3 < RIM
    for k in range(360):
        w = 2 * pi * k / 360
        assert isclose(hypot(-RIM * sin(w), RIM * cos(w)), RIM)
    # a moment with exactly the mean speed in the direction of the chord
    speed = [RIM * (sin(w) + cos(w)) / sqrt(2) for w in (pi / 2 * k / 1000 for k in range(1001))]
    assert min(speed) < CHORD * 4 < max(speed) <= RIM + 1e-9
    # the ramp
    assert round(2 * pi * MIDDLE, 1) == 94.2 and round(TURN / (2 * pi * MIDDLE), 2) == .1
    assert round(TURN / (2 * pi * INNER), 2) == .15 and round(TURN / (2 * pi * OUTER), 3) == .075
    assert round(LOW, 2) == .05 and round(HIGH, 2) == 9.37 and round(HIGH - LOW, 1) == 9.3
    assert round(2 * pi * MIDDLE - 1) == 93 and round(.15 * 93) == 14
    # think about it
    assert (900 - 3 * 80, 900 + 3 * 80) == (660, 1140) and F(1, 2) * 100 + F(1, 2) * 300 == 200
    assert round(TURN - .05 - .05, 2) == 9.32 and round(hypot(1.2, .8), 2) == 1.44 and round(hypot(.6, .8), 9) == 1
    assert round(2 * RADIUS * sin(pi / 3), 2) == 3.46 and round(RIM / 3, 2) == 4.19
    print('ok')
