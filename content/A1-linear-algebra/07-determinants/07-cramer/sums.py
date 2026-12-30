"""The numbers of A1 7.7: the slips of paper about the stones."""
from fractions import Fraction

A, B = [[2, 1], [1, 3]], [7, 11]
THREE, FIVES = [[1, 2, 0], [0, 1, 3], [1, 0, 1]], [5, 5, 2]


def rest(m, i, j):
    return [[*r[:j], *r[j + 1:]] for k, r in enumerate(m) if k != i]


def det(m):
    return m[0][0] if len(m) == 1 else sum((-1) ** j * a * det(rest(m, 0, j)) for j, a in enumerate(m[0]))


def changed(m, j, b):
    """The matrix with column j replaced by b."""
    return [[*r[:j], v, *r[j + 1:]] for r, v in zip(m, b, strict=True)]


def solve(m, b):
    return [Fraction(det(changed(m, j, b)), det(m)) for j in range(len(m))]


def cofactors(m):
    n = range(len(m))
    return [[(-1) ** (i + j) * det(rest(m, i, j)) for j in n] for i in n]


def turned(m):
    return [list(c) for c in zip(*m, strict=True)]


def tops(m, b):
    return [det(changed(m, j, b)) for j in range(len(m))]


if __name__ == '__main__':
    assert det(A) == 5 and tops(A, B) == [10, 15] and solve(A, B) == [2, 3]
    assert 2 * 2 + 3 == 7 and 2 + 3 * 3 == 11
    # b goes back along the grey side by three steps: (7, 11) - 3 (1, 3) = (4, 2) = 2 (2, 1)
    assert (7 - 3, 11 - 9) == (4, 2) and det([[4, 1], [2, 3]]) == 10
    # the witness
    again = [[2, 1], [4, 2]]
    assert det(again) == 0 and tops(again, [7, 14]) == [0, 0] and tops(again, [7, 15]) == [-1, 2]
    assert all(2 * x + y == 7 and 4 * x + 2 * y == 14 for x, y in ((1, 5), (2, 3), (3, 1)))
    ones = [[1, 1, 1]] * 3
    assert det(ones) == 0 and tops(ones, [1, 2, 3]) == [0, 0, 0]
    # the table for all slips
    assert turned(cofactors(A)) == [[3, -1], [-1, 2]]
    assert solve(A, [Fraction(15, 2), 11]) == [Fraction(23, 10), Fraction(29, 10)]
    assert det(THREE) == 7 and cofactors(THREE) == [[1, 3, -1], [-2, 1, 2], [6, -3, 1]]
    assert turned(cofactors(THREE)) == [[1, -2, 6], [3, 1, -3], [-1, 2, 1]]
    assert tops(THREE, FIVES) == [7, 14, 7] and solve(THREE, FIVES) == [1, 2, 1]
    # the table that shows the turning, and the lines of the text for three kinds
    assert cofactors([[2, 5], [1, 3]]) == [[3, -1], [-5, 2]] and det([[2, 5], [1, 3]]) == 1
    assert -(0 * 1 - 3 * 1) == 3 and 1 * 1 + 2 * 3 + 0 * -1 == 7 and 1 * 5 - 2 * 5 + 6 * 2 == 7
    # the cost for 100 kinds
    assert round(2 * 100 ** 3 / 3, -4) == 670_000 and round(101 * 2 * 100 ** 3 / 3, -6) == 67_000_000
    # think about it
    assert (det([[1, 2], [3, -1]]), tops([[1, 2], [3, -1]], [4, 5])) == (-7, [-14, -7])
    assert det([[4, 3], [1, 1]]) == 1 and turned(cofactors([[4, 3], [1, 1]])) == [[1, -3], [-1, 4]]
    for t in (0, 1, 5, 9):
        assert solve([[1, 2], [2, t]], [3, 6]) == [3, 0]
    assert det([[1, 2], [2, 4]]) == 0
    print('all sums agree')
