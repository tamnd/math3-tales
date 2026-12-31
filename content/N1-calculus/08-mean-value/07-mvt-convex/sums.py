"""The numbers of the tale "The Rope That Sags". The program stops at the first false claim."""
from fractions import Fraction as F
from math import sqrt

TROUSERS = F(11, 10)  # metres from the line down to the ends of the legs


def rope(x):
    """The height of the line in metres, x metres from the left hook."""
    return x * x / 4 - x / 2 + 1


def rope_slope(x):
    return x / 2 - F(1, 2)


def stick(x):
    """The height of a straight stick from hook to hook."""
    return 1 + x / 4


def chord(f, a, b):
    return (f(b) - f(a)) / (b - a)


if __name__ == '__main__':
    assert [rope(F(x)) for x in range(4)] == [1, F(3, 4), 1, F(7, 4)]
    assert [stick(F(x)) for x in range(4)] == [1, F(5, 4), F(3, 2), F(7, 4)]
    third = F(1, 3)
    assert third * 0 + (1 - third) * 3 == 2 and third * rope(F(0)) + (1 - third) * rope(F(3)) == F(3, 2)
    assert stick(F(2)) - TROUSERS == F(4, 10) and rope(F(2)) - TROUSERS == F(-1, 10)
    assert [chord(rope, F(a), F(b)) for a, b in ((0, 1), (1, 2), (2, 3), (0, 2), (0, 3))] == [F(-1, 4), F(1, 4), F(3, 4), 0, F(1, 4)]
    places = [F(k, 7) for k in range(-10, 40)]
    for i, a in enumerate(places):
        for j in range(i + 2, len(places), 3):
            b = places[j]
            z = places[(i + j) // 2]
            t = (b - z) / (b - a)
            assert rope(z) < t * rope(a) + (1 - t) * rope(b)
            assert chord(rope, a, z) < chord(rope, a, b) < chord(rope, z, b)
        for c in places:
            assert rope(a) >= rope(c) + rope_slope(c) * (a - c)
    assert rope_slope(F(0)) == F(-1, 2) and rope_slope(F(3)) == 1
    assert rope(F(2)) + rope_slope(F(2)) * 1 == F(3, 2) and rope(F(2)) + rope_slope(F(2)) * -2 == 0
    assert all(rope(x) >= rope(F(1)) for x in places)
    for k in range(1, 200):                                                   # the table of the signs
        x, h = k / 20, 1e-3
        assert (1 / (x + h) + 1 / (x - h) - 2 / x) > 0 > sqrt(x + h) + sqrt(x - h) - 2 * sqrt(x)
        assert abs((1 / (x + h) + 1 / (x - h) - 2 / x) / h / h - 2 / x ** 3) < .02 / x ** 5
    # the cakes, in centimetres
    assert 20 ** 2 + 40 ** 2 == 2000 and 2 * 30 ** 2 == 1800
    a, b, c = 10, 20, 60
    assert F(a + b + c, 3) == 30 and F(a * a + b * b + c * c, 3) == F(4100, 3)
    assert 15 ** 2 == 225 < F(a * a + b * b, 2) == 250 and F(2, 3) * 15 + F(1, 3) * 60 == 30
    assert 900 < F(2, 3) * 225 + F(1, 3) * 3600 == 1350 < F(2, 3) * 250 + F(1, 3) * 3600 == F(4100, 3)
    assert rope(F(1)) == F(3, 4) and rope(F(2)) + rope_slope(F(2)) * -1 == F(1, 2)
    # question 4: the hill, 3 km up at 2 km/h and 3 km down at 6 km/h
    assert F(3, 2) + F(3, 6) == 2 and F(6, 2) == 3 and (F(1, 2) + F(1, 6)) / 2 == F(1, 3) > F(1, 4)
    assert rope(F(5, 2)) == F(21, 16) and round(float(rope(F(5, 2)) - TROUSERS), 2) == .21
    # the questions
    for k in range(-40, 41):
        x, h = F(k, 10), F(1, 100)
        bend = ((x + h) ** 3 - 3 * (x + h)) + ((x - h) ** 3 - 3 * (x - h)) - 2 * (x ** 3 - 3 * x)
        assert (bend > 0) == (x > 0) and (bend < 0) == (x < 0)
        assert (x + h) ** 4 + (x - h) ** 4 - 2 * x ** 4 > 0
    print('ok')
