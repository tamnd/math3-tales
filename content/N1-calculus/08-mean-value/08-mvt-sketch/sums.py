"""The numbers of the tale "The Portrait of a Curve". The program stops at the first false claim."""
from fractions import Fraction as F
from math import isclose, sqrt

ROOT = sqrt(3)


def first(x):
    """The formula on the first poster."""
    return x ** 3 - 3 * x


def first_slope(x):
    return 3 * (x - 1) * (x + 1)


def second(x):
    """The formula on the second poster."""
    return x / (1 + x * x)


def second_slope(x):
    return (1 - x * x) / (1 + x * x) ** 2


def second_bend(x):
    return 2 * x * (x * x - 3) / (1 + x * x) ** 3


def close(f, slope, x, h=1e-4):
    return isclose((f(x + h) - f(x - h)) / 2 / h, slope(x), rel_tol=1e-5, abs_tol=1e-5)


if __name__ == '__main__':
    assert [first(x) for x in (-2, -1, 0, 1, 2)] == [-2, 2, 0, -2, 2]
    assert first(3) == 18 and first(10) == 970 and first(100) == 999700 and first(-10) == -970
    places = [F(k, 8) for k in range(-40, 41)]
    for x in places:
        assert first(-x) == -first(x) and second(-x) == -second(x)
        assert close(first, first_slope, float(x)) and close(first_slope, lambda u: 6 * u, float(x))
        assert (first(x) > 0) == (-ROOT < x < 0 or x > ROOT)
        assert (first_slope(x) > 0) == (abs(x) > 1) and (first_slope(x) < 0) == (abs(x) < 1)
        assert first(x) - (-3 * x) == x ** 3                                  # the gap to the tangent at 0
        assert x == 0 or first(x) == x ** 3 * (1 - F(3) / x ** 2)
        assert close(second, second_slope, float(x)) and close(second_slope, second_bend, float(x))
        assert (second_slope(x) > 0) == (abs(x) < 1)
        assert -2 * x * (1 + x * x) - (1 - x * x) * 4 * x == 2 * x * (x * x - 3)
        assert (second_bend(x) > 0) == (-ROOT < x < 0 or x > ROOT)
        assert abs(second(x)) <= F(1, 2) and (abs(second(x)) == F(1, 2)) == (abs(x) == 1)
        assert second_slope(x) >= F(-1, 8)                                    # the fastest fall is at the root of 3
    assert first_slope(0) == -3 and first(-1) == 2 and first(1) == -2
    assert isclose(second(ROOT), ROOT / 4) and round(second(ROOT), 2) == .43 and isclose(second_slope(ROOT), -1 / 8)
    assert second(10) == 10 / 101 and round(second(10), 3) == .099 and round(second(100), 3) == .01
    assert 1.7 < ROOT < 1.75 and round(.73 * 60) == 44
    # the question about x^4 - 4x^3
    for x in places:
        slope, bend = 4 * x * x * (x - 3), 12 * x * (x - 2)
        assert close(lambda u: u ** 4 - 4 * u ** 3, lambda u: 4 * u * u * (u - 3), float(x), 1e-5)
        assert (slope > 0) == (x > 3) and (bend < 0) == (0 < x < 2) and x ** 4 - 4 * x ** 3 >= -27
    assert 3 ** 4 - 4 * 27 == -27 and 2 ** 4 - 4 * 8 == -16
    print('ok')
