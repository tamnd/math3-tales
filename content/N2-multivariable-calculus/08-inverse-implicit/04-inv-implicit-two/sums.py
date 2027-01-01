"""The sums of N2 8.4: the 1400 metre line as a list, its slopes, and where the list breaks off."""
from fractions import Fraction as F
from math import cos, pi, sin, sqrt


def p(t):
    return 3 * t - t ** 3


def height(x, y):
    return 1200 + 100 * (p(x) + p(y))


def slopes(x, y):
    """Metres of height for one kilometre to the east and to the north."""
    return 300 * (1 - x * x), 300 * (1 - y * y)


def solve(f, a, b):
    """The zero of f between a and b, by halves."""
    up = f(b) > f(a)
    for _ in range(80):
        m = (a + b) / 2
        if (f(m) > 0) == up:
            b = m
        else:
            a = m
    return (a + b) / 2


def south(x):
    """The south piece of the ring: the y between 0 and 1 with height 1400."""
    return solve(lambda y: height(x, y) - 1400, 0., 1.)


def north(x):
    return solve(lambda y: height(x, y) - 1400, 1., 1.8)


PLACE = (.5, south(.5))
END = sqrt(3)
EASTS = (.25, .5, 1., 1.5)
BOX = (.3, .7, 0., .45)


def angle(time, e=.5):
    """Kepler: the y with y - e sin y = time."""
    return solve(lambda y: y - e * sin(y) - time, time - 1, time + 1)


if __name__ == '__main__':
    assert height(F(1), F(0)) == 1400 == height(F(0), F(1))
    for x in EASTS:
        assert abs(height(x, south(x)) - 1400) < 1e-9 and abs(height(x, north(x)) - 1400) < 1e-9
        print(x, round(south(x), 4), round(north(x), 4))
    a, b = slopes(*PLACE)
    print('slopes', a, b, -a / b, 'guess', PLACE[1] - .1 * a / b, 'truth', south(.6))
    for x in (.3, .5, .8, 1., 1.3):
        e = 1e-5
        g = slopes(x, south(x))
        assert abs((south(x + e) - south(x - e)) / (2 * e) + g[0] / g[1]) < 1e-6
    x0, x1, y0, y1 = BOX
    xs = [x0 + (x1 - x0) * i / 50 for i in range(51)]
    low, high = max(height(x, y0) for x in xs), min(height(x, y1) for x in xs)
    print('box', low, high, height(x1, 0), height(x0, y1))
    assert low < 1400 < high and all(slopes(0, y0 + (y1 - y0) * i / 50)[1] > 0 for i in range(51))
    for t in (.01, .1, .3):    # west end: two places for x a little above 0, none below
        assert south(t) < 1 < north(t)
        assert max(height(-t, k / 100) for k in range(0, 201)) < 1400
    print('west', south(.01), north(.01))
    for t in (0, .5, 1, 2, pi, 5):
        y = angle(t)
        e = 1e-5
        assert abs((angle(t + e) - angle(t - e)) / (2 * e) - 1 / (1 - .5 * cos(y))) < 1e-6
    print('kepler', [round(angle(k * pi / 4), 3) for k in range(9)], angle(1))
    r = solve(lambda y: 1.21 * y + y ** 3 - 2, 0, 2)
    print('cubic', r)
    assert round(south(.5), 3) == .211 and round(PLACE[1] - .1 * a / b, 3) == .133 and round(south(.6), 3) == .140
    assert [round((angle((k + 1) * pi / 4) - angle(k * pi / 4)) * 180 / pi) for k in range(4)] == [72, 44, 34, 30]
    print('sums of N2 8.4 are right')
