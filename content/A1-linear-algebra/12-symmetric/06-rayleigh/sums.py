"""The numbers of A1 12.6: arrows on a round sheet, their scores, guesses for a row of carts, and two turns for a matrix with three rows."""
from math import atan2, cos, isclose, pi, radians, sin, sqrt

SHEET = [[3, 1], [1, 3]]
CARTS = [[2, -1, 0], [-1, 2, -1], [0, -1, 2]]
GUESSES = [(1, 1, 1), (2, 3, 2), (1, sqrt(2), 1)]
LOPSIDED = [[1, 4], [0, 1]]
ONES = [[2, 1, 1], [1, 2, 1], [1, 1, 2]]
OFF = (0, 5, 10, 20)


def times(m, v):
    return tuple(sum(a * b for a, b in zip(row, v, strict=True)) for row in m)


def dot(a, b):
    return sum(p * q for p, q in zip(a, b, strict=True))


def score(m, v):
    return dot(v, times(m, v)) / dot(v, v)


def at(angle):
    return cos(radians(angle)), sin(radians(angle))


def turn(a, p, q):
    """One step of Jacobi: turn the axes p and q until their mixed number is 0."""
    n = len(a)
    if a[p][p] == a[q][q]:
        w = pi / 4
    else:
        w = .5 * atan2(2 * a[p][q], a[p][p] - a[q][q])
    c, s = cos(w), sin(w)
    g = [[float(i == j) for j in range(n)] for i in range(n)]
    g[p][p], g[q][q], g[p][q], g[q][p] = c, c, -s, s
    half = [[sum(a[i][k] * g[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
    return [[sum(g[k][i] * half[k][j] for k in range(n)) for j in range(n)] for i in range(n)]


def mixed(a):
    return sum(v * v for i, row in enumerate(a) for j, v in enumerate(row) if i != j)


FIRST = turn(ONES, 0, 1)
SECOND = turn(FIRST, 0, 2)

if __name__ == '__main__':
    assert [round(score(SHEET, at(w)), 9) for w in (0, 45, 90, 135, 225)] == [3, 4, 3, 2, 4]
    assert all(isclose(score(SHEET, at(w)), 3 + sin(radians(2 * w))) for w in range(360))
    assert times(SHEET, (1, 0)) == (3, 1) and times(SHEET, (1, 1)) == (4, 4) and times(SHEET, (1, -1)) == (2, -2)
    assert score(SHEET, (2, 0)) == score(SHEET, (1, 0)) == 3 and dot((2, 0), times(SHEET, (2, 0))) == 12
    # shares: 10 degrees beside the top, and 30 degrees beside it
    assert round(cos(radians(10)) ** 2, 2) == .97 and isclose(score(SHEET, at(75)), 3.5) and isclose(cos(radians(30)) ** 2, .75)
    assert [round(score(SHEET, at(45 + d)), 3) for d in OFF] == [4, 3.985, 3.94, 3.766]
    assert [round(4 - score(SHEET, at(45 + d)), 3) for d in OFF] == [0, .015, .06, .234]
    # the search: each arrow starts where the last one ended
    walk = [(1, 0)]
    for _ in range(4):
        walk.append(times(SHEET, walk[-1]))
    assert walk == [(1, 0), (3, 1), (10, 6), (36, 28), (136, 120)]
    assert [round(score(SHEET, v), 2) for v in walk[:4]] == [3, 3.6, 3.88, 3.97]
    # eigenvalues 2 and -5: the best score is 2
    assert isclose(max(score([[2, 0], [0, -5]], at(w)) for w in range(360)), 2)
    # carts
    assert isclose(score(CARTS, GUESSES[0]), 2 / 3) and isclose(score(CARTS, GUESSES[1]), 10 / 17) and isclose(score(CARTS, GUESSES[2]), 2 - sqrt(2))
    assert [round(score(CARTS, g), 3) for g in GUESSES] == [.667, .588, .586]
    assert all(isclose(a, (2 - sqrt(2)) * b) for a, b in zip(times(CARTS, GUESSES[2]), GUESSES[2], strict=True))
    # a matrix that is not symmetric: its only eigenvalue is 1, and the best score is 3
    assert isclose(max(score(LOPSIDED, at(w)) for w in range(360)), 3) and times(LOPSIDED, (1, 1)) == (5, 1)
    assert all(isclose(score(LOPSIDED, at(w)), score([[1, 2], [2, 1]], at(w)), abs_tol=1e-9) for w in range(360)) and times([[1, 2], [2, 1]], (1, 1)) == (3, 3)
    # two turns
    want = [[3, 0, sqrt(2)], [0, 1, 0], [sqrt(2), 0, 2]]
    assert all(isclose(FIRST[i][j], want[i][j], abs_tol=1e-9) for i in range(3) for j in range(3))
    assert all(isclose(SECOND[i][j], [4, 1, 1][i] if i == j else 0, abs_tol=1e-9) for i in range(3) for j in range(3))
    assert [round(mixed(a), 9) for a in (ONES, FIRST, SECOND)] == [6, 4, 0]
    # think about it
    assert times([[5, 2], [2, 2]], (1, 0)) == (5, 2) and score([[5, 2], [2, 2]], (1, 1)) == 5.5 and score([[5, 2], [2, 2]], (2, 1)) == 6
    print('ok')
