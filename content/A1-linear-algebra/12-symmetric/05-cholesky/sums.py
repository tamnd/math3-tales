"""The numbers of A1 12.5: a matrix cast in two halves, two staircases, the cost, the empty places, and dots that lean."""
from math import isclose, sqrt

SMALL = [[4, 2], [2, 3]]
BIG = [[4, 2, 2], [2, 5, 3], [2, 3, 6]]
HOLE = [[1, 2], [2, 3]]
RIGHT = [8, 10, 11]
N = 1000


def product(a, b):
    return [[sum(p * q for p, q in zip(row, col, strict=True)) for col in zip(*b, strict=True)] for row in a]


def flip(m):
    return [list(col) for col in zip(*m, strict=True)]


def half(a):
    """The lower half L with a = L·Lᵀ, column by column, or the number that has no root. It reads only the lower half of a."""
    n = len(a)
    low = [[0.0] * n for _ in a]
    for j in range(n):
        left = a[j][j] - sum(x * x for x in low[j][:j])
        if left <= 0:
            return left
        low[j][j] = sqrt(left)
        for i in range(j + 1, n):
            low[i][j] = (a[i][j] - sum(p * q for p, q in zip(low[i][:j], low[j][:j], strict=True))) / low[j][j]
    return low


def down(low, b):
    y = []
    for row, t in zip(low, b, strict=True):
        y.append((t - sum(p * q for p, q in zip(row, y, strict=False))) / row[len(y)])
    return y


def up(low, y):
    x = [0.0] * len(y)
    for i in reversed(range(len(y))):
        x[i] = (y[i] - sum(low[k][i] * x[k] for k in range(i + 1, len(y)))) / low[i][i]
    return x


def star(first, n=8):
    """A bowl with one number that meets all the others. This number stands first or last."""
    centre = 0 if first else n - 1
    return [[n if i == j else 1 if centre in (i, j) else 0 for j in range(n)] for i in range(n)]


def new_places(a):
    """The places below the diagonal that are empty in a and not empty in its half."""
    low = half(a)
    return [(i, j) for i in range(len(a)) for j in range(i) if a[i][j] == 0 and abs(low[i][j]) > 1e-12]


HALF = [[2, 0, 0], [1, 2, 0], [1, 1, 2]]
Y, X = down(HALF, RIGHT), up(HALF, down(HALF, RIGHT))

if __name__ == '__main__':
    assert half(BIG) == HALF and product(HALF, flip(HALF)) == BIG
    low = half(SMALL)
    assert low[0] == [2, 0] and low[1][0] == 1 and isclose(low[1][1], sqrt(2)) and round(sqrt(2), 2) == 1.41
    assert half(HOLE) == -1 and HOLE[1][1] - HOLE[1][0] / HOLE[0][0] * HOLE[0][1] == -1
    # a zero under the last root: a trough still has a half
    assert product([[1, 0], [3, 0]], [[1, 3], [0, 0]]) == [[1, 3], [3, 9]]
    # three people: the busy one first fills an empty place, and last does not
    one, two = half([[4, 2, 2], [2, 5, 0], [2, 0, 6]]), half([[5, 0, 2], [0, 6, 2], [2, 2, 4]])
    assert [row[0] for row in one] == [2, 1, 1] and one[2][1] == -.5 and two[1][0] == 0
    # the determinant 4 of [[4, 2], [2, 2]] and the corner determinants of BIG: products of the squares of the diagonal
    assert [r[i] ** 2 for i, r in enumerate(HALF)] == [4, 4, 4]
    assert all(sum(v * v for v in row) == BIG[i][i] for i, row in enumerate(HALF))
    assert Y == [4, 3, 2] and X == [1, 1, 1] and [sum(row) for row in BIG] == RIGHT
    # two halves that do not match: the upper 9 is never read
    assert half([[4, 9], [2, 3]]) == half(SMALL)
    # millions of operations for a thousand rows
    assert round(2 * N ** 3 / 3 / 1e6) == 667 and round(N ** 3 / 3 / 1e6) == 333 and 2 * N * N == 2_000_000
    assert len(new_places(star(True))) == 21 and new_places(star(False)) == []
    # think about it
    assert half([[9, 3], [3, 5]]) == [[3, 0], [1, 2]] and down([[3, 0], [1, 2]], [12, 8]) == [4, 2] and up([[3, 0], [1, 2]], [4, 2]) == [1, 1]
    assert half([[1, 3], [3, 9]]) == 0
    print('ok')
