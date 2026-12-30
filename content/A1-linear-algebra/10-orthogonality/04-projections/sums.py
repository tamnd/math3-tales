"""The numbers of A1 10.4: soup for the clock tower, the shadow on the old road, and a sparrow over a roof."""
from fractions import Fraction as F
from math import dist, isclose, sqrt

ROAD, TOWER = (2, 1), (4, 3)          # stone number c stands at c times (2, 1)
C, P = F(11, 5), ((F(4, 5), F(2, 5)), (F(2, 5), F(1, 5)))
SHADOW, REST = (4.4, 2.2), (-0.4, 0.8)
CAT = (3.4, 4.2)                      # another place with the same shadow
NOON = ((1, 0), (F(1, 2), 0))         # the shadow straight down the map
ONE, TWO, SPARROW = (1, 1, 0), (0, 1, 1), (2, 2, 3)  # two beams and a sparrow
NEAR, BEAK, WRONG = (1, 3, 2), (1, -1, 1), (2, 4.5, 2.5)


def dot(u, v):
    return sum(a * b for a, b in zip(u, v, strict=True))


def stone(c):
    return tuple(float(c) * a for a in ROAD)


def put(m, v):
    return tuple(dot(r, v) for r in m)


def mix(x, y):
    return tuple(x * a + y * b for a, b in zip(ONE, TWO, strict=True))


def mul(a, b):
    return tuple(tuple(dot(r, c) for c in zip(*b, strict=True)) for r in a)


if __name__ == '__main__':
    assert (dot(ROAD, TOWER), dot(ROAD, ROAD)) == (11, 5) and C == F(dot(ROAD, TOWER), dot(ROAD, ROAD))
    assert [round(dist(TOWER, stone(c)), 2) for c in (1, 2, 3)] == [2.83, 1, 2] and round(dist(TOWER, stone(C)), 2) == .89
    assert all(isclose(a, b) for a, b in zip(stone(C), SHADOW, strict=True))
    assert all(isclose(a - b, c) for a, b, c in zip(TOWER, SHADOW, REST, strict=True)) and isclose(dot(REST, ROAD), 0, abs_tol=1e-12)
    # Pythagoras: the square of each way is 0.8 and something more
    for c, whole, more in ((1, 8, 7.2), (2, 1, .2), (2.2, .8, 0), (2.5, 1.25, .45), (3, 4, 3.2)):
        assert isclose(dist(TOWER, stone(c)) ** 2, whole) and isclose(dist(SHADOW, stone(c)) ** 2, more, abs_tol=1e-12) and isclose(whole, .8 + more)
    # the shadows of three hours: straight down the map at stone 2, along the map at stone 3, slantwise at stone 1
    assert [tuple(a - b for a, b in zip(stone(c), TOWER, strict=True)) for c in (1, 2, 3)] == [(-2, -2), (0, -1), (2, 0)]
    # the matrix of the road
    assert put(P, (1, 0)) == (F(4, 5), F(2, 5)) and put(P, (0, 1)) == (F(2, 5), F(1, 5)) and mul(P, P) == P and P[0][1] == P[1][0]
    assert put(P, TOWER) == (F(22, 5), F(11, 5)) == put(P, (F(17, 5), F(21, 5))) and put(P, (-1, 2)) == (0, 0)
    assert put(NOON, TOWER) == (4, 2) and mul(NOON, NOON) == NOON and NOON[0][1] != NOON[1][0]
    # the roof
    assert (dot(ONE, ONE), dot(ONE, TWO), dot(TWO, TWO), dot(ONE, SPARROW), dot(TWO, SPARROW)) == (2, 1, 2, 4, 5)
    assert 2 * 1 + 2 == 4 and 1 + 2 * 2 == 5 and mix(1, 2) == NEAR
    assert tuple(a - b for a, b in zip(SPARROW, NEAR, strict=True)) == BEAK and dot(BEAK, ONE) == dot(BEAK, TWO) == 0
    assert round(dist(SPARROW, NEAR), 2) == 1.73 == round(sqrt(3), 2)
    assert mix(2, 2.5) == WRONG and round(dist(SPARROW, WRONG), 2) == 2.55
    # think about it
    assert F(dot((1, 2, 6), (1, 1, 1)), 3) == 3 and dot((-2, -1, 3), (1, 1, 1)) == 0
    assert F(dot((3, 4), (1, 0)), 1) == 3 and dot((1, 1), (1, 1)) == 2 and (F(dot((3, 1), (1, 1)), 2), F(dot((3, 1), (1, -1)), 2)) == (2, 1)
    print('ok')
