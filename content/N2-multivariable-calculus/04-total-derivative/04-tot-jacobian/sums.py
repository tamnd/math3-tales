"""The numbers of tale 4.4: the rubber cloth on the round table, its four numbers at (1.5, 0.6), the price of a square, and the parcel."""
from fractions import Fraction as F
from math import cos, hypot, pi, sin

PLACE = 1.5, .6
RADIUS = 2


def table(r, a):
    """The place on the table, in feet, of the crossing (r, a) of the cloth."""
    return r * cos(a), r * sin(a)


def four(r, a):
    """The matrix of the cloth at (r, a), row by row."""
    return (cos(a), -r * sin(a)), (sin(a), r * cos(a))


def times(m, h, k):
    return tuple(row[0] * h + row[1] * k for row in m)


def step(h, k, at=PLACE):
    """The true step on the table, the step of the four numbers, the gap, and the gap divided by the distance."""
    a, b = table(*at), table(at[0] + h, at[1] + k)
    true, flat = (b[0] - a[0], b[1] - a[1]), times(four(*at), h, k)
    gap = hypot(true[0] - flat[0], true[1] - flat[1])
    return true, flat, gap, gap / hypot(h, k)


def determinant(m):
    return m[0][0] * m[1][1] - m[0][1] * m[1][0]


def piece(r, side):
    """The exact area of the crooked piece from r to r + side with the angle side: the piece of a ring."""
    r, side = F(str(r)), F(str(side))
    return side * ((r + side) ** 2 - r ** 2) / 2


STRIP = [(r, piece(r, '.1'), piece(r, '.1') / F('.01')) for r in (0, .5, 1, 1.5, 1.9)]


def parcel(x, y, z):
    """The volume and the postal number of a parcel."""
    return x * y * z, x * x + z


if __name__ == '__main__':
    def near(a, b, digits):
        assert all(abs(u - v) < .5001 * 10 ** -digits for u, v in zip(a, b, strict=True)), (a, b)

    near(table(*PLACE), (1.238, .847), 3)
    near([q for row in four(*PLACE) for q in row], (.825, -.847, .565, 1.238), 3)
    near([*step(.1, 0)[0], *step(.1, 0)[1], step(.1, 0)[2]], (.0825, .0565, .0825, .0565, 0), 4)
    near([*step(0, .1)[0], *step(0, .1)[1], *step(0, .1)[2:]], (-.0907, .1194, -.0847, .1238, .0075, .075), 4)
    near([*step(.1, .1)[0], *step(.1, .1)[1], step(.1, .1)[2]], (-.0143, .1838, -.0022, .1803, .0126), 4)
    near([step(.1, .1)[3], step(.01, .01)[3]], (.089, .0088), 3)
    near([*step(.01, .01)[0], *step(.01, .01)[1]], (-.00033, .01807, -.00022, .01803), 5)
    near([step(.01, .01)[2], step(.01, .01)[3]], (.000125, .00885), 5)
    # the four numbers once more, from small steps on both sides
    for j, (h, k) in enumerate(((1e-6, 0), (0, 1e-6))):
        for i in (0, 1):
            there, back = table(PLACE[0] + h, PLACE[1] + k)[i], table(PLACE[0] - h, PLACE[1] - k)[i]
            assert abs((there - back) / 2e-6 - four(*PLACE)[i][j]) < 1e-8
    # the determinant is r, and the exact factor of a square is the radius at its middle
    for r in (0, .5, 1, 1.5, 2):
        for a in (0, .6, 2, 5):
            assert abs(determinant(four(r, a)) - r) < 1e-12
    for r in (0, .5, 1, 1.5, 1.9):
        for side in ('.1', '.01'):
            assert piece(r, side) / F(side) ** 2 == F(str(r)) + F(side) / 2
    assert [float(q[1]) for q in STRIP] == [.0005, .0055, .0105, .0155, .0195]
    assert [float(q[2]) for q in STRIP] == [.05, .55, 1.05, 1.55, 1.95]
    assert piece(1.5, '.01') == F('.0001505')
    # the piece as a part of the whole ring
    assert abs(.1 / (2 * pi) * (pi * 1.6 ** 2 - pi * 1.5 ** 2) - .0155) < 1e-12
    # the same area as many thin slices
    n = 400
    assert abs(sum((1.5 + .1 * (i + .5) / n) * .1 / n * .1 for i in range(n)) - .0155) < 1e-12
    # the strip with four large squares
    assert [float(piece(r, '.5') / F('.25')) for r in (0, .5, 1, 1.5)] == [.25, .75, 1.25, 1.75]
    # the whole cloth and the whole table
    assert abs(RADIUS * 2 * pi - pi * RADIUS ** 2) < 1e-12
    # the square of question 2
    assert piece(1, '.15') == F('.0241875') and F('.15') ** 2 == F('.0225')
    # the parcel at (1, 2, 3)
    t, at = F(1, 10 ** 6), (F(1), F(2), F(3))
    rows = [[(parcel(*[q + t * (j == i) for i, q in enumerate(at)])[m] - parcel(*at)[m]) / t for j in range(3)] for m in range(2)]
    assert parcel(*at) == (6, 4) and [[round(q) for q in row] for row in rows] == [[6, 3, 2], [2, 0, 1]]
    assert parcel(F('1.01'), 2, 3) == (F('6.06'), F('4.0201'))
    # the map (x + 2y + 5, 4x - 1): the matrix is exact for a large step
    go = lambda x, y: (x + 2 * y + 5, 4 * x - 1)
    assert [go(7, 9)[i] - go(1, 2)[i] for i in (0, 1)] == list(times(((1, 2), (4, 0)), 6, 7))
