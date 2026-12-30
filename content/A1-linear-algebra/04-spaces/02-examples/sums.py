"""The numbers of A1 4.2: lamps, a wall of lamps, two sounds and some polynomials."""
from math import isclose, pi, sin

LAMP, OTHER = (200, 60, 30), (55, 120, 10)  # red, green, blue; the knob of each goes from 0 to 255
FULL = 255
WALL_A = [[0, 3, 0], [0, 3, 0], [0, 3, 0]]  # an upright line
WALL_B = [[0, 0, 0], [2, 2, 2], [0, 0, 0]]  # a line that lies down
MOMENTS = [0, 1, 2, 3, 4]  # thousandths of a second
P, Q = (1, 2, 3), (4, 1, 2)  # 1 + 2x + 3x^2 and 4 + x + 2x^2
UP, DOWN = (0, 1, 1), (1, 0, -1)  # x + x^2 and 1 - x^2


def add(u, v):
    return tuple(a + b for a, b in zip(u, v, strict=True))


def times(c, u):
    return tuple(c * a for a in u)


def add_tables(a, b):
    return [list(add(x, y)) for x, y in zip(a, b, strict=True)]


def one(t):  # a hum, one wave takes 8 thousandths of a second
    return sin(pi * t / 4)


def two(t):  # half as strong, one wave takes 4 thousandths
    return sin(pi * t / 2) / 2


def value(p, x):
    return sum(c * x ** k for k, c in enumerate(p))


if __name__ == '__main__':
    assert add(LAMP, OTHER) == (255, 180, 40)
    assert times(2, LAMP) == (400, 120, 60) and 400 > FULL and min(times(-1, LAMP)) < 0
    assert add(LAMP, times(-1, LAMP)) == (0, 0, 0)
    assert add_tables(WALL_A, WALL_B) == [[0, 3, 0], [2, 5, 2], [0, 3, 0]]
    assert [[(a + b) / 2 for a, b in zip(x, y, strict=True)] for x, y in zip(WALL_A, WALL_B, strict=True)] == [[0, 1.5, 0], [1, 2.5, 1], [0, 1.5, 0]]
    assert 100 * 100 == 10_000
    # the two sounds at five moments
    assert [round(one(t), 2) for t in MOMENTS] == [0, .71, 1, .71, 0]
    assert [round(two(t), 2) for t in MOMENTS] == [0, .5, 0, -.5, 0]
    assert [round(one(t) + two(t), 2) for t in MOMENTS] == [0, 1.21, 1, .21, 0]
    # polynomials: adding the lists and adding the values is the same
    assert add(P, Q) == (5, 3, 5) and times(2, P) == (2, 4, 6)
    for x in range(-5, 6):
        assert value(P, x) + value(Q, x) == value(add(P, Q), x) and 2 * value(P, x) == value(times(2, P), x)
    assert add(UP, DOWN) == (1, 1, 0)
    # the questions
    assert add((1, -1, 2), (0, 1, 0)) == (1, 0, 2)
    assert isclose(one(1), 2 ** .5 / 2)
    for t in range(20):  # the waves repeat, and an opposite that is late does not cancel
        assert isclose(one(t), one(t + 8), abs_tol=1e-9) and isclose(two(t), two(t + 4), abs_tol=1e-9)
    late = [one(t / 9) - one(t / 9 - .5) for t in range(72)]
    very_late = [one(t / 9) - one(t / 9 - 3) for t in range(72)]
    assert .1 < max(late) < 1 < max(very_late)
    print('ok')
