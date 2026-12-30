"""The numbers of A1 11.6: two looks from one house, a noodle, and one look from the side."""
from fractions import Fraction as F
from math import atan, degrees, dist, hypot, isclose, log10, sqrt

SLANT = F(1001, 1000)
FIRST, SECOND, TRUE = (F(2), F(2001, 1000)), (F(2), F(2002, 1000)), (F(1, 2), F(3, 2))
ALONG = [(3, -1), (2, 0), (1, 1), (0, 2), (-1, 3)]


def cross(b):
    """The place with x + y = b1 and x + 1.001 y = b2."""
    y = (b[1] - b[0]) / (SLANT - 1)
    return b[0] - y, y


def stretches(rows):
    """The largest and the smallest stretch of a table with two columns."""
    p, q, r = (sum(F(u[i] * u[j]) for u in rows) for i, j in ((0, 0), (0, 1), (1, 1)))
    top = float(p + r + F(hypot(p - r, 2 * q))) / 2          # the determinant stays exact: floats would lose it
    return sqrt(top), sqrt(float(p * r - q * q) / top)


def three(last):
    """The least squares place for the two looks and the look of the miller's wife."""
    rows, b = [(1, 1), (1, SLANT), (-1, 1)], (F(2), last, F(1))
    p, q, r = (sum(u[i] * u[j] for u in rows) for i, j in ((0, 0), (0, 1), (1, 1)))
    s, t = (sum(u[i] * c for u, c in zip(rows, b, strict=True)) for i in (0, 1))
    return (r * s - q * t) / (p * r - q * q), (p * t - q * s) / (p * r - q * q)


TOP, LOW = stretches([(1, 1), (1, SLANT)])
KAPPA = TOP / LOW


def factor(change):
    """How much the relative error of the place exceeds the relative error of the letter."""
    old, new = cross(FIRST), cross((FIRST[0] + change[0], FIRST[1] + change[1]))
    return dist(old, new) / hypot(*old) / (hypot(*change) / hypot(*FIRST))


if __name__ == '__main__':
    m = F(1, 1000)
    assert cross(FIRST) == (1, 1) and cross(SECOND) == (0, 2) and round(dist((1, 1), (0, 2)), 2) == 1.41
    # the push of the second line, the angle, and two windows five metres apart at ten kilometres
    push = 0.001 / hypot(1, 1.001)
    angle = atan(1.001) - atan(1)
    assert round(push * 1000, 1) == 0.7 and round(degrees(angle), 2) == 0.03 and round(10_000 * angle) == 5
    # five places along the line, measured minus answer
    assert [FIRST[1] - x - SLANT * y for x, y in ALONG] == [2 * m, m, 0, -m, -2 * m] and all(x + y == 2 for x, y in ALONG)
    assert round(dist(ALONG[0], ALONG[-1]), 1) == 5.7
    # the noodle
    assert round(TOP, 4) == 2.0005 and round(LOW, 4) == 0.0005 and round(KAPPA) == 4002 and round(log10(KAPPA), 1) == 3.6
    assert round(2 * TOP) == 4 and round(2 * LOW * 1000) == 1 and round(1 / LOW, -2) == 2000
    assert cross((F(2001, 1000), F(2002, 1000))) == (F(1001, 1000), 1) and cross((F(1999, 1000), F(2002, 1000))) == (F(-1001, 1000), 3)
    assert [round(factor(c), 1 if c == (m, m) else 0) for c in ((m, m), (0, m), (-m, m))] == [1.4, 2829, 4002]
    assert round(dist((1, 1), cross((F(1999, 1000), F(2002, 1000)))), 1) == 2.8
    # two places that show the two stretches
    far, near = hypot(2, 2.001), hypot(-1.0005 + 1, -1.0005 + 1.001)
    assert round(hypot(1, 1), 3) == 1.414 and round(hypot(1.0005, 1), 2) == 1.41 and round(far, 3) == 2.829 and round(near, 4) == .0007
    assert round(far / hypot(1, 1), 4) == 2.0005 and round(near / hypot(1.0005, 1), 4) == .0005
    # Oliver's morning: the second page changes one part in 2829, and the place moves by its whole length
    assert round(hypot(*FIRST) / 0.001) == 2829 and dist(cross(FIRST), cross(SECOND)) == hypot(1, 1) and round(TOP / LOW, -3) == 4000
    # the determinant and a factor 1000
    big = stretches([(1000, 1000), (1000, 1000 * SLANT)])
    assert SLANT - 1 == m and 1000 * 1000 * SLANT - 1000 * 1000 == 1000 and isclose(big[0] / big[1], KAPPA)
    # the squared condition number: the table with the rows (2, 2.001), (2.001, 2.002001)
    at = [(2, 1 + SLANT), (1 + SLANT, 1 + SLANT ** 2)]
    s = stretches(at)
    assert isclose(s[0] / s[1], KAPPA ** 2, rel_tol=1e-5)
    # one look from the side
    assert TRUE[0] + TRUE[1] == 2 and TRUE[1] - TRUE[0] == 1 and TRUE[0] + SLANT * TRUE[1] == F(20015, 10000)
    p, q = three(FIRST[1]), three(SECOND[1])
    assert [round(float(c), 5) for c in p + q] == [0.49988, 1.49987, 0.50012, 1.50013]
    assert round(dist((.49988, 1.49987), (.50012, 1.50013)) * 1000, 2) == 0.35
    assert round(dist(p, q) * 1000, 2) == 0.35
    side = stretches([(1, 1), (1, SLANT), (-1, 1)])
    assert round(side[0] / side[1], 1) == 1.4
    assert dist(TRUE, (1, 1)) == dist(TRUE, (0, 2)) == sqrt(.5)
    # kilometres beside millimetres
    odd = stretches([(1, F(1, 10**6)), (-1, F(1, 10**6))])
    assert isclose(odd[0] / odd[1], 10**6)
    # think about it
    y = F(101, 1000) / F(1, 10)
    assert y == F(101, 100) and round(hypot(.01, .01) * 1000) == 14
    assert isclose(stretches([(2, 0), (0, F(1, 100)), (0, 0)])[0] / .01, 200)
