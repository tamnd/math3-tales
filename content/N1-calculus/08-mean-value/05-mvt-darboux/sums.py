"""The numbers of the tale "The Speed Leaves Out Nothing Either". The program stops at the first false claim."""
from fractions import Fraction as F
from math import cos, pi, sin

TWELVE = F(42, 13)  # the minute at which an even start from 5 to 18 km/h in six minutes reaches 12


def speed(m):
    """Oliver's speed in km/h after m minutes, if he gets quicker evenly."""
    return 5 + F(13, 6) * m


def gap(m):
    """How many metres he is ahead of a sledge that drives at 12 km/h all the time."""
    return F(325, 18) * m * m - F(350, 3) * m


def shake(x):
    return x * x * sin(1 / x) if x else 0.0


def shake_slope(x):
    return 2 * x * sin(1 / x) - cos(1 / x) if x else 0.0


def dale(x):
    """A path with the slope -1 at 0 and 3 at 2."""
    return x * x - x + .3 * (1 - cos(pi * x)) / pi


def dale_slope(x):
    return 2 * x - 1 + .3 * sin(pi * x)


if __name__ == '__main__':
    assert speed(0) == 5 and speed(6) == 18 and speed(TWELVE) == 12
    assert [round(float(gap(m)), 1) for m in range(7)] == [0, -98.6, -161.1, -187.5, -177.8, -131.9, -50]
    h = F(1, 1000)
    for k in range(1, 60):
        m = F(k, 10)
        rate = (gap(m + h) - gap(m - h)) / (2 * h)                             # metres a minute
        assert rate == (speed(m) - 12) * 1000 / 60
        assert gap(m) >= gap(TWELVE)
    assert abs(float(TWELVE) - 3.23) < .01 and abs(float(gap(TWELVE)) + 188.5) < .05
    assert abs(sum(speed(F(2 * k + 1, 20)) for k in range(60)) / 60 * F(1, 10) - F(115, 100)) < F(1, 1000)  # 1.15 km from the mill to the bridge
    for n in (20, 200):                                                       # the four places of the table
        assert abs(shake_slope(1 / (n * pi)) + 1) < 1e-9 and abs(shake_slope(1 / ((n + 1) * pi)) - 1) < 1e-9
    assert [round(1 / (n * pi), 5) for n in (20, 21, 200, 201)] == [.01592, .01516, .00159, .00158]
    for k in range(1, 4000):
        x = k / 1000
        assert abs(shake(x)) <= x * x and abs(shake(x) / x) <= x
        e = x * x * 1e-5
        assert abs((shake(x + e) - shake(x - e)) / (2 * e) - shake_slope(x)) < 1e-3
    for e in (F(1, 10), F(1, 1000)):                                          # the three joints at 1
        left = (1 - (1 - e) ** 2) / e
        assert abs(left - 2) <= e
        assert (2 * (1 + e) - 1 - 1) / e == 2                                  # 2x - 1: the slope 2 on the right as well
        assert (2 * (1 + e) - 1) / e == 2 + 1 / e                                   # 2x: a step of 1, the quotient grows without end
        assert ((1 + e) - 1) / e == 1                                          # x: another slope
    assert abs(dale_slope(0) + 1) < 1e-9 and abs(dale_slope(2) - 3) < 1e-9
    for k in range(1, 200):
        x = k / 100
        assert abs((dale(x + 1e-5) - dale(x - 1e-5)) / 2e-5 - dale_slope(x)) < 1e-6
    # question 3: |x|^3 has the slope 3x|x|, which goes to 0
    for x in (-.1, -.001, .001, .1):
        e = abs(x) * 1e-4
        assert abs((abs(x + e) ** 3 - abs(x - e) ** 3) / (2 * e) - 3 * x * abs(x)) < 1e-6
    print('ok')
