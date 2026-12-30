"""The numbers of A1 13.1: a disc, a loaf, and the cross that stays a cross."""
from math import acos, atan2, cos, degrees, hypot, isclose, pi, radians, sin, sqrt

A = ((3, 0), (4, 5))          # the machine that ruins the lunch
WIDE = ((3, 0), (0, 1))
SLANT = ((1, 2), (0, 1))
FLAT = ((2, 0), (0, 0))
QUARTER = ((0, -1), (1, 0))   # a turn by 90 degrees


def go(m, p):
    """The arrow p goes through the machine m."""
    return tuple(sum(a * x for a, x in zip(row, p, strict=True)) for row in m)


def dot(p, q):
    return sum(a * b for a, b in zip(p, q, strict=True))


def gram(m):
    """A transposed times A: the products of the columns with each other."""
    c = list(zip(*m, strict=True))
    return tuple(tuple(dot(p, q) for q in c) for p in c)


def values(m):
    """The two singular values of a machine with four numbers."""
    (a, b), (_, d) = gram(m)
    r = sqrt((a - d) ** 2 + 4 * b * b)
    return sqrt((a + d + r) / 2), sqrt(max(0.0, (a + d - r) / 2))


def best_turn(m):
    """The direction of the longest arrow, in degrees."""
    (a, b), (_, d) = gram(m)
    return degrees(atan2(2 * b, a - d) / 2)


def cross(m, turn):
    """The two arms that come out if the cross goes in turned by so many degrees."""
    t = radians(turn)
    return go(m, (cos(t), sin(t))), go(m, (-sin(t), cos(t)))


def corner(p, q):
    return degrees(acos(dot(p, q) / hypot(*p) / hypot(*q)))


TURNS = (0, 15, 30, 45, 60, 75, 90)
TABLE = [(t, hypot(*cross(A, t)[0]), hypot(*cross(A, t)[1]), corner(*cross(A, t))) for t in TURNS]
S1, S2 = values(A)

if __name__ == '__main__':
    assert go(A, (1, 0)) == (3, 4) and go(A, (0, 1)) == (0, 5)
    assert hypot(3, 4) == 5
    assert [(t, round(a, 2), round(b, 2), round(c, 1)) for t, a, b, c in TABLE] == [
        (0, 5.0, 5.0, 36.9), (15, 5.92, 3.87, 40.9), (30, 6.51, 2.77, 56.3), (45, 6.71, 2.24, 90.0),
        (60, 6.51, 2.77, 123.7), (75, 5.92, 3.87, 139.1), (90, 5.0, 5.0, 143.1)]
    assert isclose(TABLE[0][3] + TABLE[-1][3], 180)
    assert gram(A) == ((25, 20), (20, 25))
    assert go(gram(A), (1, 1)) == (45, 45) and go(gram(A), (-1, 1)) == (-5, 5)
    assert go(A, (1, 1)) == (3, 9) and go(A, (-1, 1)) == (-3, 1) and dot((3, 9), (-3, 1)) == 0
    for x, value in ((sqrt(0.5), 45), (-sqrt(0.5), 5)):
        y = sqrt(0.5)
        assert isclose(25 * x * x + 40 * x * y + 25 * y * y, value)
    assert go(A, (2, 1)) == (6, 13)
    assert isclose(S1, sqrt(45)) and isclose(S2, sqrt(5)) and isclose(S1, 3 * S2)
    assert (round(S1, 2), round(S2, 2)) == (6.71, 2.24)
    longest = max(hypot(*go(A, (cos(i * pi / 1800), sin(i * pi / 1800)))) for i in range(3600))
    assert isclose(longest, S1, rel_tol=1e-6)
    # eigenvectors: the line stays, and the numbers are 3 and 5
    assert go(A, (1, -2)) == (3, -6) and go(A, (0, 1)) == (0, 5) and dot((1, -2), (0, 1)) != 0
    assert values(QUARTER) == (1, 1) and gram(QUARTER) == ((1, 0), (0, 1))
    assert values(((-3, 0), (0, 2))) == (3, 2)
    # the loaf has 15 times the area and not 25
    assert isclose(S1 * S2, 15) and 3 * 5 - 0 * 4 == 15
    assert values(WIDE) == (3, 1) and values(FLAT) == (2, 0)
    assert isclose(best_turn(SLANT), 67.5) and round(corner(*cross(SLANT, 67.5)), 6) == 90
    assert [round(s, 2) for s in values(SLANT)] == [2.41, 0.41]
    # think about it: 0 2 / 1 0 has 2 and 1; the machine 1 1 / 1 1 has 2 and 0
    assert values(((0, 2), (1, 0))) == (2, 1)
    assert values(((1, 1), (1, 1))) == (2, 0)
