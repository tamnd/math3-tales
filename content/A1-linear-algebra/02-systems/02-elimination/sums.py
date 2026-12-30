"""The numbers of A1 2.2: three notes, the staircase, two subtractions at the same moment, and another delivery."""
from fractions import Fraction as F

NOTES = [[1, 1, 1, 12], [2, 1, 1, 17], [1, 2, 3, 23]]
OTHER = [[1, 1, 1, 12], [1, 1, 2, 16], [1, 2, 3, 23]]
WEIGHTS = (5, 3, 4)  # ginger, pepper, coffee


def add(rows, i, k, j):
    """Row i becomes row i + k times row j."""
    new = [list(r) for r in rows]
    new[i] = [a + k * b for a, b in zip(rows[i], rows[j], strict=True)]
    return new


def fits(rows, x=WEIGHTS):
    return all(sum(a * b for a, b in zip(r, x, strict=False)) == r[-1] for r in rows)


def stairs(rows):
    """All tables on the way to the triangle. There is no swap: each pivot must be different from 0."""
    steps = [rows]
    for j in range(len(rows)):
        for i in range(j + 1, len(rows)):
            if steps[-1][i][j]:
                steps.append(add(steps[-1], i, -F(steps[-1][i][j], steps[-1][j][j]), j))
    return steps


STEPS = stairs(NOTES)

if __name__ == '__main__':
    assert fits(NOTES)
    # the lucky trick: the pepper and the coffee are in both notes
    assert add(NOTES, 1, -1, 0)[1] == [1, 0, 0, 5]
    assert add(NOTES, 2, -1, 0)[2] == [0, 1, 2, 11]
    # the staircase
    assert STEPS[1][1] == [0, -1, -1, -7] and STEPS[2][2] == [0, 1, 2, 11] and STEPS[3][2] == [0, 0, 1, 4]
    assert len(STEPS) == 4 and all(fits(s) for s in STEPS)
    # from the bottom to the top: coffee, pepper, ginger
    z = 4
    y = (-7 + z) / -1
    x = 12 - y - z
    assert (x, y, z) == WEIGHTS
    # the check in the first notes
    assert (5 + 3 + 4, 2 * 5 + 3 + 4, 5 + 2 * 3 + 3 * 4) == (12, 17, 23)
    # two subtractions at the same moment: two notes that say the same thing
    one, two = add(NOTES, 0, -1, 1)[0], add(NOTES, 1, -1, 0)[1]
    assert one == [-1, 0, 0, -5] and two == [1, 0, 0, 5] and [-a for a in one] == two
    assert fits([one, two, NOTES[2]], (5, 9, 0)) and not fits(NOTES, (5, 9, 0))
    # the other delivery: a zero in the place of the second pivot
    late = add(add(OTHER, 1, -1, 0), 2, -1, 0)
    assert late == [[1, 1, 1, 12], [0, 0, 1, 4], [0, 1, 2, 11]] and fits(late)
    # the multiplier when the pivot is 2 and the number below it is 3
    assert add([[2, 4, 10], [3, 1, 9]], 1, -F(3, 2), 0)[1] == [0, -5, -6]
    # think about it: x + y = 7 and 3x + y = 15; and the notes 2x + y = 11, 4x + y = 17
    assert add([[1, 1, 7], [3, 1, 15]], 1, -3, 0)[1] == [0, -2, -6] and fits([[1, 1, 7], [3, 1, 15]], (4, 3))
    # a fraction as the multiplier: 2x + 4y = 10 above 3x + 5y = 14
    assert [low - 1.5 * up for low, up in zip((3, 5, 14), (2, 4, 10), strict=True)] == [0, -1, -1]
    # after both subtractions at the same moment, pepper 9 and coffee 0 fit
    assert 5 + 2 * 9 + 3 * 0 == 23 and 5 + 9 + 0 != 12
    print('ok')
