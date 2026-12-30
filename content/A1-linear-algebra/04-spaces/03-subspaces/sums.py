"""The numbers of A1 4.3: which parts of a world are kingdoms of their own."""
from fractions import Fraction as F
from itertools import product

SQUARE = [[16, 3, 2, 13], [5, 10, 11, 8], [9, 6, 7, 12], [4, 15, 14, 1]]  # Dürer, 1514


def add(u, v):
    return tuple(a + b for a, b in zip(u, v, strict=True))


def times(c, u):
    return tuple(c * a for a in u)


PARTS = {
    'stick': lambda x, y: x == y,
    'shifted': lambda x, y: x + y == 1,
    'axes': lambda x, y: x == 0 or y == 0,
    'quarter': lambda x, y: x >= 0 and y >= 0,
    'disc': lambda x, y: x * x + y * y <= 4,
    'nobody': lambda x, y: False,
    'king': lambda x, y: x == 0 and y == 0,
}
NUMBERS = [F(n, 2) for n in range(-6, 7)]
POINTS = list(product(NUMBERS, repeat=2))


def gates(part):
    """What the three gates say: the zero, the sums and the multiples. The places tried are a grid, so a yes here is not a proof."""
    here = [p for p in POINTS if part(*p)]
    return (part(0, 0), all(part(*add(u, v)) for u in here for v in here), all(part(*times(c, u)) for u in here for c in (-1, 0, F(1, 2), 2, 5)))


def lines(square):
    n = range(len(square))
    return [sum(row) for row in square] + [sum(square[i][j] for i in n) for j in n] + [sum(square[i][i] for i in n), sum(square[i][-1 - i] for i in n)]


if __name__ == '__main__':
    said = {name: gates(part) for name, part in PARTS.items()}
    assert said == {'stick': (True, True, True), 'shifted': (False, False, False), 'axes': (True, False, True), 'quarter': (True, True, False),
                    'disc': (True, False, False), 'nobody': (False, True, True), 'king': (True, True, True)}
    assert add((1, 0), (0, 1)) == (1, 1) and add((2, 0), (1, 0)) == (3, 0) and add((3, -2), (-1, 2)) == (2, 0)
    # the clubs: coefficients of 1, x, x^2
    assert add((0, 1, 3), (0, 2, -1)) == (0, 3, 2) and add((1, 1, 0), (1, 2, 0)) == (2, 3, 0) and times(3, (1, 1, 0)) == (3, 3, 0)
    # the floor x + y + z = 0 and the floor x + y + z = 1
    u, v = (1, -1, 0), (2, 1, -3)
    assert sum(u) == sum(v) == sum(add(u, v)) == 0 and add(u, v) == (3, 0, -3)
    assert sum(add((1, 0, 0), (0, 1, 0))) == 2
    # Dürer's square: each line has the sum 34, and two such squares add up to another one with the sum 68
    assert set(lines(SQUARE)) == {34} and SQUARE[-1][1:3] == [15, 14]
    turned = [list(row) for row in zip(*SQUARE, strict=True)]
    assert set(lines([list(add(a, b)) for a, b in zip(SQUARE, turned, strict=True)])) == {68}
    assert set(lines([[1] * 4] * 4)) == {4}
    print('ok')
