"""The numbers of the workshop of N2 Chapter 11: the small square on the paper, the rings of coins, the runners, and the puzzles."""
from fractions import Fraction as F
from math import asin, exp, floor, pi, sqrt


def place(u, v):
    return u * u - v * v, 2 * u * v


def factor(u, v):
    return 4 * u * u + 4 * v * v


def mesh(u, v, side=.2, n=40):
    """The real area on the ice of the small square with the middle (u, v), by the corners of a fine line round it."""
    h = side / 2
    a = [(u - h + side * i / n, v - h) for i in range(n)] + [(u + h, v - h + side * i / n) for i in range(n)]
    a += [(u + h - side * i / n, v + h) for i in range(n)] + [(u - h, v + h - side * i / n) for i in range(n)]
    p = [place(*q) for q in a]
    return sum(p[i - 1][0] * p[i][1] - p[i][0] * p[i - 1][1] for i in range(len(p))) / 2


def coins(k):
    """How many coins fit on the circle with the radius of k coins (the coin in the middle is ring 0). The size 1 is the width of a coin."""
    return 1 if k == 0 else floor(pi / asin(1 / (2 * k)) + 1e-9)


def middle(f, a, b, n=20000):
    w = (b - a) / n
    return w * sum(f(a + (i + .5) * w) for i in range(n))


if __name__ == '__main__':
    # first experiment
    assert factor(1, 1) == 8 and factor(1.5, .5) == 10 == factor(.5, 1.5) and round(sqrt(2.5), 2) == 1.58
    for u, v in ((1, 1), (1.5, .5), (1.2, .7)):
        assert abs(mesh(u, v) - (factor(u, v) * .04 + 2 / 3 * .2 ** 4)) < 1e-4
        assert abs(sqrt(sum(c * c for c in place(u, v))) * 4 - factor(u, v)) < 1e-12
    assert round(mesh(1.5, .5), 3) == .401 and round(2 / 3 * .2 ** 2, 3) == .027 and place(1.5, .5) == (2, 1.5) and place(.5, 1.5) == (-2, 1.5)
    # second experiment
    assert [coins(k) for k in range(5)] == [1, 6, 12, 18, 25] and [round(2 * pi * k, 1) for k in range(1, 5)] == [6.3, 12.6, 18.8, 25.1]
    assert [round(pi / asin(1 / (2 * k)), 2) for k in range(1, 5)] == [6, 12.43, 18.76, 25.07]
    assert round(2 * asin(1 / 8) * 180 / pi, 2) == 14.36 and coins(5) == 31 and round(10 * pi, 1) == 31.4
    assert sum(coins(k) for k in range(5)) == 62 and sum(coins(k) for k in range(4)) == 37
    # the puzzles
    w = .01
    spots = [(-1 + (i + .5) * w, -3 + (j + .5) * w) for i in range(500) for j in range(500)]
    slow = w * w * sum((x + y) / 10 for x, y in spots if 0 < x + y < 2 and 0 < x - y < 4)
    assert abs(1 * -1 - 1 * 1) == 2 and F(1, 10) * F(2 ** 2, 2) * 4 == F(4, 5) and abs(slow - .4) < .01
    assert abs(middle(lambda r: r, 0, 3) * 3 * pi - 13.5 * pi) < 1e-6
    assert 30 ** 2 / 10 ** 2 == 9 and round(10 * sqrt(8), 1) == 28.3 and round(30 - 10 * sqrt(8), 1) == 1.7 and abs(pi * (900 - 800) - pi * 100) < 1e-9
    assert abs(2 * pi * middle(lambda r: r * r, 0, 2) - 16 * pi / 3) < 1e-6 and round(16 * pi / 3, 2) == 16.76 and round(4 * pi, 2) == 12.57
    assert round(4 / 3, 2) == 1.33
    for n in (1, 2, 3, 4, 10):
        assert abs(middle(lambda s: s ** n, 0, 1) / middle(lambda s: s ** (n - 1), 0, 1) - n / (n + 1)) < 1e-6
    assert round(10 / 11, 2) == .91 and sqrt(9) == 3 and 2 ** 9 == 512
    n, far = 400, 8
    mids = [-far + (i + .5) * 2 * far / n for i in range(n)]
    for q in (lambda x, y: x * x + 4 * y * y, lambda x, y: x * x + 2 * x * y + 5 * y * y):
        assert abs(sum(exp(-q(x, y)) for x in mids for y in mids) * (2 * far / n) ** 2 - pi / 2) < 1e-4
    assert (lambda x, y: x * x + 4 * x * y + y * y)(1, -1) == -2
    # the globe with the hole: radius 5 and 3, radius 13 and 12, both against a globe with the same height
    hole = lambda R, a: 2 * pi * middle(lambda r: 2 * sqrt(R * R - r * r) * r, a, R)
    assert abs(hole(5, 3) - 4 / 3 * pi * 4 ** 3) < .01 and round(4 / 3 * pi * 64) == 268 and abs(hole(sqrt(160), 12) - 4 / 3 * pi * 64) < .02
    print('ok')
