"""The numbers of tale 12.6: the turn of a thread, and whole rounds."""
from math import atan2, cos, hypot, isclose, pi, sin

POLES = [((.25, 0), 2), ((1, 0), 1), ((-.6, 0), 0)]


def wind(x, y):
    """The wind of the turn."""
    return -y / (x * x + y * y), x / (x * x + y * y)


def rounds(path, pole=(0, 0), n=20000, end=2 * pi):
    """The sum of the wind of the turn round the pole on a closed path, divided by 2 pi."""
    total, (a, b) = 0, path(0)
    for k in range(1, n + 1):
        c, d = path(end * k / n)
        u, v = wind((a + c) / 2 - pole[0], (b + d) / 2 - pole[1])
        total += u * (c - a) + v * (d - b)
        a, b = c, d
    return total / (2 * pi)


def by_angles(path, pole=(0, 0), n=2000, end=2 * pi):
    """The same from the directions alone: add the small turns between neighbours."""
    total, last = 0, None
    for k in range(n + 1):
        x, y = path(end * k / n)
        now = atan2(y - pole[1], x - pole[0])
        if last is not None:
            total += (now - last + pi) % (2 * pi) - pi
        last = now
    return total / (2 * pi)


def crossings(path, pole, n=20011, end=2 * pi):
    """Look from the pole to the east: +1 if the path passes to the north, -1 if it passes to the south."""
    count, (a, b) = 0, path(.0001)
    for k in range(1, n + 1):
        c, d = path(.0001 + end * k / n)
        if (b - pole[1]) * (d - pole[1]) < 0 and (a + c) / 2 > pole[0]:
            count += 1 if d > b else -1
        a, b = c, d
    return count


def turn(t):
    """The morning of the professor, t from 0 to 3: two rounds forward and one back, in rounds."""
    return t if t <= 2 else 4 - t


def professor(t):
    a, far = 2 * pi * turn(t), 1.35 + .25 * sin(2.1 * pi * t / 3) + .12 * sin(5 * pi * t / 3)
    far += (t / 3) * (1.35 - 1.35 - .25 * sin(2.1 * pi) - .12 * sin(5 * pi))
    return far * cos(a), far * sin(a)


def loop(t):
    far = .5 + cos(t)
    return far * cos(t), far * sin(t)


if __name__ == '__main__':
    assert wind(1, 0) == (0, 1) and wind(2, 0) == (0, .5) and wind(3, 4) == (-4 / 25, 3 / 25) and isclose(hypot(*wind(3, 4)), 1 / 5)
    steps = [((1, 0), (0, .1), .1), ((2, 0), (0, .1), .05), ((2, 0), (.1, 0), 0), ((3, 4), (-.4, .3), .1)]
    for (x, y), (dx, dy), want in steps:
        u, v = wind(x, y)
        assert isclose(u * dx + v * dy, want, abs_tol=1e-12)
        assert abs(atan2(y + dy, x + dx) - atan2(y, x) - want) < 1e-3
    # the test, away from the pole
    for x, y in ((1, 2), (-.4, .9), (3, -1)):
        e = 1e-5
        p_y = (wind(x, y + e)[0] - wind(x, y - e)[0]) / (2 * e)
        q_x = (wind(x + e, y)[1] - wind(x - e, y)[1]) / (2 * e)
        want = (y * y - x * x) / (x * x + y * y) ** 2
        assert abs(p_y - want) < 1e-8 and abs(q_x - want) < 1e-8
    assert isclose((2 * 2 - 1) / 25, 3 / 25)
    for r in (1, 2, 5):
        assert isclose(rounds(lambda t, r=r: (r * cos(t), r * sin(t))), 1, rel_tol=1e-6) and isclose(1 / r * 2 * pi * r, 2 * pi)
    a, b = professor(0), professor(3)
    assert isclose(a[0], b[0]) and abs(a[1] - b[1]) < 1e-9
    assert abs(rounds(professor, end=3) - 1) < 1e-4 and isclose(by_angles(professor, end=3), 1)
    for pole, want in POLES:
        assert abs(rounds(loop, pole) - want) < 1e-4 and isclose(by_angles(loop, pole), want, abs_tol=1e-9) and crossings(loop, pole) == want
    # the questions
    assert abs(rounds(lambda t: (cos(3 * t), -sin(3 * t))) + 3) < 1e-4
    assert abs(rounds(lambda t: (3 + cos(t), sin(t)))) < 1e-4 and abs(rounds(lambda t: (3 + 5 * cos(t), 5 * sin(t))) - 1) < 1e-4
    assert isclose(atan2(3, 3) - atan2(0, 1), pi / 4)
    print('ok')
