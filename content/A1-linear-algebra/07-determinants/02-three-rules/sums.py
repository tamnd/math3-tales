"""The numbers of A1 7.2."""
from itertools import product
from math import hypot


def det(u, v):
    """The determinant of the matrix with the columns u and v."""
    return u[0] * v[1] - v[0] * u[1]


def add(u, v, k=1):
    return u[0] + k * v[0], u[1] + k * v[1]


def fence(u, v):
    return 2 * (hypot(*u) + hypot(*v))


U, V = (3, 1), (1, 2)                          # the garden
BASE, LOW, HIGH = (3, 0), (.5, 1), (1, 1.5)    # two fields on one side, laid end to end
AHEAD, BACK = (1, 2), (1, -1)                  # the second one goes back over the side
E, N = (1, 0), (0, 1)                          # one step east, one step north
PIECES = [[U[0] * V[0] * det(E, E), U[0] * V[1] * det(E, N)], [U[1] * V[0] * det(N, E), U[1] * V[1] * det(N, N)]]

if __name__ == '__main__':
    assert det(U, V) == 5 and det((9, 3), V) == 15
    assert (det(BASE, LOW), det(BASE, HIGH), det(BASE, add(LOW, HIGH))) == (3, 4.5, 7.5)
    assert (det(BASE, AHEAD), det(BASE, BACK), det(BASE, add(AHEAD, BACK))) == (6, -3, 3)
    assert det((6, 2), (2, 4)) == 20 and det((4, 1), (1, 3)) == 11
    assert add(V, U) == (4, 3) and det(U, (4, 3)) == 5 and det(U, U) == 0
    assert PIECES == [[0, 6], [-1, 0]]
    # the people of the quarrel
    assert round(fence(U, V), 1) == 10.8 and round(fence((6, 2), V), 1) == 17.1 and round(2 * fence(U, V), 1) == 21.6
    assert round(hypot(*U) * hypot(*V), 2) == 7.07 and round(hypot(*U) ** 2, 9) == 10 and det(U, V) / 2 == 2.5
    # the three laws and what follows from them, on many small fields
    small = [*product(range(-2, 3), repeat=2)]
    for p, q, r in product(small, repeat=3):
        assert det(p, add(q, r)) == det(p, q) + det(p, r) and det(add(p, r), q) == det(p, q) + det(r, q)
    for p, q in product(small, repeat=2):
        assert det(add(p, p, 2), q) == 3 * det(p, q) and det(p, p) == 0 and det(p, q) == -det(q, p)
        assert all(det(p, add(q, p, k)) == det(p, q) for k in range(-3, 4))
    # the puzzles
    assert det((0, 2), (3, 0)) == -6 and add(V, U, 10) == (31, 12) and det(U, (31, 12)) == 5 and round(hypot(31, 12), 1) == 33.2
