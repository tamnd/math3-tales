"""The numbers of N2 15.1: the small wheel, three ways to hold it, the tilted triangle and the cage."""
from fractions import Fraction as F
from itertools import pairwise
from math import atan2, hypot, isclose, pi, sqrt

START, SIDE = (F(1), F(1, 2)), F(1, 10)   # the small square in the vat: its corner and its side


def vat(x, y, z=0):
    return (-y, x, 0)


def drain(x, y, z=0):
    return (-y / (x * x + y * y), x / (x * x + y * y), 0)


def turned(x, y, z=0):
    """The field of the tilted triangle: east the height, north the first number, up the second."""
    return (z, x, y)


def outward(x, y, z=0):
    return (x, y, z)


def flat(x, y, z=0):
    return (x, y, 0)


def dot(u, v):
    return sum(a * b for a, b in zip(u, v, strict=True))


def leg(field, a, b, n=1):
    """The sum along a straight way, in the middle of n parts. For a linear field n = 1 is exact."""
    step = tuple((q - p) / n for p, q in zip(a, b, strict=True))
    return sum(dot(field(*(p + (i + F(1, 2)) * d for p, d in zip(a, step, strict=True))), step) for i in range(n))


def walk(field, corners, n=1):
    return sum(leg(field, a, b, n) for a, b in pairwise([*corners, corners[0]]))


def square(x, y, h):
    return [(x, y, F(0)), (x + h, y, F(0)), (x + h, y + h, F(0)), (x, y + h, F(0))]


def legs(field, corners):
    return [leg(field, a, b) for a, b in pairwise([*corners, corners[0]])]


def curl(f, p, h=F(1, 1000)):
    """Differences of the field. For a field of degree 1 they are exact."""
    def d(i, j):
        q, r = list(p), list(p)
        q[j], r[j] = q[j] + h, r[j] - h
        return (f(*q)[i] - f(*r)[i]) / (2 * h)
    return (d(2, 1) - d(1, 2), d(0, 2) - d(2, 0), d(1, 0) - d(0, 1))


def div(f, p, h=F(1, 1000)):
    total = 0
    for i in range(3):
        q, r = list(p), list(p)
        q[i], r[i] = q[i] + h, r[i] - h
        total += (f(*q)[i] - f(*r)[i]) / (2 * h)
    return total


def out_of_cube(f, p, h, n=6):
    """What goes out through the six walls of a cube with its lowest corner at p."""
    total, step = 0, h / n
    for i in range(3):
        j, k = (i + 1) % 3, (i + 2) % 3
        for a in range(n):
            for b in range(n):
                q = list(p)
                q[j], q[k] = q[j] + (a + F(1, 2)) * step, q[k] + (b + F(1, 2)) * step
                far = list(q)
                far[i] += h
                total += (f(*far)[i] - f(*q)[i]) * step * step
    return total


VAT_LEGS = legs(vat, square(*START, SIDE))
VAT_SUM = sum(VAT_LEGS)
VAT_RATE = VAT_SUM / SIDE**2
NEAR, FAR, ANGLE = F(1), F(11, 10), F(1, 10)   # the block between two rings round the drain
OUTER = (FAR * ANGLE) * (1 / FAR)
INNER = -(NEAR * ANGLE) * (1 / NEAR)
CORNER_A, CORNER_B, CORNER_C, ZERO = (F(1), F(0), F(0)), (F(0), F(1), F(0)), (F(0), F(0), F(1)), (F(0),) * 3
TILTED = walk(turned, [CORNER_A, CORNER_B, CORNER_C])
SMALL = [walk(turned, [CORNER_A, CORNER_B, ZERO]), walk(turned, [CORNER_B, CORNER_C, ZERO]), walk(turned, [CORNER_C, CORNER_A, ZERO])]
TILTED_AREA = sqrt(3) / 2
FIELDS = {'vat': vat, 'drain': drain, 'outward': outward, 'flat': flat, 'turned': turned}

if __name__ == '__main__':
    assert VAT_LEGS == [F(-5, 100), F(11, 100), F(6, 100), F(-10, 100)]
    assert VAT_SUM == F(2, 100) and VAT_RATE == 2
    for x, y, h in ((F(1), F(1, 2), F(1, 100)), (F(0), F(0), F(1, 10)), (F(-2), F(3), F(7))):
        assert walk(vat, square(x, y, h)) == 2 * h * h
    assert OUTER == ANGLE and INNER == -ANGLE
    # a square beside the drain gives 0 (the angle comes back), a square round it gives a whole turn
    assert abs(walk(drain, square(*START, SIDE), 200)) < 1e-7
    assert isclose(walk(drain, [(1., -1., 0), (1., 1., 0), (-1., 1., 0), (-1., -1., 0)], 4000), 2 * pi, rel_tol=1e-6)
    around = [atan2(float(y), float(x)) for x, y, _ in [*square(*START, SIDE), square(*START, SIDE)[0]]]
    assert abs(sum(b - a for a, b in pairwise(around))) < 1e-15
    # one trip at the distance 1: both waters have the speed 1, and the trip takes about 6.28 glasses
    assert hypot(*vat(.6, .8)) == hypot(*drain(.6, .8)) == 1 and round(2 * pi, 2) == 6.28
    assert SMALL == [F(1, 2)] * 3 and TILTED == F(3, 2) == sum(SMALL)
    assert isclose(TILTED / TILTED_AREA, sqrt(3)) and round(sqrt(3), 2) == 1.73 and round(TILTED_AREA, 3) == .866
    assert isclose(hypot(1, 1, 1), sqrt(3))
    p = (F(1, 3), F(1, 5), F(2, 7))
    assert curl(vat, p) == (0, 0, 2) and div(vat, p) == 0
    assert curl(outward, p) == (0, 0, 0) and div(outward, p) == 3
    assert curl(flat, p) == (0, 0, 0) and div(flat, p) == 2
    assert curl(turned, p) == (1, 1, 1) and div(turned, p) == 0
    assert all(abs(c) < 1e-3 for c in curl(drain, p)) and abs(div(drain, p)) < 1e-3
    h = F(1, 10)
    assert out_of_cube(outward, p, h) == 3 * h**3 and out_of_cube(flat, p, h) == 2 * h**3
    assert out_of_cube(vat, p, h) == 0 and out_of_cube(turned, p, h) == 0
    # the mistake of a bent field against the area: for (0, x*x) the sum is (2x + h)h², per area 2x + h
    bent = lambda x, y, z=0: (0, x * x, 0)  # noqa: E731
    assert walk(bent, square(F(1), F(0), h)) / h**2 == 2 + h
    print('15.1 ok')
