"""The numbers of N2 15.4: the six walls, two halves, six cubes, small cubes, the sticks, the pipe, the volume by the skin."""
from fractions import Fraction
from math import cos, isclose, pi, radians, sin

SIDES = (1, 2, 3)


def spring(x, y, z):
    return (x**3, y**3, z**2)


def div(x, y, z):
    return 3 * x * x + 3 * y * y + 2 * z


def walls(lo, hi):
    """The outflow through the walls east, west, north, south, top, bottom of a box. Each speed is constant on its wall."""
    a = [hi[i] - lo[i] for i in range(3)]
    area = (a[1] * a[2], a[0] * a[2], a[0] * a[1])
    return [sign * spring(*corner)[i] * area[i] for i in range(3) for sign, corner in ((1, hi), (-1, lo))]


SIX = walls((0, 0, 0), SIDES)
SOUTH = walls((0, 0, 0), (1, 1, 3))
NORTH = walls((0, 1, 0), (1, 2, 3))
CUBES = [[sum(walls((0, j, k), (1, j + 1, k + 1))) for k in range(3)] for j in range(2)]


def middles(n):
    """Divergence in the middle of each small cube with the side 1/n times its volume, all added."""
    h = Fraction(1, n)
    x, y, z = ([(i + Fraction(1, 2)) * h for i in range(m * n)] for m in SIDES)
    return sum(div(a, b, c) for a in x for b in y for c in z) * h**3


def slant(angle):
    """Skin over one square centimetre of stick, and the part of the speed along n, if n and the stick make this angle."""
    return 1 / cos(radians(angle)), cos(radians(angle))


if __name__ == '__main__':
    assert SIX == [6, 0, 24, 0, 18, 0] and sum(SIX) == 48
    assert SOUTH == [3, 0, 3, 0, 9, 0] and sum(SOUTH) == 15
    assert NORTH == [3, 0, 24, -3, 9, 0] and sum(NORTH) == 33
    assert CUBES == [[3, 5, 7], [9, 11, 13]] and sum(map(sum, CUBES)) == 48
    for n, value in ((1, 45), (2, 47.25), (10, 47.97)):
        assert float(middles(n)) == value
    # by sticks: the growth of each speed along its stick, times the wall
    assert (1 - 0) * 6 + (8 - 0) * 3 + (9 - 0) * 2 == 48
    print('slants', [(a, round(slant(a)[0], 2), round(slant(a)[1], 2)) for a in (0, 60, 75)])
    assert all(isclose(slant(a)[0] * slant(a)[1], 1) for a in (0, 60, 75))
    # the pipe, radius 2 and height 3: inside, and the three parts of its skin
    n = 400
    inside = sum((3 * r * r * 3 + 9) * r for r in ((i + .5) * 2 / n for i in range(n))) * 2 / n * 2 * pi
    assert isclose(inside, 108 * pi, rel_tol=1e-4)
    lid, bottom = 9 * 4 * pi, 0
    h = 2 * pi / n
    mantle = sum((2 * cos(t))**3 * cos(t) + (2 * sin(t))**3 * sin(t) for t in (k * h for k in range(n))) * h * 2 * 3
    assert isclose(mantle, 72 * pi) and isclose(lid + bottom + mantle, 108 * pi)
    # the volume by the skin
    for a in (1, 2.5):
        assert isclose(a * 4 * pi * a * a / 3, 4 / 3 * pi * a**3)
    assert (1 * 6 + 2 * 3 + 3 * 2) / 3 == 6                 # the box 1 x 2 x 3, flow of (x, y, z) through its skin
    # a leap: speed 0 below the height 1 and 5 above it
    assert 5 * 2 == 10
    # think about it: (xy, yz, zx) on the unit cube, and the tent with the corners 0, e1, e2, e3
    m = 60
    assert isclose(sum(((i + .5) / m + (j + .5) / m + (k + .5) / m) for i in range(m) for j in range(m) for k in range(m)) / m**3, 1.5)
    assert isclose((1 / 3**.5) * (3**.5 / 2) / 3, 1 / 6)
    print('15.4 ok')
