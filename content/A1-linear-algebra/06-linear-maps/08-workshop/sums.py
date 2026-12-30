"""The numbers of the workshop of A1 Chapter 6: a bowl on the scales, a pack of cards, a gate maker and nine puzzles."""
from itertools import product
from math import gcd

BOWL = (120, 80)  # grams of flour, grams of sugar
PRICE = (1, 2)  # pence for ten grams of flour, and for ten grams of sugar
START = [[2, 1], [1, 2]]  # the first gate of the play
STILL = [[2, -4], [1, -2]]  # the gate of the still picture: kernel and image are one line
LEAN = [[1, .5], [0, 1]]  # the pack of cards after one push
FIELD = [[2, 1], [1, 2]]  # the field of the surveyor


def use(m, v):
    return tuple(sum(a * b for a, b in zip(row, v, strict=True)) for row in m)


def times(a, b):
    return [[sum(x * y for x, y in zip(row, column, strict=True)) for column in zip(*b, strict=True)] for row in a]


def short(v):
    """The shortest arrow with whole numbers in the direction of v; its first number that is not 0 is positive."""
    g = gcd(*v)
    sign = -1 if next(x for x in v if x) < 0 else 1
    return tuple(sign * x // g for x in v)


def forgets(m):
    """The dimension of the kernel, with a direction of the kernel and one of the image if both are lines."""
    (a, b), (c, d) = m
    if a * d != b * c:
        return 0, None, None
    if not any((a, b, c, d)):
        return 2, None, None
    row = (a, b) if a or b else (c, d)
    column = (a, c) if a or c else (b, d)
    return 1, short((row[1], -row[0])), short(column)


if __name__ == '__main__':
    f, s = BOWL
    assert f + s == 200 and (f * PRICE[0] + s * PRICE[1]) / 10 == 28
    assert [(x, y) for x, y in product(range(0, 201, 10), repeat=2) if x + y == 200 and x + 2 * y == 280] == [BOWL]
    assert times(LEAN, LEAN) == [[1, 1], [0, 1]]
    # the gate maker: each task has an answer with numbers from -5 to 5
    gates = [[[a, b], [c, d]] for a, b, c, d in product(range(-5, 6), repeat=4)]
    for m in gates:
        size, lost, line = forgets(m)
        if size == 1:
            assert use(m, lost) == (0, 0) and all(u[0] * line[1] == u[1] * line[0] for u in (use(m, (1, 0)), use(m, (0, 1))))
            if lost == line:  # whoever forgets the direction in which everything comes out forgets all at the second time
                assert times(m, m) == [[0, 0], [0, 0]]
    assert sum(forgets(m)[0] == 2 for m in gates) == 1
    assert any(forgets(m)[1] == (2, 1) for m in gates) and forgets([[1, -2], [3, -6]])[1] == (2, 1)
    assert forgets([[2, 1], [4, 2]]) == (1, (1, -2), (1, 2)) and use([[1, -2], [3, -6]], (2, 1)) == (0, 0)
    assert use(STILL, (1, 1)) == (-2, -1) and use(STILL, (-2, -1)) == (0, 0) == use(STILL, (2, 1)) and times(STILL, STILL) == [[0, 0], [0, 0]]
    assert -20 * PRICE[0] + 10 * PRICE[1] == 0 and -10 * PRICE[0] + 10 * PRICE[1] != 0  # the price forgets another direction
    assert forgets(STILL) == (1, (2, 1), (2, 1)) and forgets(START)[0] == 0
    # the puzzles
    assert abs(1 + -1) != abs(1) + abs(-1) and (1 + 1) ** 2 != 1 ** 2 + 1 ** 2
    assert 20 - 12 == 8
    assert use(FIELD, (1, 0)) == (2, 1) and use(FIELD, (1, 1)) == (3, 3) and use(FIELD, (2, 3)) == (7, 8)
    turn, mirror = [[0, -1], [1, 0]], [[-1, 0], [0, 1]]
    assert times(turn, mirror) == [[0, -1], [-1, 0]] and times(mirror, turn) == [[0, 1], [1, 0]]
    assert use(times(turn, mirror), (1, 0)) == (0, -1) and use(times(mirror, turn), (1, 0)) == (0, 1)
    swap = [[0, 1], [1, 0]]
    assert times(swap, times([[1, 0], [0, 2]], swap)) == [[2, 0], [0, 1]]
    zoom = [[2, 0, -3], [0, 2, -1], [0, 0, 1]]
    assert use(zoom, (3, 1, 1)) == (3, 1, 1) and [v for v in product(range(-9, 10), repeat=2) if use(zoom, (*v, 1))[:2] == v] == [(3, 1)]
    print('A1 6, workshop: all sums are right')
