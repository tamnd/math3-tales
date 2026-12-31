"""The numbers of the tale "The Cat Who Never Moved". The program stops at the first false claim."""
from fractions import Fraction as F

SILL = 3  # metres from the mat to the window sill


def pair(t):
    """The way in metres after t minutes of a sledge that starts slowly: 30 t^2 for the first five minutes, then 300 metres a minute."""
    return 30 * t * t if t <= 5 else 750 + 300 * (t - 5)


def cubic(x):
    return x * x * x / 3 - x * x - 3 * x


def cubic_slope(x):
    return x * x - 2 * x - 3


def bern(x, n):
    return (1 + x) ** n - 1 - n * x


if __name__ == '__main__':
    assert F(SILL, 1) / 1 == 3                                                 # metres an hour from ten to eleven
    assert 60 * 5 == 300 and (pair(5) - pair(4.9999)) / .0001 > 299            # the speed 60 t reaches 300 without a jump
    h = 1e-6
    for k in range(-60, 90):
        x = k / 10
        assert abs((cubic(x + h) - cubic(x - h)) / (2 * h) - cubic_slope(x)) < 1e-6
        assert abs(cubic_slope(x) - (x + 1) * (x - 3)) < 1e-9
    assert cubic(F(-1)) == F(5, 3) and cubic(F(3)) == -9
    assert [cubic_slope(x) for x in (-2, 0, 4)] == [5, -3, 5]
    grid = [k / 100 for k in range(-500, 801)]
    for a, b in zip(grid, grid[1:], strict=False):
        up = cubic(b) > cubic(a)
        assert up == (b <= -1 or a >= 3)
        assert b ** 3 > a ** 3                                                 # strictly increasing, with the slope 0 at 0
    assert abs(1.01 ** 100 - 2.7048) < 1e-4 and 1 + 100 * F(1, 100) == 2
    for n in range(1, 12):
        assert all(bern(F(k, 20), n) >= 0 for k in range(-19, 80))
    assert (1 - 3) ** 5 < 1 - 5 * 3 and (1 - 4) ** 3 < 1 - 3 * 4               # far below -1 it can fail
    assert (1 + F(-1, 2)) ** 3 == F(1, 8) and 1 - F(3, 2) == F(-1, 2)
    assert 8 * 5 == 40 and 8 * 15 * 60 == 7200 and 7200 / 2 == 3600
    # the questions
    assert all(3 * (k / 10) ** 2 + 1 > 0 for k in range(-50, 51))
    assert (-2) ** 3 + 24 == 16 and 2 ** 3 - 24 == -16 and 3 * 4 - 12 == 0
    assert 3 * 1 - 12 < 0 < 3 * 9 - 12
    assert 0 + 0 + 3 == 3
    print('ok')
