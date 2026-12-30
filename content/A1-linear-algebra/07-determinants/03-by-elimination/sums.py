"""The numbers of A1 7.3."""
from fractions import Fraction
from math import factorial, prod


def push(rows, i, j, k):
    """Row i plus k times row j."""
    return [[a + k * b for a, b in zip(row, rows[j], strict=True)] if n == i else list(row) for n, row in enumerate(rows)]


def swap(rows, i, j):
    rows = [list(r) for r in rows]
    rows[i], rows[j] = rows[j], rows[i]
    return rows


def det(rows):
    """By cofactors, so that it does not use the steps that it checks."""
    if len(rows) == 1:
        return rows[0][0]
    return sum((-1) ** j * a * det([[*r[:j], *r[j + 1:]] for r in rows[1:]]) for j, a in enumerate(rows[0]))


def work(n):
    """Divisions, products and subtractions of an elimination, and the products along the diagonal at the end."""
    return sum(k + 2 * k * k for k in range(1, n)) + n - 1


def formula(n):
    """Products and sums of the long formula, with n! products of n numbers."""
    return factorial(n) * (n - 1) + factorial(n) - 1


HALF, FIFTH = Fraction(1, 2), Fraction(2, 5)
FIELD = [[2, 1], [1, 3]]
FIELD2 = push(FIELD, 1, 0, -HALF)
FIELD3 = push(FIELD2, 0, 1, -FIFTH)

STORE = [[2, 1, 1], [4, 3, 3], [2, 2, 4]]
STEP1 = push(STORE, 1, 0, -2)
STEP2 = push(STEP1, 2, 0, -1)
STAIRS = push(STEP2, 2, 1, -1)
BOX = push(push(push(STAIRS, 0, 2, -HALF), 1, 2, -HALF), 0, 1, -1)
TIDY = [[2, 1, 1], [4, 3, 3], [1, 1, 2]]

SECOND = [[0, 2, 1], [1, 1, 1], [2, 0, 3]]
SECOND1 = swap(SECOND, 0, 1)
SECOND2 = push(SECOND1, 2, 0, -2)
SECOND3 = push(SECOND2, 2, 1, 1)
RACE = [3, 5, 10, 20]

if __name__ == '__main__':
    assert FIELD2 == [[2, 1], [0, 2.5]] and FIELD3 == [[2, 0], [0, 2.5]] and det(FIELD) == 5 == 2 * 2.5
    assert STEP1 == [[2, 1, 1], [0, 1, 1], [2, 2, 4]] and STEP2 == [[2, 1, 1], [0, 1, 1], [0, 1, 3]]
    assert STAIRS == [[2, 1, 1], [0, 1, 1], [0, 0, 2]] and BOX == [[2, 0, 0], [0, 1, 0], [0, 0, 2]]
    assert {det(m) for m in (STORE, STEP1, STEP2, STAIRS, BOX)} == {4} and det(TIDY) == 2
    assert SECOND1 == [[1, 1, 1], [0, 2, 1], [2, 0, 3]] and SECOND2[2] == [0, -2, 1] and SECOND3 == [[1, 1, 1], [0, 2, 1], [0, 0, 2]]
    assert det(SECOND) == -4 and det(SECOND3) == 4 and 24 / 6 == 4
    flat = push(push([[1, 1, 1], [1, 1, 2], [2, 2, 5]], 1, 0, -1), 2, 0, -2)
    assert flat == [[1, 1, 1], [0, 0, 1], [0, 0, 3]] and det(flat) == 0
    assert [factorial(n) for n in RACE] == [6, 120, 3628800, 2432902008176640000] and [work(n) for n in RACE] == [15, 74, 624, 5149]
    assert [formula(n) for n in RACE] == [17, 599, 36287999, 48658040163532799999] and 1500 < formula(20) / 1e9 / 3600 / 24 / 365.25 < 1550
    assert push([[2, 1, 1], [0, 0, 3], [0, 0, 2]], 2, 1, -Fraction(2, 3))[2] == [0, 0, 0]
    assert round(2 / 3 * 20 ** 3) == 5333
    assert prod([Fraction(1, 10)] * 100) == Fraction(1, 10 ** 100)
    # the two widest walls are the ones with the edges 2 and 3, and their area is the length of the cross product
    (a, b, c), (d, e, f) = STORE[1:]
    wall = ((b * f - c * e) ** 2 + (c * d - a * f) ** 2 + (a * e - b * d) ** 2) ** .5
    assert round(4 / wall, 2) == .34
    # the puzzles
    assert det([[3, 5, 7], [0, 2, 9], [0, 0, 4]]) == 24 and det([[1, 2, 3], [2, 4, 6], [5, 1, 1]]) == 0 and det([[1, 2], [3, 4]]) == -2
