"""The numbers of the workshop of Chapter 5: the swaps of the play, the pea on the table, the nine squares and the puzzles."""
from fractions import Fraction as F
from itertools import product

EAST, NORTH, UP = (1, 0, 0), (0, 1, 0), (0, 0, 1)
CUSTOMERS = ((0, 2, 1), (1, 1, 1), (1, 3, 2), (1, 0, 1), (5, -3, 8))  # the same list is in play.js
KNIFE, FORK, SPOON = (3, 0), (2, 2), (-1, 2)
SIDES = ((2, 1, 2), (0, 3, 0), (1, 0, 1))      # left = right
ENDS = ((1, 0, 2), (3, 1, 0), (1, 0, 2))       # top = bottom


def rank(rows):
    rows, r = [[F(x) for x in row] for row in rows], 0
    for c in range(len(rows[0]) if rows else 0):
        k = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if k is None:
            continue
        rows[r], rows[k] = rows[k], rows[r]
        for i in range(r + 1, len(rows)):
            m = rows[i][c] / rows[r][c]
            rows[i] = [x - m * y for x, y in zip(rows[i], rows[r], strict=True)]
        r += 1
    return r


def det(a, b, c):
    return a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0]) + a[2] * (b[0] * c[1] - b[1] * c[0])


def recipe(board, w):
    d = det(*board)
    return [F(det(*(w if i == k else v for i, v in enumerate(board))), d) for k in range(3)]


def play(board, old, customers):
    """Each way through the play. The value is the set of the weights that can be on the screen."""
    if not customers:
        assert not old
        return set()
    w, seen = customers[0], set()
    weights = recipe(board, w)
    seen |= set(weights)
    can = [k for k in old if weights[k]]
    if w in (CUSTOMERS[2], CUSTOMERS[4]):
        assert not can
        return seen | play(board, old, customers[1:])
    assert can
    for k in old:
        after = [w if i == k else v for i, v in enumerate(board)]
        assert (rank(after) == 3) == (k in can)
        if k in can:
            seen |= play(after, [i for i in old if i != k], customers[1:])
    return seen


def corner(p):
    return p[0][0] + p[2][2] - p[0][2] - p[2][0]


def plus(p, q):
    return tuple(tuple(a + b for a, b in zip(r, s, strict=True)) for r, s in zip(p, q, strict=True))


def mirrored(change):
    """The nine single lamps, each added to its mirror picture. They span the pictures that the mirror does not change."""
    pictures = []
    for r, c in product(range(3), repeat=2):
        p = [0] * 9
        for i, j in {(r, c), change(r, c)}:
            p[3 * i + j] = 1
        pictures.append(p)
    return pictures


if __name__ == '__main__':
    weights = play([EAST, NORTH, UP], [0, 1, 2], CUSTOMERS)
    print('weights in the play:', ' '.join(map(str, sorted(weights))))
    assert recipe([EAST, NORTH, UP], CUSTOMERS[0]) == [0, 2, 1]
    # the way to play that the text shows
    w1, w2, w3 = CUSTOMERS[0], CUSTOMERS[1], CUSTOMERS[3]
    assert recipe([EAST, w1, UP], CUSTOMERS[1]) == [1, F(1, 2), F(1, 2)]
    assert recipe([EAST, w1, w2], CUSTOMERS[2]) == [0, 1, 1]
    assert recipe([EAST, w1, w2], CUSTOMERS[3]) == [-1, -1, 2]
    assert recipe([w3, w1, w2], CUSTOMERS[4]) == [14, 3, -9]
    # the pea: one knife along, one spoon along and one fork back
    assert [k + g - f for k, g, f in zip(KNIFE, SPOON, FORK, strict=True)] == [0, 0]
    assert rank([KNIFE, FORK]) == rank([KNIFE, SPOON]) == rank([FORK, SPOON]) == 2
    assert rank([(*KNIFE, 0), (*FORK, 0), (0, 1, 1)]) == 3
    # the nine squares
    left, top = mirrored(lambda r, c: (r, 2 - c)), mirrored(lambda r, c: (2 - r, c))
    both = [[1 if (i, j) in {(r, c), (2 - r, c), (r, 2 - c), (2 - r, 2 - c)} else 0 for i in range(3) for j in range(3)] for r in range(3) for c in range(3)]
    assert (rank(left), rank(top), rank(both), rank(left + top)) == (6, 6, 4, 8)
    assert all(p[0] + p[8] - p[2] - p[6] == 0 for p in left + top)
    assert corner(plus(SIDES, ENDS)) == 0 and corner(((1, 0, 0), (0, 0, 0), (0, 0, 0))) == 1
    # the puzzles
    four = [(1, 0, 0), (0, 1, 0), (1, 1, 0), (0, 0, 1)]
    assert [rank(four[:k] + four[k + 1:]) for k in range(4)] == [3, 3, 3, 2]
    a, b = (1, 2, 0), (2, 4, 1)
    assert [rank([a, b, e]) for e in (EAST, NORTH, UP)] == [3, 3, 2]
    assert (3 + 2, 3 - 2) == (5, 1)
    m = [(1, 0, 1, 2), (0, 1, 1, 3), (1, 1, 2, 5)]
    assert rank(m) == 2 and all(x + y == z for x, y, z in zip(*m, strict=True))
    assert 2 + 3 * 1 - 5 == 0 and 5 + 5 - 8 == 2 and 100 - 3 == 97
    print('ok')
