"""The numbers of N2 11.2: the bent field x = u^2 - v^2, y = 2uv over the square 1..2 by 0..1, and the pond that was swept twice."""
from fractions import Fraction as F
from math import cos, pi, sin

POND = 10                                    # the radius of the pond in metres


def place(u, v):
    return u * u - v * v, 2 * u * v


def slopes(u, v):
    """How fast x and y change when u grows, and when v grows."""
    return ((2 * u, -2 * v), (2 * v, 2 * u))


def factor(u, v):
    (a, b), (c, d) = slopes(u, v)
    return a * d - b * c


CORNERS = [(1, 0), (2, 0), (2, 1), (1, 1)]   # A, B, C, D on the paper


def middles(n):
    """The middles of the n by n small squares over the paper square."""
    return [(1 + F(2 * i + 1, 2 * n), F(2 * j + 1, 2 * n)) for i in range(n) for j in range(n)]


def boards(n):
    """The sum of factor times area, with the factor taken in the middle of each small square."""
    return sum(factor(u, v) for u, v in middles(n)) / n ** 2


TRUE = F(32, 3)


def moment(a, b, k):
    """The integral of t^k from a to b."""
    return (F(b) ** (k + 1) - F(a) ** (k + 1)) / (k + 1)


def mesh(a, b, s):
    """The exact area of the bent mesh over the square with the corner (a, b) and side s: the edge is walked, and x dy is added.
    Each of the four pieces of the edge is a curve with whole powers, so Simpson's rule on it is exact (degree 3)."""
    total = F(0)
    for (u0, v0), (u1, v1) in (((a, b), (a + s, b)), ((a + s, b), (a + s, b + s)), ((a + s, b + s), (a, b + s)), ((a, b + s), (a, b))):
        du, dv = u1 - u0, v1 - v0
        for w, t in ((1, F(0)), (4, F(1, 2)), (1, F(1))):
            u, v = u0 + t * du, v0 + t * dv
            total += F(w, 6) * place(u, v)[0] * (2 * v * du + 2 * u * dv)
    return total


if __name__ == '__main__':
    assert [place(*c) for c in CORNERS] == [(1, 0), (4, 0), (3, 4), (0, 2)]
    assert [factor(*c) for c in CORNERS] == [4, 16, 20, 8] and factor(F(3, 2), F(1, 2)) == 10
    assert place(F(3, 2), F(1, 2)) == (2, F(3, 2)) and slopes(F(3, 2), F(1, 2)) == ((3, -1), (1, 3))
    # the sums over 1, 4, 16 squares
    assert [boards(n) for n in (1, 2, 4)] == [10, F(21, 2), F(85, 8)] and float(F(85, 8)) == 10.625
    # the whole bent field, three ways: over the paper, along its edge, and in slices on the ice
    assert 4 * (moment(1, 2, 2) + moment(0, 1, 2)) == TRUE == mesh(F(1), F(0), F(1))
    assert (16 - moment(0, 4, 2) / 16) - (2 - moment(0, 2, 2) / 4) - (moment(2, 4, 2) / 4 - 2) == TRUE
    # the mistake of each mesh is 2/3 s^4, wherever it lies, and all of them together 2/3 s^2
    for n in (1, 2, 4, 10):
        s = F(1, n)
        for u, v in middles(n):
            assert mesh(u - s / 2, v - s / 2, s) - factor(u, v) * s ** 2 == F(2, 3) * s ** 4
        assert TRUE - boards(n) == F(2, 3) * s ** 2
    assert [round(float(TRUE - boards(n)), 3) for n in (1, 2, 4, 10)] == [.667, .167, .042, .007]
    assert round(float(boards(10)), 2) == 10.66 and round(float(TRUE), 2) == 10.67
    # the strips of the bent field, and the four sickles between a mesh and its corners: the four-sided figure has the area of the box
    assert 3 * 2 + F(3, 16) * moment(0, 2, 2) == F(13, 2) and 5 * 2 - F(5, 16) * moment(2, 4, 2) == F(25, 6) and F(13, 2) + F(25, 6) == TRUE
    for a, b, s in ((F(1), F(0), F(1, 4)), (F(7, 4), F(3, 4), F(1, 4)), (F(5, 4), F(1, 4), F(1, 2))):
        q = [place(a, b), place(a + s, b), place(a + s, b + s), place(a, b + s)]
        four = sum(q[i][0] * q[(i + 1) % 4][1] - q[(i + 1) % 4][0] * q[i][1] for i in range(4)) / 2
        assert four == factor(a + s / 2, b + s / 2) * s ** 2
        assert mesh(a, b, s) - four == ((a + s) - a + (b + s) - b) * s ** 3 / 3 == F(2, 3) * s ** 4
    # snow of depth y/10: on the paper 8 (u^3 v + u v^3), and in slices on the ice
    snow = 8 * (moment(1, 2, 3) * moment(0, 1, 1) + moment(1, 2, 1) * moment(0, 1, 3)) / 10
    ice = ((4 * moment(0, 4, 1) - moment(0, 4, 3) / 16) - (moment(0, 2, 1) - moment(0, 2, 3) / 4) - (moment(2, 4, 3) / 4 - moment(2, 4, 1))) / 10
    assert snow == ice == F(18, 10)
    # the pond: once round and twice round
    assert round(pi * POND ** 2, 1) == 314.2 and round(2 * pi * POND ** 2, 1) == 628.3
    n = 400
    once = sum((i + .5) * POND / n * (POND / n) * (2 * pi) for i in range(n))
    assert abs(once - pi * POND ** 2) < 1e-6
    # one mesh of the pond at the distance 8: 8 * 1 * 1/4 with a turn of 1/4, and its four corners are 1 and about 2 apart
    p, q = (8 * cos(0), 8 * sin(0)), (8 * cos(.25), 8 * sin(.25))
    assert abs(((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2) ** .5 - 2) < .01
    # think about it: the length of u^2 over -1..1 is counted twice
    assert 2 * moment(0, 1, 1) * 2 == 2 * 1
    print('ok')
