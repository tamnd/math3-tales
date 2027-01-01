"""The numbers of tale 10.6: the chest with old and new snow, its balance point, the half round lid, and the turning table with two cans."""
from fractions import Fraction as F
from math import cos, isclose, pi, sin, sqrt


def load(x):
    """Kilograms on one square metre of the floor of the chest, at the place x metres from the west end."""
    return 200 - 75 * x


STRIPS = [(F(i, 2), F(i + 1, 2)) for i in range(4)]


def mass(a, b):
    """The exact mass of the chest between x = a and x = b. The chest is 1 metre wide."""
    return 200 * (b - a) - F(75, 2) * (b * b - a * a)


def moment(a, b):
    """The exact integral of x times the load between x = a and x = b."""
    return 100 * (b * b - a * a) - 25 * (b**3 - a**3)


CENTRE = moment(F(0), F(2)) / mass(F(0), F(2))
LID = 4 / (3 * pi)  # the height of the centre of a half round board with the radius 1


def disc_sum(f, n):
    """The sum of f over the middle points of the small fields of the half disc y >= 0, x² + y² <= 1."""
    h = 1 / n
    return sum(f((i + .5) * h, (j + .5) * h) for i in range(-n, n) for j in range(n) if ((i + .5) * h)**2 + ((j + .5) * h)**2 <= 1) * h * h


def cans(r):
    """Two cans of 5 kilograms at the distance r from the pin."""
    return 2 * 5 * r * r


def board(m, a, b, n=0):
    """A rectangle 2a by 2b with the mass m about its middle: the formula, or for n > 0 a sum over n by n fields."""
    if not n:
        return m * (a * a + b * b) / 3
    spots = [(2 * i + 1 - n) / n for i in range(n)]
    return sum((a * u)**2 + (b * v)**2 for u in spots for v in spots) * m / n**2


if __name__ == '__main__':
    # the cans on the scales: 20 litres each, 8 and 2 kilograms
    assert 8 / 20 == .4 and 2 / 20 == .1
    # half a metre of snow: 400 to 100 kilograms in a cubic metre make 200 to 50 on a square metre
    assert load(0) == 400 / 2 and load(2) == 100 / 2
    assert [float(load((a + b) / 2)) for a, b in STRIPS] == [181.25, 143.75, 106.25, 68.75]
    assert [float(mass(a, b)) for a, b in STRIPS] == [90.625, 71.875, 53.125, 34.375]
    assert sum(mass(a, b) for a, b in STRIPS) == mass(F(0), F(2)) == 250
    assert moment(F(0), F(2)) == 200 and CENTRE == F(4, 5)
    # both sides of the log: kilograms times distance
    west = sum(load((k + .5) / 1000) * .001 * (.8 - (k + .5) / 1000) for k in range(800))
    east = sum(load((k + .5) / 1000) * .001 * ((k + .5) / 1000 - .8) for k in range(800, 2000))
    assert isclose(west, east, rel_tol=1e-3) and round(west, 1) == 57.6
    assert round(float(mass(F(0), F(1))), 1) == 162.5 and round(float(mass(F(1), F(2))), 1) == 87.5
    # the place with equal masses on both sides lies west of the balance point
    half = (200 - sqrt(200**2 - 4 * 37.5 * 125)) / 75
    assert isclose(200 * half - 37.5 * half**2, 125) and round(half, 2) == .72
    # the lid
    assert isclose(disc_sum(lambda x, y: 1, 600), pi / 2, rel_tol=1e-3) and round(pi / 2, 3) == 1.571
    assert isclose(disc_sum(lambda x, y: y, 600), 2 / 3, rel_tol=1e-3)
    assert abs(disc_sum(lambda x, y: x, 200)) < 1e-9
    assert round(LID, 3) == .424 and round(.6667 / 1.571, 3) == .424
    lower = (.5 * sqrt(.75) + pi / 6)  # the area of the half disc below y = 1/2
    assert round(lower / (pi / 2), 2) == .61
    # the turning table
    assert [round(cans(r / 10), 2) for r in (1, 2, 3, 4)] == [.1, .4, .9, 1.6]
    assert board(6, .5, .5) == 1 and isclose(board(6, .5, .5, 400), 1, rel_tol=1e-4)
    assert [round(1 + cans(r / 10), 2) for r in (1, 2, 3, 4)] == [1.1, 1.4, 1.9, 2.6]
    assert round(2.6 / 1.1, 1) == 2.4
    assert 2 * F(1, 2)**3 / 3 == F(1, 12) and 6 * (F(1, 12) + F(1, 12)) == 1
    # a can with the radius R and the same snow everywhere adds m R²/2 at every distance, here 0.05 for both cans
    small = [(.1 * sqrt((i + .5) / 60), 2 * pi * j / 60) for i in range(60) for j in range(60)]
    for r in (.1, .4):
        ring = [(r + q * cos(w))**2 + (q * sin(w))**2 for q, w in small]
        assert isclose(10 * sum(ring) / 3600, cans(r) + .05, rel_tol=1e-6)
    # the slanting log under the centre, to the north east: mass times distance adds up to zero
    assert round(sqrt(.5), 2) == .71
    tilt = sum(load((i + .5) / 50) * (sqrt(.5) * ((i + .5) / 50 - .8) - sqrt(.5) * ((j + .5) / 50 - .5)) for i in range(100) for j in range(50)) / 2500
    assert abs(tilt) < .01
    # the puzzles: the triangle, and the same table with the pin in a corner
    n = 300
    spots = [((i + 1 / 3) / n, (j + 1 / 3) / n) for i in range(n) for j in range(n - i)]
    spots += [((i + 2 / 3) / n, (j + 2 / 3) / n) for i in range(n) for j in range(n - i - 1)]
    assert isclose(sum(x for x, _ in spots) / len(spots), 1 / 3, rel_tol=1e-9)
    assert isclose(sum((i + .5)**2 + (j + .5)**2 for i in range(200) for j in range(200)) / 200**4 * 6, 4, rel_tol=1e-4)
    # the plate [0, 1]² with the density x + y: mass 1, centre 7/12
    assert F(1, 3) + F(1, 4) == F(7, 12)
    print('ok')
