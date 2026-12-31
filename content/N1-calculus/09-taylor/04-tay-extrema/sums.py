"""The numbers of tale 9.4: level spots on a path, and how closely two curves keep together. The drawings import them."""
from math import cos

# the spots of the five scraps: (sign, power), one unit is 10 metres along the path and upwards
SPOTS = {'A': (1, 2), 'B': (-1, 2), 'C': (1, 3), 'D': (1, 4), 'E': (-1, 4)}


def spot(name, x):
    sign, n = SPOTS[name]
    return sign * x**n


def numbers(name):
    """The first four numbers at the spot after the height: slope, bend, third, fourth."""
    sign, n = SPOTS[name]
    fact = {2: 2, 3: 6, 4: 24}[n]
    return [sign * fact if k == n else 0 for k in (1, 2, 3, 4)]


def slope_a(x):
    return 2 * x


def path(x):
    """The path with a hill at -1 and a hollow at 1, heights in metres."""
    return x**3 - 3 * x


# rails, in metres: a straight track, then a circle of radius R
R, LONG, SPEED = 500, 100, 20


def easy(x):
    """A piece of track whose bend grows evenly from 0 to 1/R over LONG metres."""
    return x**3 / (6 * R * LONG)


if __name__ == '__main__':
    assert numbers('A') == [0, 2, 0, 0] and numbers('B') == [0, -2, 0, 0] and numbers('C') == [0, 0, 6, 0]
    assert numbers('D') == [0, 0, 0, 24] and numbers('E') == [0, 0, 0, -24]
    # heights in millimetres, one metre (x = 0.1) to the left and to the right
    mm = {k: [round(spot(k, x) * 10000, 6) for x in (-.1, .1)] for k in SPOTS}
    assert mm == {'A': [100, 100], 'B': [-100, -100], 'C': [-10, 10], 'D': [1, 1], 'E': [-1, -1]}
    assert [round(slope_a(x), 9) for x in (-.2, -.1, 0, .1, .2)] == [-.4, -.2, 0, .2, .4]
    # the path
    assert path(-1) == 2 and path(1) == -2 and path(-2) == -2 and path(-3) == -18
    assert all(path(x / 100) > -2 for x in range(-199, 1000) if x != 100) and all(path(x / 100) < -2 for x in range(-1000, -200))
    # the second derivative 6x: -6 at the hill, 6 at the hollow
    h = 1e-4
    assert [round((path(c + h) - 2 * path(c) + path(c - h)) / h**2) for c in (-1, 1)] == [-6, 6]
    # x^2 - 10x^3: the first piece and the next one, in millimetres
    pair = [(round(x**2 * 1e4, 6), round(10 * x**3 * 1e4, 6)) for x in (.1, .01)]
    assert pair == [(100, 100), (1, .1)]
    assert all(x**2 - 10 * x**3 > 0 for x in (i / 1000 for i in range(-500, 100)) if x)
    # the ends of the three small drawings, in metres
    assert [round(10 * spot(k, .5), 4) for k in 'CDE'] == [1.25, .625, -.625]
    # the field: a fence of 40 metres around a rectangle
    assert max(range(21), key=lambda x: x * (20 - x)) == 10 and 10 * 10 == 100
    # rails
    assert abs(SPEED**2 / R - .8) < 1e-12 and 9.81 / .8 > 12 and round(easy(LONG), 2) == 3.33
    assert abs((easy(LONG + .01) - 2 * easy(LONG) + easy(LONG - .01)) / 1e-4 - 1 / R) < 1e-7
    # the questions
    q = lambda x: x**4 - 2 * x**2
    assert q(1) == q(-1) == -1 and q(0) == 0 and all(q(x / 100) >= -1 for x in range(-300, 301))
    assert round((1 - cos(.1)) / .1**2, 2) == .5
    print('ok')
