"""The numbers of the tale "The Fine without a Witness". The program stops at the first false claim."""
from fractions import Fraction as F
from math import sqrt

# minute and speed in kilometres an hour; between two of them the speed changes evenly
DRIVE = [(0, F(0)), (4, F(27)), (10, F(27)), (13, F(0)), (14, F(-27, 2)), (15, F(0)), (19, F(27)), (26, F(27)), (30, F(0))]
METRES = F(1000, 60)  # metres in a minute at one kilometre an hour


def speed(m):
    for (a, u), (b, v) in zip(DRIVE, DRIVE[1:], strict=False):
        if a <= m <= b:
            return u + (v - u) * (F(m) - a) / (b - a)
    raise ValueError(m)


def way(m):
    """Metres from the first post after m minutes."""
    total = F(0)
    for (a, u), (b, _) in zip(DRIVE, DRIVE[1:], strict=False):
        if m <= a:
            break
        end = min(F(m), F(b))
        total += (end - a) * (u + speed(end)) / 2 * METRES
    return total


def even(m):
    return 300 * F(m)


def gap(m):
    return way(m) - even(m)


def meetings():
    """The minutes at which the speed is 18."""
    found = []
    for (a, u), (b, v) in zip(DRIVE, DRIVE[1:], strict=False):
        if (u - 18) * (v - 18) < 0:
            found.append(a + (18 - u) * (b - a) / (v - u))
    return found


EIGHTEEN = meetings()


def east(t):
    """Kilometres to the east after t hours of the walk."""
    return 3 * t - t * t


def north(t):
    return t


if __name__ == '__main__':
    assert F(9) / F(1, 2) == 18 and 18 - 15 == 3 and 18 * METRES == 300
    assert [way(m) for m in (0, 4, 10, 13, 14, 15, 19, 26, 30)] == [0, 900, 3600, 4275, F(8325, 2), 4050, 4950, 8100, 9000]
    assert [gap(m) for m in (0, 4, 10, 13, 15, 19, 26, 30)] == [0, -300, 600, 375, -450, -750, 300, 0]
    assert (way(14), even(14), gap(14), speed(14)) == (F(8325, 2), 4200, F(-75, 2), F(-27, 2)) and way(13) - way(15) == 225
    assert 15 * F(1, 2) == F(15, 2) < 9                                      # never above 15: at most 7.5 km
    assert EIGHTEEN == [F(8, 3), 11, F(53, 3), F(82, 3)]                      # 2:40, 11:00, 17:40, 27:20
    assert all(speed(m) == 18 for m in EIGHTEEN)
    assert max(speed(F(k, 10)) for k in range(301)) == 27 and min(speed(F(k, 10)) for k in range(301)) == F(-27, 2)
    for m in EIGHTEEN:                                                       # the gap turns there
        a, b, c = gap(m - F(1, 100)), gap(m), gap(m + F(1, 100))
        assert (b - a) * (c - b) < 0
    assert (10 + 26) / 2 == 18
    # the root
    f = sqrt
    assert (f(4) - f(0)) / 4 == .5 and 1 / (2 * f(1)) == .5
    assert 10 + 1 / 22 < sqrt(101) < 10 + 1 / 20 and round(10 + 1 / 22, 4) == 10.0455 and round(sqrt(101), 5) == 10.04988
    assert 10 ** 2 < 101 < 11 ** 2 and 10.045 ** 2 < 101 < 10.05 ** 2
    # the walk
    assert (east(0), north(0), east(2.5), north(2.5)) == (0, 0, 1.25, 2.5)
    assert 3 - 2 * 1.25 == .5 and 1.25 / 2.5 == .5 and east(1.25) == 2.1875
    assert 2.5 / 1.25 == 2 and 2 * (3 - 2 * 1.25) == 1                       # Cauchy: north by east, for the walk and for the speeds
    h = [2 * east(k / 100) - north(k / 100) for k in range(251)]
    assert h[0] == h[250] == 0 and max(h) == h[125]                          # farthest from the beeline
    # the questions
    assert (3 ** 3 - 0) / 3 == 9 and abs(3 * sqrt(3) ** 2 - 9) < 1e-12
    assert 100 / (70 / 60) > 85.7 and 100 / (70 / 60) < 85.8
    assert (1 - 0) * 3 * F(2, 3) ** 2 == (1 - 0) * 2 * F(2, 3) and 3 * (1 / sqrt(3)) ** 2 - 1 < 1e-12 and round(1 / sqrt(3), 2) == .58
    print('ok')
