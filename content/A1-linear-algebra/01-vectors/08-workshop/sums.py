"""The numbers of the workshop of A1 chapter 1: the lamps, the ant, the shadow of a pencil and the ten puzzles."""
from itertools import permutations, product
from math import acos, cos, degrees, hypot, isclose, radians, sqrt

RED, GREEN, YELLOW, BLUE = (1, 0, 0), (0, 1, 0), (1, 1, 0), (0, 0, 1)
TRIPS = ((4, 2), (-1, 3), (2, -4))
PENCIL = 14
TURNS = (0, 30, 45, 60, 90)


def add(*vectors):
    return tuple(sum(entries) for entries in zip(*vectors, strict=True))


def times(c, v):
    return tuple(c * x for x in v)


def dot(u, v):
    return sum(a * b for a, b in zip(u, v, strict=True))


def cross(u, v):
    return u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]


def mixtures(*lamps):
    """All lights that these lamps give with whole marks from 0 to 10."""
    return {add(*(times(c, lamp) for c, lamp in zip(marks, lamps, strict=True))) for marks in product(range(11), repeat=len(lamps))}


def corners(trips=TRIPS):
    """The places where the ant can be: each trip is done, or not yet."""
    return [add((0, 0), *(trip for done, trip in zip(ticks, trips, strict=True) if done)) for ticks in product((0, 1), repeat=len(trips))]


def routes(trips=TRIPS):
    return [[add((0, 0), *order[:k]) for k in range(len(order) + 1)] for order in permutations(trips)]


def shadow(turn):
    return PENCIL * cos(radians(turn))


if __name__ == '__main__':
    # the play: what each bench can do
    assert (6, 2, 0) in mixtures(RED, GREEN, YELLOW)
    assert add(times(3, GREEN), times(3, YELLOW)) == (3, 6, 0)
    assert add(times(4, RED), times(2, YELLOW)) == (6, 2, 0)
    assert (5, 0, 9) not in mixtures(RED, GREEN, YELLOW)
    assert (0, 5, 0) not in mixtures(RED, YELLOW, BLUE)
    assert add(times(-5, RED), times(5, YELLOW)) == (0, 5, 0)
    assert (9, 9, 9) in mixtures(RED, GREEN, BLUE)
    # the ant
    assert len(routes()) == 6 and all(way[-1] == (5, 1) for way in routes())
    assert len(set(corners())) == 8
    assert add((5, 1), (-5, -1)) == (0, 0)
    assert round(sum(hypot(*t) for t in TRIPS), 1) == 12.1 and round(hypot(5, 1), 1) == 5.1
    # the pencil
    assert [round(shadow(t), 1) for t in TURNS] == [14, 12.1, 9.9, 7, 0]
    # the puzzles
    assert add((3, 0), (0, 4)) == (3, 4) and hypot(3, 4) == 5
    assert isclose(hypot(50 + 50 * cos(radians(120)), 50 * sqrt(3) / 2), 50)
    assert degrees(acos(-1)) == 180
    assert add(times(10, RED), times(10, BLUE)) == (10, 0, 10)
    assert add(YELLOW, times(-1, RED)) == GREEN
    assert dot((3, 4), (4, -3)) == 0 and hypot(4, -3) == 5
    assert add((2, 3), times(3, (1, 2))) == (5, 9)
    assert add((2, 3), times(18, (1, 2))) == (20, 39)
    assert dot((4, 2), (1, 3)) == dot((4, 2), (2, 1)) == 10
    assert dot((1, 2, 2), (1, 2, 2)) == 9 and sqrt(9) == 3
    assert add((1, 2, 0), (0, 1, 1)) == (1, 3, 1)
    assert cross((1, 2, 0), (0, 1, 1)) == (2, -1, 1) and dot((2, -1, 1), (1, 3, 1)) == 0
    assert 100 * 100 * 3 == 30000 and round(sqrt(3 * 10**2), 1) == 17.3
    # the next door
    assert add(times(3, (2, 1)), times(2, (1, 3))) == (8, 9)
    print('ok')
