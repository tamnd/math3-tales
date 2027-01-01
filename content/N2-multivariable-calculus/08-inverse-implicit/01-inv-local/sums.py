"""The numbers of N2 8.1: the two chalked numbers of a rock, its twin, and the table of four slopes."""
from fractions import Fraction as F
from math import cos, hypot, pi, sin, sqrt
from random import Random

ALICE, OLIVER = (F(1), F(1, 2)), (F(-1), F(-1, 2))


def chalk(x, y):
    """The two numbers of the place x east and y north."""
    return x * x - y * y, 2 * x * y


def slopes(x, y):
    return (2 * x, -2 * y), (2 * y, 2 * x)


def det(a):
    return a[0][0] * a[1][1] - a[0][1] * a[1][0]


def inverse(a):
    d = det(a)
    return (a[1][1] / d, -a[0][1] / d), (-a[1][0] / d, a[0][0] / d)


def times(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2)) for i in range(2))


def back(u, v):
    """Both places with the numbers u and v, from x^2 + y^2 = sqrt(u^2 + v^2)."""
    r = hypot(u, v)
    x, y = sqrt((r + u) / 2), sqrt(max(r - u, 0) / 2)
    y = -y if v < 0 else y
    return (x, y), (-x, -y)


NUMBERS = chalk(*ALICE)
TABLE = slopes(*ALICE)
TURNED = inverse(TABLE)
FAR = sqrt(5) / 2  # from the pole to Alice's rock
NEIGHBOURS = {p: chalk(*p) for p in ((F(11, 10), F(1, 2)), (F(1), F(3, 5)), (F(9, 10), F(1, 2)), (F(1), F(2, 5)))}
ROUND = [(k, (cos(k * pi / 4), sin(k * pi / 4)), chalk(cos(k * pi / 4), sin(k * pi / 4))) for k in range(5)]

if __name__ == '__main__':
    assert NUMBERS == chalk(*OLIVER) == (F(3, 4), 1)
    assert NUMBERS[0] ** 2 + NUMBERS[1] ** 2 == F(25, 16) and F(5, 4) ** 2 == F(25, 16)
    assert (F(5, 4) + F(3, 4)) / 2 == 1 and (F(5, 4) - F(3, 4)) / 2 == F(1, 4)
    assert all(abs(a - b) < 1e-12 for a, b in zip(back(.75, 1)[0], ALICE, strict=False))
    assert list(NEIGHBOURS.values()) == [(F(96, 100), F(11, 10)), (F(64, 100), F(12, 10)), (F(56, 100), F(9, 10)), (F(84, 100), F(8, 10))]
    assert TABLE == ((2, -1), (1, 2)) and det(TABLE) == 5
    assert TURNED == ((F(2, 5), F(1, 5)), (F(-1, 5), F(2, 5))) and times(TURNED, TABLE) == ((1, 0), (0, 1))
    # the slopes a second way: a small step in place of a derivative
    e = 1e-6
    for j, (h, k) in enumerate(((e, 0), (0, e))):
        for i in range(2):
            assert abs((chalk(1 + h, .5 + k)[i] - chalk(1 - h, .5 - k)[i]) / (2 * e) - TABLE[i][j]) < 1e-8
    step = [a - b for a, b in zip(chalk(F(11, 10), F(1, 2)), NUMBERS, strict=False)]
    assert step == [F(21, 100), F(1, 10)]
    assert abs(FAR - 1.118) < 1e-3
    rng = Random(81)
    for _ in range(2000):
        x, y = rng.uniform(-2, 2), rng.uniform(-2, 2)
        u, v = chalk(x, y)
        assert abs(u * u + v * v - (x * x + y * y) ** 2) < 1e-9
        assert min(hypot(a - x, b - y) for a, b in back(u, v)) < 1e-6
        # no twin in a disc that does not reach the pole
        r, a = FAR * rng.random() ** .5, rng.uniform(0, 2 * pi)
        p = (1 + r * cos(a), .5 + r * sin(a))
        assert hypot(p[0] + 1, p[1] + .5) >= FAR - 1e-12
    for (_, _, n), want in zip(ROUND, ((1, 0), (0, 1), (-1, 0), (0, -1), (1, 0)), strict=False):
        assert all(abs(a - b) < 1e-12 for a, b in zip(n, want, strict=False))
    assert abs(ROUND[1][1][0] - .71) < .005
    assert F(1, 10) ** 3 == F(1, 1000) and F(1, 100) ** 3 == F(1, 10 ** 6)
    # the exercises: (x + y, xy) at (1, 2) and (2, 1), and a table that is turned round
    assert (1 + 2, 1 * 2) == (2 + 1, 2 * 1) == (3, 2)
    assert inverse(((F(1), F(2)), (F(3), F(4)))) == ((-2, 1), (F(3, 2), F(-1, 2)))
    print('sums of N2 8.1 are right')
