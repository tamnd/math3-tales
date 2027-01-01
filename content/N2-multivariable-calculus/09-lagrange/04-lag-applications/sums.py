"""The numbers of N2 9.4: the box in the egg, the well beside the stream and the round path in the hollow."""
from fractions import Fraction as F
from math import cos, isclose, pi, sin, sqrt

EGG = (2, 1.5, 1)  # half of its length, width and height in metres
SHARES = [(F(8, 10), F(1, 10), F(1, 10)), (F(6, 10), F(3, 10), F(1, 10)), (F(1, 2), F(1, 4), F(1, 4)), (F(1, 3), F(1, 3), F(1, 3))]


def corner(shares):
    return tuple(a * sqrt(s) for a, s in zip(EGG, shares, strict=True))


def volume(shares):
    x, y, z = corner(shares)
    return 8 * x * y * z


def distance(x):
    """From the well at (0, 2) to the place (x, x^2) of the stream."""
    return sqrt(x * x + (x * x - 2) ** 2)


def hollow(x, y):
    return 5 * x * x + 4 * x * y + 2 * y * y


NEAR = sqrt(1.5)
LONG = (2 / sqrt(5), 1 / sqrt(5))
SHORT = (1 / sqrt(5), -2 / sqrt(5))

if __name__ == '__main__':
    assert [round(volume(s), 2) for s in SHARES] == [2.15, 3.22, 4.24, 4.62]
    for s in SHARES:
        assert sum(s) == 1 and isclose(volume(s), 24 * sqrt(s[0] * s[1] * s[2]))
        assert isclose(sum((x / a) ** 2 for x, a in zip(corner(s), EGG, strict=True)), 1)
    assert [round(2 * x, 2) for x in corner(SHARES[3])] == [2.31, 1.73, 1.15] and [round(2 * x, 2) for x in corner(SHARES[0])] == [3.58, .95, .63]
    whole = 4 / 3 * pi * EGG[0] * EGG[1] * EGG[2]
    assert round(whole, 2) == 12.57 and isclose(volume(SHARES[3]) / whole, 2 / (sqrt(3) * pi)) and round(volume(SHARES[3]) / whole, 3) == .368
    best = max((i * j * (60 - i - j), i, j) for i in range(1, 60) for j in range(1, 60 - i))
    assert best == (8000, 20, 20)
    # the well and the stream
    assert distance(0) == 2 and round(distance(1), 3) == 1.414 and round(distance(NEAR), 3) == 1.323 and round(distance(1.5), 3) == 1.521
    assert isclose(distance(NEAR), sqrt(7) / 2) and round(NEAR, 3) == 1.225
    assert all(distance(k / 100) >= distance(NEAR) - 1e-12 for k in range(-300, 301)) and all(distance(k / 100) < 2 for k in range(1, 100))
    for x in (F(-3, 2), F(1, 3), F(7, 4)):
        assert x * x + (x * x - 2) ** 2 == x ** 4 - 3 * x * x + 4 == (x * x - F(3, 2)) ** 2 + F(7, 4)
    assert isclose(NEAR * 1 + (NEAR ** 2 - 2) * 2 * NEAR, 0, abs_tol=1e-12)  # the pipe is square to the stream, whose direction is (1, 2x)
    # the round path
    for (x, y), number in ((LONG, 6), (SHORT, 1)):
        assert isclose(x * x + y * y, 1) and isclose(5 * x + 2 * y, number * x) and isclose(2 * x + 2 * y, number * y) and isclose(hollow(x, y), number)
    values = [hollow(cos(k * pi / 1800), sin(k * pi / 1800)) for k in range(3600)]
    assert round(max(values), 4) == 6 and round(min(values), 4) == 1
    assert [hollow(1, 0), hollow(0, 1), round(hollow(sqrt(.5), sqrt(.5)), 2)] == [5, 2, 5.5]
    assert all((5 - n) * (2 - n) - 4 == n * n - 7 * n + 6 for n in range(9)) and [n for n in range(9) if n * n - 7 * n + 6 == 0] == [1, 6]
    print('ok')
