"""The numbers of the workshop of the chapter "The Fine without a Witness". The program stops at the first false claim."""
from math import cos, isclose, pi, sin, sqrt

LENGTH, WAY, MEAN = 30, 9, .3  # minutes, kilometres, kilometres a minute (18 kilometres an hour)


def bends(first, second):
    """The second derivatives at 10 and 20 minutes of the smooth ride; at both ends they are 0."""
    a, b = (second - 2 * first) * 6 / 100, (WAY - 2 * second + first) * 6 / 100
    return (4 * a - b) / 15, (4 * b - a) / 15


def ride(first, second):
    """The smooth ride through the places after 10 and 20 minutes: three cubic pieces. Gives the place and the speed (km a minute)."""
    y, m = [0, first, second, WAY], [0, *bends(first, second), 0]

    def piece(t):
        k = min(int(t // 10), 2)
        return k, t - 10 * k

    def place(t):
        k, u = piece(t)
        v = 10 - u
        return (m[k] * v ** 3 + m[k + 1] * u ** 3) / 60 + (y[k] / 10 - m[k] * 10 / 6) * v + (y[k + 1] / 10 - m[k + 1] * 10 / 6) * u

    def speed(t):
        k, u = piece(t)
        v = 10 - u
        return (m[k + 1] * u ** 2 - m[k] * v ** 2) / 20 + (y[k + 1] - y[k]) / 10 - (m[k + 1] - m[k]) * 10 / 6

    return place, speed


def fines(first, second, n=30000):
    """The instants at which the speed is the mean speed."""
    speed, found = ride(first, second)[1], []
    before = speed(0) - MEAN
    for k in range(1, n + 1):
        now = speed(LENGTH * k / n) - MEAN
        if before * now < 0:
            found.append(LENGTH * (k - .5) / n)
        before = now or before
    return found


def flask(h):
    """The water in a round flask of radius 6 cm up to the height h, in millilitres."""
    return pi * h * h * (18 - h) / 3


def height(water):
    low, high = 0, 12
    for _ in range(80):
        mid = (low + high) / 2
        low, high = (mid, high) if flask(mid) < water else (low, mid)
    return low


def box(x):
    """The volume of the box from a sheet of 21 by 29.7 cm with corners of x cm."""
    return x * (21 - 2 * x) * (29.7 - 2 * x)


if __name__ == '__main__':
    def kmh(first, second):
        speeds = [60 * ride(first, second)[1](k / 10) for k in range(301)]
        return round(min(speeds), 1), round(max(speeds), 1)

    def at(first, second):
        return [round(t, 1) for t in fines(first, second)]

    # the play: whole table
    assert at(4, 8) == [19.1] and kmh(4, 8) == (1.2, 27.1)
    assert at(5, 8) == [15.0] and kmh(5, 8) == (3.6, 32.4)
    assert at(2, 7) == [8.2, 21.8] and kmh(2, 7) == (6.0, 33.0)
    assert at(6, 3) == [8.2, 21.8] and kmh(6, 3) == (-27.0, 54.0)
    assert kmh(3, 6) == (18.0, 18.0)
    lowest = highest = 0
    for i in range(19):
        for j in range(19):
            place, speed = ride(i / 2, j / 2)
            assert isclose(place(10), i / 2, abs_tol=1e-9) and isclose(place(20), j / 2, abs_tol=1e-9) and isclose(place(30), 9)
            assert isclose(speed(10 - 1e-9), speed(10), abs_tol=1e-6) and isclose((place(7.001) - place(6.999)) / .002, speed(7), abs_tol=1e-6)
            assert (i, j) == (6, 12) or len(fines(i / 2, j / 2, 2999)) in (1, 2)
            lowest, highest = min([lowest] + [place(t) for t in range(31)]), max([highest] + [place(t) for t in range(31)])
    assert -1.6 < lowest and highest < 10.6
    assert [6 * x for x in (4, 8 - 4, 9 - 8)] == [24, 24, 6] and [6 * x for x in (5, 8 - 5, 9 - 8)] == [30, 18, 6]
    # the flask, in cups of 100 millilitres
    levels = [round(height(100 * k), 1) for k in range(10)]
    assert round(flask(12)) == 905 and round(flask(6)) == 452
    assert levels == [0, 2.5, 3.6, 4.6, 5.5, 6.4, 7.3, 8.3, 9.5, 11.5]
    assert [round(b - a, 1) for a, b in zip(levels[:-1], levels[1:], strict=True)] == [2.5, 1.1, 1.0, .9, .9, .9, 1.0, 1.2, 2.0]
    # the box from a sheet of paper
    best = (202.8 - sqrt(202.8 ** 2 - 48 * 623.7)) / 24
    assert round(best, 2) == 4.04 and round(box(best)) == 1128 and isclose(12 * best ** 2 - 202.8 * best + 623.7, 0, abs_tol=1e-9)
    assert [round(box(x) + 1e-6) for x in (2, 3, 3.5, 4, 4.5, 5, 6)] == [874, 1067, 1112, 1128, 1118, 1084, 956]
    assert round(box(4) - box(4.5), 1) == 10.6 and .5 * 15 == 7.5 < WAY
    assert round(box(2.5) - box(2)) == 114 and all(box(k / 100) <= box(best) for k in range(1051))
    # the copies of the root at the place 1
    assert all(abs(1 + u / 2 - u * u / 8 - sqrt(1 + u)) < abs(1 + u / 2 - sqrt(1 + u)) < abs(1 - sqrt(1 + u)) for u in (-.9, -.5, .1, 1, 2))
    # the puzzles
    for x in (1.001, .999):
        assert abs((x ** 3 - 1) / (x ** 2 - 1) - 1.5) < .001
    for x in (.01, -.01):
        assert abs((sqrt(1 + x) - 1 - x / 2) / x ** 2 + 1 / 8) < .001
    assert [sum((x ** 3 - 3 * x - c) * ((x + .01) ** 3 - 3 * (x + .01) - c) < 0 for x in [k / 100 + .0037 for k in range(-400, 400)]) for c in (1, 3)] == [3, 1]

    def wild(x):
        return 1 + 4 * x * sin(1 / x) - 2 * cos(1 / x)

    for n in range(1, 50):
        assert isclose(wild(1 / (2 * pi * n)), -1, abs_tol=1e-9)
        x, h = 1 / (2 * pi * n + 1), 1e-7
        assert abs(((x + h) + 2 * (x + h) ** 2 * sin(1 / (x + h)) - (x - h) - 2 * (x - h) ** 2 * sin(1 / (x - h))) / 2 / h - wild(x)) < 1e-3
    for k in range(-30, 31):
        x = k / 10
        assert x ** 4 - 2 * x ** 2 >= -1 and (12 * x * x - 4 > 0) == (abs(x) > 1 / sqrt(3))
    assert 1 / .2 + 1 / .3 + 1 / .5 >= 9
    print('ok')
