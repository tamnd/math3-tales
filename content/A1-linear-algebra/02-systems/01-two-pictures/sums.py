"""Every number of A1 2.1 that a reader can check. Weights are in kilograms, tea first and cinnamon second."""
from fractions import Fraction as F
from itertools import product

NOTES, GOAL = ((1, 1), (2, 1)), (10, 16)                      # the slips, read across
TEA, CINNAMON = zip(*NOTES, strict=True)                      # the same slips, read down


def walk(x, y, a=TEA, b=CINNAMON):
    """Where Alice stands after x steps of the first arrow and y steps of the second."""
    return tuple(x * p + y * q for p, q in zip(a, b, strict=True))


def solve(a, b, goal):
    """The only pair (x, y) with x times a plus y times b equal to the goal."""
    d = a[0] * b[1] - a[1] * b[0]
    return F(goal[0] * b[1] - goal[1] * b[0], d), F(a[0] * goal[1] - a[1] * goal[0], d)


assert TEA == (1, 2) and CINNAMON == (1, 1)
assert solve(TEA, CINNAMON, GOAL) == (6, 4) and walk(6, 4) == GOAL
assert walk(5, 5) == (10, 15) and walk(7, 2) == (9, 16)       # one number right in each street
assert all(sum(p) == 10 for p in ((10, 0), (9, 1), (5, 5), (6, 4)))
assert all(2 * x + y == 16 for x, y in ((8, 0), (7, 2), (5, 6), (6, 4)))
assert all((walk(x, y)[0] == 10) == (x + y == 10) and (walk(x, y)[1] == 16) == (2 * x + y == 16) for x, y in product(range(20), repeat=2))
assert 12 + -2 == 10                                          # the street goes on where no sack can follow

assert solve((1, 2), (1, 4), (7, 22)) == (3, 4)               # puzzle 1: hens and rabbits
assert solve((1, 1), (1, -1), (15, 3)) == (9, 6)              # puzzle 2
assert walk(6, 4, (1, 2, 1), (1, 1, 2)) == (10, 16, 14)       # puzzle 3: the third slip says 15

assert solve((2, 1), (1, 2), (9, 12)) == (2, 5)               # the orders of the play
assert solve((2, 1), (1, 3), (14, 17)) == (5, 4)
