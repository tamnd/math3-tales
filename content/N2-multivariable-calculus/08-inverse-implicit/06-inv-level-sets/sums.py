"""Numbers of N2 8.6: the line of 1200 metres, two puddles, and the board on an egg."""
from fractions import Fraction as Q
from math import atan2, cos, isclose, pi, sin, sqrt


def p(t):
    return 3 * t - t ** 3


def height(x, y):
    return 1200 + 100 * (p(x) + p(y))


def arrow(x, y):
    return 300 * (1 - x * x), 300 * (1 - y * y)


def oval(x, y):
    """The second factor: it is 0 on the closed curve of the line of 1200 metres."""
    return 3 - x * x + x * y - y * y


def ground(x, y):
    """Height of the ground behind the hut, in hands."""
    return (x * x + y * y) ** 2 - 2 * (x * x - y * y)


def ground_arrow(x, y):
    return 4 * x * (x * x + y * y - 1), 4 * y * (x * x + y * y + 1)


def reach(c, a):
    """The distances r from the middle, in the direction a, at which the ground has the height c: r^4 - 2 r^2 cos 2a = c."""
    k = cos(2 * a)
    d = k * k + c
    return [] if d < 0 else [sqrt(v) for v in (k + sqrt(d), k - sqrt(d)) if v >= 0]


def egg(x, y, z):
    return x * x + 2 * y * y + 3 * z * z


def pieces(c, n=240, size=2.0):
    """Counts the separate puddles: the connected groups of grid cells in which the ground is lower than c."""
    h = 2 * size / n
    wet = {(i, j) for i in range(n) for j in range(n) if ground(-size + (i + .5) * h, -size + (j + .5) * h) < c}
    count = 0
    while wet:
        count += 1
        todo = [wet.pop()]
        while todo:
            i, j = todo.pop()
            for q in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
                if q in wet:
                    wet.remove(q)
                    todo.append(q)
    return count


if __name__ == '__main__':
    # the line of 1200 metres is a straight line and a closed curve
    for i in range(-8, 9):
        for j in range(-8, 9):
            x, y = Q(i, 4), Q(j, 4)
            assert p(x) + p(y) == (x + y) * oval(x, y)
    for a in ((1, -1), (-1, 1)):
        assert height(*a) == 1200 and arrow(*a) == (0, 0) and sum(a) == 0 == oval(*a)
    assert all((oval(Q(i, 10), -Q(i, 10)) == 0) == (abs(i) == 10) for i in range(-20, 21))
    assert height(0, 0) == 1200 and arrow(0, 0) == (300, 300)
    assert isclose(height(sqrt(3), 0), 1200) and isclose(arrow(sqrt(3), 0)[0], -600) and arrow(sqrt(3), 0)[1] == 300
    assert arrow(1, 1) == (0, 0) == arrow(-1, -1) and height(1, 1) == 1600 and height(-1, -1) == 800
    for i in range(-20, 21):
        for j in range(-20, 21):
            x, y = Q(i, 10), Q(j, 10)
            if 0 < (x - 1) ** 2 + (y - 1) ** 2 < Q(1, 2):
                assert height(x, y) < 1600
            if arrow(x, y) == (0, 0):
                assert abs(x) == abs(y) == 1
    # near the pass: higher to the north and south, lower to the east and west
    assert round(height(1, -.9), 1) == 1202.9 and round(height(1, -1.1), 1) == 1203.1
    assert round(height(1.1, -1), 1) == 1196.9 and round(height(.9, -1), 1) == 1197.1
    # the puddles
    e = Q(1, 10 ** 5)
    for i in range(-6, 7):
        for j in range(-6, 7):
            x, y = Q(i, 4), Q(j, 4)
            g = ground_arrow(x, y)
            assert abs((ground(x + e, y) - ground(x - e, y)) / (2 * e) - g[0]) < 1e-6 and abs((ground(x, y + e) - ground(x, y - e)) / (2 * e) - g[1]) < 1e-6
            assert ground(x, y) >= -1
            assert ((x - 1) ** 2 + y * y) * ((x + 1) ** 2 + y * y) == ground(x, y) + 1  # Cassini: product of two distances
            assert (g == (0, 0)) == ((x, y) in ((0, 0), (1, 0), (-1, 0)))
    assert ground(1, 0) == ground(-1, 0) == -1 and ground(0, 0) == 0
    assert [pieces(c) for c in (-.6, -.1, .1, .6)] == [2, 2, 1, 1]
    for c in (-.6, 0, .6):
        for k in range(200):
            for r in reach(c, pi * k / 100 + .003):
                x, y = r * cos(pi * k / 100 + .003), r * sin(pi * k / 100 + .003)
                assert isclose(ground(x, y), c, abs_tol=1e-9)
    assert round(sqrt(1 - sqrt(.4)), 2) == .61 and round(sqrt(1 + sqrt(.4)), 2) == 1.28
    assert isclose(ground(sqrt(2), 0), 0, abs_tol=1e-12)
    # the egg
    assert egg(1, 1, 1) == 6 and 1 + 2 + 3 == 6
    for v in ((2, -1, 0), (3, 0, -1)):
        assert 2 * v[0] + 4 * v[1] + 6 * v[2] == 0
    t = Q(1, 10)
    assert egg(1 + 2 * t, 1 - t, 1) == Q(606, 100) and egg(1 + 2 * t / 10, 1 - t / 10, 1) == Q(60006, 10000)
    assert egg(1 + t, 1 + t, 1 + t) == Q(726, 100)
    top = [sqrt((6 - x * x - 2 * y * y) / 3) for x, y in ((1 + 1e-6, 1), (1 - 1e-6, 1), (1, 1 + 1e-6), (1, 1 - 1e-6))]
    assert isclose((top[0] - top[1]) / 2e-6, -1 / 3, rel_tol=1e-6) and isclose((top[2] - top[3]) / 2e-6, -2 / 3, rel_tol=1e-6)
    # the ring of the tale before
    assert [sum(a * b for a, b in zip(r, (1, 0, -1), strict=True)) for r in ((2, 4, 2), (1, 1, 1))] == [0, 0]
    # questions
    assert 1 - 3 == -2 and -1 + 3 == 2

    def f(x, y):
        return x ** 3 - 3 * x - y * y
    assert f(1, 0) == -2 and f(-1, 0) == 2
    assert all(f(-1 + Q(i, 10), Q(j, 10)) < 2 for i in range(-5, 6) for j in range(-5, 6) if (i, j) != (0, 0))
    assert f(1, Q(1, 10)) < -2 < f(1 + Q(1, 10), 0)
    assert egg(0, 1, 0) == 2
    assert isclose(atan2(1, 1), pi / 4)
    print('sums of N2 8.6 are right')
