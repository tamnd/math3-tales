"""The numbers of A2 9.7: the casting -1 -2 / 2 1, its crosses, its two factors, the averages, and a flat machine."""
from fractions import Fraction as F
from itertools import product

T = [[-1, -2], [2, 1]]
STRETCH, TURN = [[2, 1], [1, 2]], [[0, -1], [1, 0]]
OTHER = [[2, -1], [-1, 2]]                                   # the stretch that comes after the turn
SWAPPED = [[1, -2], [2, -1]]                                 # the stretch of yesterday after the turn
PUSHES = [(1, 0), (0, 1), (1, 1), (1, -1), (2, -1)]
CROSSES = [((1, 0), (0, 1)), ((2, 1), (-1, 2)), ((1, 1), (-1, 1)), ((1, 2), (-2, 1))]


def times(a, b):
    return [[sum(x * y for x, y in zip(row, column, strict=True)) for column in zip(*b, strict=True)] for row in a]


def flip(m):
    return [list(c) for c in zip(*m, strict=True)]


def run(m, v):
    return tuple(sum(x * y for x, y in zip(row, v, strict=True)) for row in m)


def dot(u, v):
    return sum(x * y for x, y in zip(u, v, strict=True))


def inverse(m):
    (a, b), (c, d) = m
    k = F(a * d - b * c)
    return [[d / k, -b / k], [-c / k, a / k]]


def mean(m):
    """One step: the mean of the plate and its turned inverse."""
    return [[(x + y) / 2 for x, y in zip(r, q, strict=True)] for r, q in zip(m, flip(inverse(m)), strict=True)]


def step(s):
    return (s + 1 / s) / 2


NUMBERS = [F(3)]
for _ in range(4):
    NUMBERS.append(step(NUMBERS[-1]))

if __name__ == '__main__':
    one = [[1, 0], [0, 1]]
    assert times(flip(T), T) == [[5, 4], [4, 5]] == times(STRETCH, STRETCH) and times(T, flip(T)) == [[5, -4], [-4, 5]] == times(OTHER, OTHER)
    # no kept line: (-x - 2y) y = (2x + y) x means x^2 + xy + y^2 = 0
    assert all(run(T, (x, y))[0] * y - run(T, (x, y))[1] * x == -2 * (x * x + x * y + y * y) for x, y in product(range(-5, 6), repeat=2))
    # crosses in, crosses out
    assert all(dot(u, v) == 0 for u, v in CROSSES)
    assert [(run(T, u), run(T, v)) for u, v in CROSSES] == [((-1, 2), (-2, 1)), ((-4, 5), (-3, 0)), ((-3, 3), (-1, -1)), ((-5, 4), (0, -3))]
    assert [dot(run(T, u), run(T, v)) for u, v in CROSSES] == [4, 12, 0, -12]
    # the same lengths
    assert [run(STRETCH, v) for v in PUSHES] == [(2, 1), (1, 2), (3, 3), (1, -1), (3, 0)]
    assert [run(T, v) for v in PUSHES] == [(-1, 2), (-2, 1), (-3, 3), (1, 1), (0, 3)]
    assert [dot(run(T, v), run(T, v)) for v in PUSHES] == [dot(run(STRETCH, v), run(STRETCH, v)) for v in PUSHES] == [5, 5, 18, 2, 9]
    assert times(TURN, STRETCH) == T and times(flip(TURN), TURN) == one
    # one machine for all pushes: the quarter turn on the two rods
    assert run(TURN, (1, 1)) == (-1, 1) and run(TURN, (1, -1)) == (1, 1)
    # the order, and no push has the same answer from both orders
    assert inverse([[x - y for x, y in zip(r, q, strict=True)] for r, q in zip(T, SWAPPED, strict=True)])
    assert times(STRETCH, TURN) == SWAPPED and times(OTHER, TURN) == T and run(SWAPPED, (1, 0)) == (1, 2)
    # a flat machine
    flat, mirror = [[1, 0], [0, 0]], [[1, 0], [0, -1]]
    assert times(one, flat) == times(mirror, flat) == flat and times(flip(flat), flat) == flat
    # averages
    assert flip(inverse(T)) == [[F(1, 3), F(-2, 3)], [F(2, 3), F(-1, 3)]] and times(inverse(T), T) == one
    a = mean(T)
    assert a == [[F(-1, 3), F(-4, 3)], [F(4, 3), F(1, 3)]]
    assert NUMBERS[:4] == [3, F(5, 3), F(17, 15), F(257, 255)]
    x = T
    for s in NUMBERS:
        assert x == times(TURN, [[(s + 1) / 2, (s - 1) / 2], [(s - 1) / 2, (s + 1) / 2]])
        x = mean(x)
    assert [round(float(s), 5) for s in NUMBERS] == [3.0, 1.66667, 1.13333, 1.00784, 1.00003]
    assert step(F(1, 5)) == F(13, 5) and all(0 <= step(F(k, 7)) - 1 < (F(k, 7) - 1) / 2 for k in range(8, 99))
    # the two crosses: twice (1, 0) is (1, 1) + (1, -1)
    assert run(T, (2, 0)) == (-2, 4) and dot((-3, 3), (1, 1)) == 0 and dot((-3, 3), (-3, 3)) == 9 * dot((1, 1), (1, 1))
    # think about it
    k = [[0, -2], [1, 0]]
    assert times(flip(k), k) == [[1, 0], [0, 4]] and times(TURN, [[1, 0], [0, 2]]) == k
    assert step(F(2)) == step(F(1, 2)) == F(5, 4) and step(F(5, 4)) == F(41, 40)
    d = [[-2, 0], [0, 3j]]
    assert times([[-1, 0], [0, 1j]], [[2, 0], [0, 3]]) == d
    print('ok')
