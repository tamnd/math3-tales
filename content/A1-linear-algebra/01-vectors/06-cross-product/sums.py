"""The numbers of A1 1.6: two arrows on a table, their cross product, the crooked box, the roof, the door."""
from math import isclose, sqrt

U, V, W = (2, 0, 0), (1, 3, 0), (1, 1, 2)
FRONT, LEFT = (1, 0, 0), (0, 1, 0)
DOOR = [(.8, 10, 1), (.1, 10, 1), (.1, 80, 1), (.8, 10, 0)]  # distance in metres, force in newtons, the sine of the angle


def dot(u, v):
    return sum(a * b for a, b in zip(u, v, strict=True))


def cross(u, v):
    return (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])


def size(u):
    return sqrt(dot(u, u))


if __name__ == '__main__':
    assert cross(U, V) == (0, 0, 6) and cross(V, U) == (0, 0, -6)
    # the area: base 2, height 3; and the identity behind it
    assert 2 * 3 == 6 == size(cross(U, V))
    for a, b in ((U, V), (W, U), (W, V), ((3, -1, 4), (1, 5, -9))):
        assert dot(cross(a, b), cross(a, b)) == dot(a, a) * dot(b, b) - dot(a, b) ** 2
        assert dot(cross(a, b), a) == dot(cross(a, b), b) == 0
        assert cross(b, a) == tuple(-x for x in cross(a, b))
    assert dot(U, U) == 4 and dot(V, V) == 10 and dot(U, V) == 2 and 4 * (10 - 1) == 36 == 4 * 10 - 2 ** 2
    assert cross(W, U) == (0, 4, -2) and dot((0, 4, -2), W) == 4 - 4 == 0
    assert cross(U, (6, 0, 0)) == (0, 0, 0)
    assert dot(cross(U, V), W) == 12 == 6 * 2 and dot(cross(U, V), (1, 1, -2)) == -12 and dot(cross(U, V), (3, 3, 0)) == 0
    assert cross((-3, 2, 0), (-3, 0, 1)) == (2, 3, 6)
    assert cross(FRONT, LEFT) == (0, 0, 1) and cross(FRONT, (0, 0, 1)) == (0, -1, 0) and cross(cross(FRONT, FRONT), LEFT) == (0, 0, 0)
    assert all(isclose(r * f * s, want) for (r, f, s), want in zip(DOOR, (8, 1, 8, 0), strict=True))
    assert cross((.8, 0, 0), (0, 10, 0)) == (0, 0, 8)
    # the answers
    assert cross((1, 2, 0), (3, 1, 0)) == (0, 0, -5) and cross((1, 2, 3), (2, 4, 6)) == (0, 0, 0)
    print('ok')
