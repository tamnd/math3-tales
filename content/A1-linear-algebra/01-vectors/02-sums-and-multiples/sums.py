"""The numbers of A1 1.2: the giants at five angles, a sum, multiples, the missing rope."""
from math import cos, dist, hypot, isclose, radians, sin

PULL, NEED = 1000, 1700
ANGLES = (0, 60, 90, 120, 180)
A, B, W = (3, 1), (1, 2), (4, 3)
REST, GOAL, UNIT = (2, 2), (5, 3), 300


def add(u, v):
    return tuple(x + y for x, y in zip(u, v, strict=True))


def times(c, u):
    return tuple(c * x for x in u)


def minus(u, v):
    return add(u, times(-1, v))


def magnus(angle):
    return PULL * cos(radians(angle)), PULL * sin(radians(angle))


def both_pull(angle):
    return add((PULL, 0), magnus(angle))


if __name__ == '__main__':
    assert add(A, B) == add(B, A) == W and add(A, REST) == GOAL and minus(GOAL, A) == REST
    assert [round(UNIT * hypot(*v)) for v in (A, REST, GOAL)] == [949, 849, 1749] and max(949, 849) < PULL and 1749 > NEED
    assert [round(hypot(*both_pull(a))) for a in ANGLES] == [2000, 1732, 1414, 1000, 0]
    assert [hypot(*both_pull(a)) > NEED for a in ANGLES] == [True, True, False, False, False]
    assert [round(x) for x in both_pull(60)] == [1500, 866] and [round(x) for x in both_pull(120)] == [500, 866]
    assert add((1, 0), (0, 2)) == (1, 2)
    assert times(2, A) == add(A, A) == (6, 2) and times(.5, A) == (1.5, .5) and times(-1, A) == (-3, -1)
    assert add(A, times(-1, A)) == times(0, A) == (0, 0)
    assert minus(W, A) == B and isclose(dist(W, A), hypot(*B)) and hypot(*W) < hypot(*A) + hypot(*B)
    assert add(times(2, A), times(3, A)) == times(5, A) and times(2, times(3, A)) == times(6, A) and times(2, add(A, B)) == add(times(2, A), times(2, B))
    assert (PULL + 100, PULL - 100) == (1100, 900)
    three = add(add(magnus(0), magnus(120)), magnus(240))
    assert hypot(*three) < 1e-9
    print('ok')
