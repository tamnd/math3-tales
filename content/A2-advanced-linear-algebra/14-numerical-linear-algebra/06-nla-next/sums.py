"""The numbers of A2 14.6: one sentence, tried on a clock, on whole numbers, on a mill and on endless lists."""
from itertools import product
from math import e, exp

THIRD, ALL, LOST = ((2, 1), (1, 2)), ((2, 1), (1, 1)), ((2, 1), (4, 2))


def use(plate, v):
    return tuple(sum(a * x for a, x in zip(row, v, strict=True)) for row in plate)


def det(plate):
    (a, b), (c, d) = plate
    return a * d - b * c


def steps(n):
    """What is left in the barrel if in one minute one takes away n times an n-th part of what is there."""
    return (1 - 1 / n) ** n


if __name__ == '__main__':
    square = list(product(range(-9, 10), repeat=2))
    near = list(product(range(-3, 4), repeat=2))
    assert [2 * x % 5 for x in range(5)] == [0, 2, 4, 1, 3]
    assert [2 * x % 6 for x in range(6)] == [0, 2, 4, 0, 2, 4] and [5 * x % 6 for x in range(6)] == [0, 5, 4, 3, 2, 1]
    assert (det(THIRD), det(ALL), det(LOST)) == (3, 1, 0)
    assert {v for v in near if v in {use(THIRD, w) for w in square}} == {v for v in near if sum(v) % 3 == 0}
    assert all(use(ALL, (x - y, 2 * y - x)) == (x, y) for x, y in square) and use(LOST, (1, -2)) == (0, 0)
    assert [round(steps(n), 3) for n in (1, 2, 4, 10, 100)] == [0, .25, .316, .349, .366] and round(1 / e, 3) == round(exp(-1), 3) == .368
    # the mill with the plate 0 1 over 0 0: after t minutes 1 t over 0 1, and -t takes it back
    assert all(use(((1, -t), (0, 1)), use(((1, t), (0, 1)), v)) == v for t in range(5) for v in near)
    assert use(THIRD, (1, 1)) == (3, 3) and use(THIRD, (1, -1)) == (1, -1)
    # the questions: 3 1 over 2 1 and 3 1 over 1 1
    assert det(((3, 1), (2, 1))) == 1 and use(((3, 1), (2, 1)), (1, -2)) == (1, 0)
    assert det(((3, 1), (1, 1))) == 2 and use(((3, 1), (1, 1)), (.5, -.5)) == (1, 0)
