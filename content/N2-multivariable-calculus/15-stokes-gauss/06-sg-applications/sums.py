"""The numbers of N2 15.6: the eight streams, a day of water, heat in a wall, and the pull of a heavy ball."""
from fractions import Fraction
from math import isclose, pi

STONES = [(4, 0), (7, 1), (9, 4), (8, 7), (5, 9), (2, 8), (0, 5), (1, 2)]
STREAMS = [100, 80, -60, 90, 150, 70, 60, 50]              # litres a second, out is plus
OUT = sum(STREAMS)
STORIES = [(540, 0), (0, -540), (900, 0), (340, -200)]     # springs minus swallow holes, and change of the amount inside


def area(points):
    return sum(a * d - c * b for (a, b), (c, d) in zip(points, points[1:] + points[:1], strict=True)) / 2


def middle(t):
    """Heat in minus heat out for the middle of three layers, with one unit for each degree of difference."""
    return (t[0] - t[1]) + (t[2] - t[1])


def pull(r, a=1, mass=1):
    """The pull of an even ball with the radius a at the distance r: only the mass nearer to the middle counts."""
    return Fraction(mass) * min(Fraction(r) / a, 1)**3 / Fraction(r)**2


if __name__ == '__main__':
    assert area(STONES) == 55 and OUT == 540 and len(STREAMS) == 8
    day = OUT * 86400
    assert day == 46_656_000                               # litres
    print('lake of one square kilometre, cm a day', round(day / 1000 / 1e6 * 100, 1))
    assert round(day / 1000 / 1e6 * 100, 1) == 4.7
    assert 900 - 360 == 540 and all(source - change == 540 for source, change in STORIES if source != 900)
    # heat: three layers of a wall with 10, 30 and 80 degrees
    assert middle((10, 30, 80)) == 30 == 10 - 2 * 30 + 80 and middle((10, 45, 80)) == 0
    # the same with small steps: T = x^2 in the middle of a layer has the second derivative 2
    h = 1e-3
    assert isclose(((1 + h)**2 - 2 + (1 - h)**2) / h**2, 2, rel_tol=1e-6)
    # T = x^3 at 2 with the step 0.1: the neighbours minus twice the middle, divided by the square of the step, is 6x
    low, high, step = Fraction(19, 10)**3, Fraction(21, 10)**3, Fraction(1, 10)
    assert (low, high) == (Fraction(6859, 1000), Fraction(9261, 1000)) and (low - 16 + high) / step**2 == 12 == 6 * 2
    # the ball: outside as from one point, inside in proportion to r
    assert [pull(r) for r in (1, 2, 3)] == [1, Fraction(1, 4), Fraction(1, 9)] and pull(Fraction(1, 2)) == Fraction(1, 2)
    for r in (Fraction(1, 2), 1, 2):                       # flux through the globe: 4 pi times the mass inside
        assert pull(r) * r * r == min(Fraction(r), 1)**3
    # inside an even ball: the field -(x, y, z) has the divergence -3, and 4 pi times the density 3/(4 pi) is 3
    assert isclose(4 * pi * 3 / (4 * pi), 3)
    print('15.6 ok')
