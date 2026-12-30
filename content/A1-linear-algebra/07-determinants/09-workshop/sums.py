"""The numbers of the workshop of A1 7: the field to order, the straws, the pond, the puzzles and the last gate."""
from math import hypot, isclose, pi, sqrt

FIELD = [[3, 1], [1, 2]]       # the columns are (3, 1) and (1, 2)
PONDS = [[[3, 1], [1, 2]], [[2, 0], [0, 2]], [[1, 2], [0, 1]], [[1, 3], [2, 1]], [[2, 2], [1, 1]]]
LAST = [[2, 1], [1, 2]]
STRAWS = {6: 60, 3: 30, 0: 0}  # height: area, for the long straw 10
POND, BOARD = 80, 20           # square hands, and the side of the square board in hands
CX, CY, R = .7, .3, sqrt(POND / BOARD ** 2 / pi)


def det(m):
    if len(m) == 1:
        return m[0][0]
    return sum((-1) ** j * m[0][j] * det([r[:j] + r[j + 1:] for r in m[1:]]) for j in range(len(m)))


def send(m, x, y):
    return m[0][0] * x + m[0][1] * y, m[1][0] * x + m[1][1] * y


def cells(k):
    """The squares with side 1/k that meet the pond on the board with side 1, and for each if it lies inside."""
    out = []
    for a in range(k):
        for b in range(k):
            near = hypot(max(a / k - CX, 0, CX - (a + 1) / k), max(b / k - CY, 0, CY - (b + 1) / k))
            far = hypot(max(abs(a / k - CX), abs((a + 1) / k - CX)), max(abs(b / k - CY), abs((b + 1) / k - CY)))
            if near < R:
                out.append((a, b, far <= R))
    return out


def bounds(k):
    c, one = cells(k), BOARD ** 2 / k ** 2
    return sum(w for *_, w in c) * one, len(c) * one


if __name__ == '__main__':
    assert det(FIELD) == 5 and [det(m) for m in PONDS] == [5, 4, 1, -5, 0]
    assert R < min(1 - CX, CY) and all(lo < 80 < hi for lo, hi in map(bounds, (10, 20, 40)))
    assert (bounds(10), bounds(40)) == ((48, 128), (71, 92))
    # one square with two long sides
    assert det([[4, 3], [1, 1]]) == 1 and hypot(4, 1) > 3 and hypot(3, 1) > 3
    # the straws: sides 10 and 6, the height is 6, 3 or 0
    assert all(10 * h == area for h, area in STRAWS.items())
    # puzzles
    assert 3 * 5 == 15 and 7 * 2 ** 3 == 56 and 7 * 2 == 14
    order = (4, 3, 2, 1)
    assert sum(order[i] > order[j] for i in range(4) for j in range(i + 1, 4)) == 6
    assert det([[2, 1, 0], [4, 5, 0], [7, 9, 3]]) == 18
    assert det([[3 - 4, 0], [0, 1 + 1]]) == -2 and det([[1 - 1, 0], [0, 3 + 4]]) == 0 and det([[-1, 0], [0, 4]]) == -4
    assert det([[3, 0], [0, 1]]) == det([[1, 0], [0, 3]]) == 3 and det([[-4, 0], [0, 1]]) == -4
    assert send([[1, 5], [0, 1]], 0, 1) == (5, 1) and round(sqrt(26), 1) == 5.1
    assert len(str(2 ** 1000)) == 302
    assert det([[2, 4], [3, 6]]) == 0 and not isclose(6 / 2, 10 / 3)
    assert 40 * 9 == 360
    # the notebook
    assert 101 * 1 == 101 and 27 - 21 == 6 and round(2.5 * pi, 2) == 7.85
    # the last gate
    assert [send(LAST, *v) for v in ((1, 0), (0, 1), (2, 1), (1, 1))] == [(2, 1), (1, 2), (5, 4), (3, 3)] and det(LAST) == 3
    print('all sums agree')
