"""The numbers of A1 7.1."""
from math import dist, hypot, isclose, sqrt


def det(u, v):
    """The determinant of the matrix with the columns u and v."""
    return u[0] * v[1] - v[0] * u[1]


def det3(u, v, w):
    return (u[0] * (v[1] * w[2] - v[2] * w[1]) - u[1] * (v[0] * w[2] - v[2] * w[0]) + u[2] * (v[0] * w[1] - v[1] * w[0]))


def area(points):
    """The area of a field from its corners, by the triangles from the first corner."""
    a = points[0]
    return [det((p[0] - a[0], p[1] - a[1]), (q[0] - a[0], q[1] - a[1])) / 2 for p, q in zip(points[1:], points[2:], strict=False)]


U, V = (3, 1), (1, 2)                                   # the two sides of the leaning garden
CORNERS = [(0, 0), U, (4, 3), V]
FRAME = [((2, 0), v) for v in ((0, 5), (4, 3), (5, 0))]  # boards of 2 and 5
TURNS = [(4, 3), (0, 5), (-5, 0), (-4, -3), (0, -5)]     # the second board, as it turns
FLAT = ((1, 2), (2, 4))
FIELD = [(0, 0), (4, 1), (5, 4), (1, 5)]
SHED = ((2, 0, 0), (1, 2, 0), (.5, .5, 1.5))

if __name__ == '__main__':
    assert det(U, V) == 5 == sum(area(CORNERS))
    assert isclose(hypot(*U), sqrt(10)) and round(hypot(*U), 2) == 3.16 and round(hypot(*V), 2) == 2.24 and round(hypot(*U) * hypot(*V), 2) == 7.07
    assert 4 * 3 - (2 * 1.5 + 2 * 1 + 2 * 1) == 5
    a, b, c, d = 7, 2, 3, 11                             # the box without its pieces, with other numbers
    assert (a + b) * (c + d) - a * c - b * d - 2 * b * c == a * d - b * c
    assert [det(*f) for f in FRAME] == [10, 6, 0] and all(hypot(*v) == 5 for _, v in FRAME)
    assert [det((2, 0), v) for v in TURNS] == [6, 10, 0, -6, -10] and all(hypot(*v) == 5 for v in TURNS)
    assert det((-1, 0), (0, 1)) == -1 and det(*FLAT) == 0
    assert det((3, 0), (0, 3)) == 9
    land = [tuple(x * FLAT[0][i] + y * FLAT[1][i] for i in (0, 1)) for x, y in ((2, 0), (0, 1), (1, 1))]
    assert land == [(2, 4), (2, 4), (3, 6)]
    assert area(FIELD) == [5.5, 10.5] and sum(area(FIELD)) == 16
    assert det3(*SHED) == 6 and dist((0, 0), (0, 5)) == 5
