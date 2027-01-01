"""The numbers of N2 1.4: the washed map, how far it stretches, and where such a number is missing."""
from math import atan2, cos, degrees, dist, hypot, isclose, pi, radians, sin, sqrt

G = (1 + sqrt(5)) / 2
ANGLES = (0, 45, 58.28, 90, 148.28)
ROAD = (3, 4)


def wash(x, y):
    """The upper bar slides to the east: each place goes east by as much as it lies north."""
    return x + y, y


def unwash(x, y):
    return x - y, y


def stretch(deg):
    return hypot(*wash(cos(radians(deg)), sin(radians(deg))))


def huts(load):
    """Four huts, and each writes down the sum of the four loads."""
    return (sum(load),) * 4


if __name__ == '__main__':
    assert wash(1, 0) == (1, 0) and wash(0, 1) == (1, 1) and wash(*ROAD) == (7, 4)
    assert round(hypot(7, 4), 2) == 8.06 and round(hypot(7, 4) / 5, 3) == 1.612
    assert round(sqrt(2), 3) == 1.414 and round(sqrt(5 / 2), 3) == 1.581 and isclose(stretch(45), sqrt(5 / 2))
    assert [round(stretch(a), 3) for a in ANGLES] == [1, 1.581, 1.618, 1.414, .618]
    # the largest is G, by trying and by the two reasons of the tale
    tried = [stretch(k / 100) for k in range(36000)]
    assert isclose(max(tried), G, rel_tol=1e-8) and isclose(min(tried), 1 / G, rel_tol=1e-6)
    assert isclose(1 + G, G * G) and round(G, 3) == 1.618 and round(1 / G, 3) == .618 and round(degrees(atan2(G, 1)), 1) == 58.3
    assert isclose(dist(wash(1, G), (G * G, G)), 0, abs_tol=1e-12) and isclose(hypot(*wash(1, G)) / hypot(1, G), G)
    for x in range(-4, 5):
        for y in range(-4, 5):
            assert isclose(G**2 * (x * x + y * y) - (x + y)**2 - y * y, G * (x - y / G)**2, abs_tol=1e-9)
            assert isclose(hypot(*unwash(*wash(x, y))), hypot(x, y))
    # the cheap number
    assert round(sqrt(1 + 1 + 0 + 1), 3) == 1.732 and max(tried) < sqrt(3)
    # back again
    back = max(hypot(*unwash(cos(k / 1000), sin(k / 1000))) for k in range(6284))
    assert isclose(back, G, rel_tol=1e-6) and round(G * G, 3) == 2.618
    assert round(8.06 / G, 2) == 4.98 and round(8.06 * G, 1) == 13.0
    # the area is kept, and the longest and the shortest stand at a right angle before and after
    assert isclose(G * (1 / G), 1) and isclose(G**2 - 1, G) and isclose(G**2 - 2, 1 / G)
    one, two = (1, G), (-G, 1)
    for a, b in ((one, two), (wash(*one), wash(*two))):
        assert isclose(a[0] * b[0] + a[1] * b[1], 0, abs_tol=1e-12)
    assert isclose(hypot(*wash(*two)) / hypot(*two), 1 / G)
    # four huts
    assert huts((1, 1, 1, 1)) == (4, 4, 4, 4) and hypot(1, 1, 1, 1) == 2 and hypot(4, 4, 4, 4) == 8 and sqrt(16) == 4
    # waves of height 1: with k waves on a length of 1 the steepest place is 2 pi k
    for k in (1, 2, 5):
        steps = 200000
        steep = max((sin(2 * pi * k * (i + 1) / steps) - sin(2 * pi * k * i / steps)) * steps for i in range(0, steps, 7))
        assert isclose(steep, 2 * pi * k, rel_tol=1e-4)
    assert [round(2 * pi * k, 1) for k in (1, 2, 5)] == [6.3, 12.6, 31.4]
    # the questions
    assert max(hypot(3 * cos(k / 1000), 5 * sin(k / 1000)) for k in range(6284)) < 5.0000001
    a = max(hypot(cos(k / 1000) + 2 * sin(k / 1000), 2 * cos(k / 1000) + sin(k / 1000)) for k in range(6284))
    assert isclose(a, 3, rel_tol=1e-6) and round(sqrt(1 + 4 + 4 + 1), 2) == 3.16
    print('ok')
