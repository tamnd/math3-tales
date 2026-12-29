"""The numbers of A1 7.5."""
from math import factorial

TOWER = [[2, 0, 1], [3, 4, 0], [1, 2, 5]]
CASTLE = [[2, 0, 1, 0], [3, 4, 0, 0], [1, 2, 5, 0], [7, 8, 9, 3]]


def rest(m, i, j):
    """The matrix without row i and column j, counted from 0."""
    return [[*r[:j], *r[j + 1:]] for k, r in enumerate(m) if k != i]


def det(m):
    return m[0][0] if len(m) == 1 else sum((-1) ** j * a * det(rest(m, 0, j)) for j, a in enumerate(m[0]))


def minor(m, i, j):
    return det(rest(m, i, j))


def parts(m, row=None, col=None, signs=True):
    """The summands of the expansion along one row or one column."""
    cells = [(row, k) if col is None else (k, col) for k in range(len(m))]
    return [((-1) ** (i + j) if signs else 1) * m[i][j] * minor(m, i, j) for i, j in cells]


def work(n):
    """The multiplications of the complete method, the last one by one step included."""
    return 0 if n == 0 else n * work(n - 1) + n


if __name__ == '__main__':
    assert [minor(TOWER, 0, j) for j in range(3)] == [20, 15, 2] and parts(TOWER, row=0) == [40, 0, 2]
    assert [minor(TOWER, i, 0) for i in range(3)] == [20, -2, -4] and parts(TOWER, col=0) == [40, 6, -4]
    assert parts(TOWER, col=0, signs=False) == [40, -6, -4] and 40 - 6 - 4 == 30
    assert parts(TOWER, row=1) == [6, 36, 0] and parts(TOWER, row=2) == [-4, 6, 40]
    assert parts(TOWER, col=1) == [0, 36, 6] and parts(TOWER, col=2) == [2, 0, 40]
    assert det([[2, 0, 0], *TOWER[1:]]) == 40 and det([[0, 0, 1], *TOWER[1:]]) == 2 and det(TOWER) == 42
    assert parts(CASTLE, col=3) == [0, 0, 0, 126] == [0, 0, 0, 3 * 42]
    assert round(2 / (20 ** 2 + 15 ** 2 + 2 ** 2) ** .5, 2) == .08  # the thickness of the second tower: its widest walls have the area 25
    pushed = [[a - 2 * c, b, c] for a, b, c in TOWER]
    assert pushed == [[0, 0, 1], [3, 4, 0], [-9, 2, 5]] and 3 * 2 - 4 * -9 == 42 == det(pushed)
    assert [factorial(n) // 2 for n in (3, 4, 5, 10)] == [3, 12, 60, 1814400]
    assert round(work(20) / 1e18, 1) == 6.6 and round(work(20) / 1e9 / 3600 / 24 / 365.25) in range(205, 215)
    for t in (0, 2 ** .5, -2 ** .5, 3):
        assert abs(det([[t, 1, 0], [1, t, 1], [0, 1, t]]) - (t ** 3 - 2 * t)) < 1e-9
    assert abs((2 ** .5) ** 3 - 2 * 2 ** .5) < 1e-12
    # the questions and the note on condensation
    m = [[1, 2, 3], [4, 5, 6], [7, 8, 10]]
    assert minor(m, 1, 2) == -6 and parts([[5, 0, 0], [1, 2, 3], [4, 0, 1]], row=0) == [10, 0, 0] and minor([[5, 0, 0], [1, 2, 3], [4, 0, 1]], 0, 0) == 2
    small = [[det([[TOWER[i][j], TOWER[i][j + 1]], [TOWER[i + 1][j], TOWER[i + 1][j + 1]]]) for j in (0, 1)] for i in (0, 1)]
    assert small == [[8, -4], [2, 20]] and det(small) == 168 and 168 / 4 == 42
