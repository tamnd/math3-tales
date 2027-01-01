"""The numbers of N2 3.3: two timetables of one path, the stairs round a tower, a change of the clock, and the metre marks on y = x^2."""
from math import asinh, atan2, cos, degrees, hypot, isclose, pi, sin, sqrt

MINUTES = [0, 10, 20, 30, 40, 50, 60]
SLOW = [0, 150, 150, 300, 450, 450, 600]  # metres after these minutes: 15 metres a minute, and two rests
METRES = [0, 150, 300, 450, 600]
FAST = 150  # metres a minute, without a rest: 9 kilometres an hour, a trot

R, C = 4, 3  # the tower: radius 4, and 3 up for each unit of the angle


def stairs(t):
    return R * cos(t), R * sin(t), C * t


def stairs_by_metre(s):
    return stairs(s / 5)


def walked(t):
    """The length of y = x^2 from x = 0 to x = t."""
    return t * sqrt(1 + 4 * t * t) / 2 + asinh(2 * t) / 4


def mark(s):
    """The x at which s metres of the parabola are behind one, found by halving."""
    a, b = 0.0, s + 1
    for _ in range(80):
        m = (a + b) / 2
        a, b = (m, b) if walked(m) < s else (a, m)
    return a


def simpson(f, a, b, n=2000):
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + 4 * sum(f(a + k * h) for k in range(1, n, 2)) + 2 * sum(f(a + k * h) for k in range(2, n, 2)))


def speed_of(path, t, h=1e-5):
    return hypot(*((v - u) / (2 * h) for u, v in zip(path(t - h), path(t + h), strict=True)))


if __name__ == '__main__':
    gains = [b - a for a, b in zip(SLOW, SLOW[1:], strict=False)]
    assert gains.count(0) == 2 and set(gains) == {0, 150} and sum(gains) == 600
    assert [m / FAST for m in METRES] == [0, 1, 2, 3, 4] and 4 * 150 / 10 == 60
    # the stairs: speed 5, one round is 10 pi long and 6 pi high, and the wall unrolls to a triangle with the sides 8 pi, 6 pi, 10 pi
    assert all(isclose(speed_of(stairs, t), 5, rel_tol=1e-8) and isclose(speed_of(stairs_by_metre, 5 * t), 1, rel_tol=1e-8) for t in (0, .7, 2, 5))
    assert isclose(hypot(2 * pi * R, 2 * pi * C), 10 * pi) and round(10 * pi, 1) == 31.4 and round(6 * pi, 2) == 18.85 and round(8 * pi, 1) == 25.1
    assert [tuple(round(c, 2) for c in stairs_by_metre(s)) for s in (0, 1, 5)] == [(4, 0, 0), (3.92, .79, .6), (2.16, 3.37, 3)]
    assert round(degrees(atan2(C, R))) == 37
    # three clocks on the line (3t, 4t): t = 2u, t = -u, t = u^3
    line = lambda t: (3 * t, 4 * t)
    assert [round(speed_of(lambda u, f=f: line(f(u)), 1), 4) for f in (lambda u: u, lambda u: 2 * u, lambda u: -u)] == [5, 10, 5]
    assert isclose(speed_of(lambda u: line(u**3), 0), 0, abs_tol=1e-6)
    # the length does not ask for the clock: t = u^2 from 0 to 1 on y = x^2
    assert isclose(walked(1), simpson(lambda t: sqrt(1 + 4 * t * t), 0, 1)) and isclose(walked(1), simpson(lambda u: 2 * u * sqrt(1 + 4 * u**4), 0, 1))
    assert round(walked(1), 3) == 1.479 and round(walked(2), 3) == 4.647 and round(walked(2) - walked(1), 2) == 3.17
    assert [round(mark(s), 2) for s in (1, 2, 3, 4)] == [.76, 1.21, 1.55, 1.84]
    # questions
    assert hypot(6, 8) == 10 and hypot(12, 5) == 13
    print('ok')
