"""The numbers of the workshop of N2 9: the round path, the loop of string, the marble, the trail, the puzzles and the snow."""
from math import cos, hypot, isclose, pi, radians, sin, sqrt

R = sqrt(3)
TOUCH = (45, 110.9, 159.1, 225, 290.9, 339.1)
LOOPS = ((1, 19), (5, 15), (8, 12), (10, 10))
TRAIL = {'A': (-4, 2), 'B': (0, 2), 'C': (3, 2), 'D': (1.5, -.25), 'E': (4, -1.5)}


def p(t):
    return 3 * t - t ** 3


def h(x, y):
    """The height on the map of the hut in metres, x and y in kilometres."""
    return 1200 + 100 * (p(x) + p(y))


def place(deg):
    return R * cos(radians(deg)), R * sin(radians(deg))


def height(deg):
    return h(*place(deg))


def slope(deg):
    """Millimetres of height for one metre of the round path, counterclockwise."""
    x, y = place(deg)
    return 300 * ((1 - x * x) * -sin(radians(deg)) + (1 - y * y) * cos(radians(deg)))


def hill(x, y):
    """The round hill of puzzle 2."""
    return 500 - 20 * (x * x + y * y)


def marble(d):
    """Height and slope of the bowl (x^2 + y^2)/20 at the distance d from the middle, in centimetres."""
    return d * d / 20, d / 10


if __name__ == '__main__':
    # the round path
    for k in range(360):
        u = sum(place(k))
        assert isclose(height(k), 1200 + 50 * (u ** 3 - 3 * u))
        assert isclose(slope(k), 150 * (u * u - 1) * (cos(radians(k)) - sin(radians(k))), abs_tol=1e-9)
        assert isclose((height(k + 1e-4) - height(k - 1e-4)) / (2e-4 * pi / 180 * R), slope(k), abs_tol=1e-3)
    assert [round(height(k)) for k in TOUCH] == [1567, 1100, 1300, 833, 1300, 1100]
    assert all(abs(slope(k)) < .1 for k in TOUCH)
    signs = [slope(k + .5) > 0 for k in range(360)]
    assert sum(signs[k] != signs[k - 1] for k in range(360)) == 6
    assert max(range(360), key=height) == 45 and round(height(45) - height(49), 1) == 4.5
    assert [round(v, 2) for v in place(200)] == [-1.63, -.59] and round(height(200)) == 986 and round(slope(200)) == -352
    assert round(place(159.1)[0], 2) == -1.62 and round(place(159.1)[1], 2) == .62 and round(sqrt(1.5), 2) == 1.22
    tops = [height(k) for k in TOUCH]
    assert round(tops[0] - tops[5] + tops[2] - tops[1] + tops[4] - tops[3]) == 1135
    up = sum(max(height(k + 1) - height(k), 0) for k in range(360))
    assert 1134 < up < 1135  # one round climbs almost 1135 metres, three rounds more than 3400
    x = sqrt(1.5)
    assert isclose(h(x, x), 1200 + 50 * (6 * sqrt(6) - 3 * sqrt(6))) and round(300 * (1 - x * x) / (2 * x), 1) == -61.2
    assert h(1, 1) == 1600 and round(hypot(1, 1), 2) == 1.41 and round(R, 2) == 1.73
    # the loop of string
    assert [a * b for a, b in LOOPS] == [19, 75, 96, 100] and all(a + b == 20 for a, b in LOOPS) and 10.5 ** 2 == 110.25
    assert round(40 / (2 * pi), 2) == 6.37 and round(40 * 40 / (4 * pi)) == 127
    # the marble
    assert [marble(d) for d in (6, 4, 2, 0)] == [(1.8, .6), (.8, .4), (.2, .2), (0, 0)]
    assert round(marble(4)[0] - marble(3)[0], 2) == .35
    # puzzles
    assert 30 * 4 - 40 * 3 == 0 and 30 * 3 - 40 * 4 == -70
    assert [hill(*TRAIL[k]) for k in 'ABCDE'] == [100, 420, 240, 453.75, 135]
    legs = [('A', 'C'), ('C', 'D'), ('D', 'E')]
    trail = [hill(*[TRAIL[a][i] + k / 100 * (TRAIL[b][i] - TRAIL[a][i]) for i in (0, 1)]) for a, b in legs for k in range(101)]
    assert max(trail) == 453.75 and min(trail) == 100
    assert max(x * (40 - 2 * x) for x in range(21)) == 200 and isclose(41 / 4 * 41 / 2, 210.125)
    assert 2 * 2 + 2 * 2 * 1 + 2 * 2 * 1 == 12
    assert max(sqrt(a) * sqrt(b) * (12 - sqrt(a * b)) / (2 * (sqrt(a) + sqrt(b))) for a in range(1, 12) for b in range(1, 12)) <= 4 + 1e-12
    assert 10 + 1 / 10 == 10.1
    assert h(x, x) < 1600 and sqrt(2) < R
    # the snow: one centimetre for 20 metres of height
    grid = [h(i / 20, j / 20) for i in range(-40, 41) for j in range(-40, 41)]
    assert max(grid) == 1600 and min(grid) == 800
    assert [v / 20 for v in (800, 1200, 1475, 1600)] == [40, 60, 73.75, 80]
    assert 4000 * 4000 * .4 == 6.4e6 and 4000 * 4000 * .8 == 12.8e6
    print('ok')
