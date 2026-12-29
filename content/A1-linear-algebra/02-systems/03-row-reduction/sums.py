"""The numbers of A1 2.3: the three row operations and their undo, two routes to one reduced table, and the fourth note."""
from fractions import Fraction as F

NOTES = [[1, 1, 1, 12], [2, 1, 1, 17], [1, 2, 3, 23]]
TRIANGLE = [[1, 1, 1, 12], [0, -1, -1, -7], [0, 0, 1, 4]]
FOURTH = [3, 2, 2, 29]
WEIGHTS = (5, 3, 4)


def add(rows, i, k, j):
    new = [list(r) for r in rows]
    new[i] = [a + k * b for a, b in zip(rows[i], rows[j], strict=True)]
    return new


def times(rows, i, k):
    new = [list(r) for r in rows]
    new[i] = [k * a for a in rows[i]]
    return new


def swap(rows, i, j):
    new = [list(r) for r in rows]
    new[i], new[j] = new[j], new[i]
    return new


def stairs(rows):
    """An echelon form. A swap comes only if the pivot is 0."""
    rows, top = [[F(v) for v in r] for r in rows], 0
    for j in range(len(rows[0]) - 1):
        k = next((i for i in range(top, len(rows)) if rows[i][j]), None)
        if k is None:
            continue
        rows = swap(rows, top, k)
        for i in range(top + 1, len(rows)):
            rows = add(rows, i, -rows[i][j] / rows[top][j], top)
        top += 1
    return rows


def reduced(rows):
    """The reduced echelon form."""
    rows = stairs(rows)
    for i in reversed(range(len(rows))):
        j = next((j for j, v in enumerate(rows[i][:-1]) if v), None)
        if j is None:
            continue
        rows = times(rows, i, 1 / rows[i][j])
        for k in range(i):
            rows = add(rows, k, -rows[k][j], i)
    return rows


def rank(rows):
    return sum(any(r[:-1]) for r in stairs(rows))


def fits(rows, x=WEIGHTS):
    return all(sum(a * b for a, b in zip(r, x, strict=False)) == r[-1] for r in rows)


TIDY = [TRIANGLE, times(TRIANGLE, 1, -1)]
TIDY.append(add(TIDY[-1], 1, -1, 2))
TIDY.append(add(add(TIDY[-1], 0, -1, 2), 0, -1, 1))
OLIVER = stairs(swap(NOTES, 0, 2))

if __name__ == '__main__':
    # each operation and its undo
    assert add(add(NOTES, 1, -2, 0), 1, 2, 0) == NOTES
    assert times(times(NOTES, 1, 3), 1, F(1, 3)) == NOTES and swap(swap(NOTES, 0, 2), 0, 2) == NOTES
    assert times(NOTES, 1, 0)[1] == [0, 0, 0, 0] and add(NOTES, 1, -1, 1)[1] == [0, 0, 0, 0]
    # the lines of tea and cinnamon: x + y = 10, 2x + y = 16; then y = 4; then x = 6
    tea = [[1, 1, 10], [2, 1, 16]]
    one = add(tea, 1, -2, 0)
    assert one[1] == [0, -1, -4] and add(times(one, 1, -1), 0, -1, 1) == [[1, 0, 6], [0, 1, 4]]
    # from the triangle to the reduced form
    assert stairs(NOTES) == TRIANGLE
    assert TIDY[1][1] == [0, 1, 1, 7] and TIDY[2][1] == [0, 1, 0, 3]
    assert add(TIDY[2], 0, -1, 2)[0] == [1, 1, 0, 8] and TIDY[3] == [[1, 0, 0, 5], [0, 1, 0, 3], [0, 0, 1, 4]] == reduced(NOTES)
    # two routes
    assert OLIVER == [[1, 2, 3, 23], [0, -3, -5, -29], [0, 0, -F(1, 3), -F(4, 3)]]
    assert OLIVER != stairs(NOTES) and reduced(swap(NOTES, 0, 2)) == reduced(NOTES)
    # the fourth note is the sum of the first two
    assert [a + b for a, b in zip(NOTES[0], NOTES[1], strict=True)] == FOURTH
    four = [*NOTES, FOURTH]
    assert stairs(four)[3] == [0, 0, 0, 0] and rank(four) == 3 and fits(four)
    # the same note with 30 in the last column is a contradiction
    assert stairs([*NOTES, [3, 2, 2, 30]])[3] == [0, 0, 0, 1]
    # think about it
    assert rank([[1, 2, 5], [2, 4, 10], [3, 6, 15]]) == 1
    print('ok')
