"""The numbers of A1 5.3: the red velvet box, two recipes for one place, a row of four keys and nine lamps."""
from fractions import Fraction as F

U, V, W = (1, 0), (0, 1), (1, 1)              # east, north and north-east
PLACE = (3, 2)
FIRST, SECOND = (3, 2, 0), (1, 0, 2)          # the turns that the two messengers bring
S1, S2 = (1, 1), (1, -1)                      # the two slanted keys
ROW = ((1, 2, 1), (2, 4, 2), (0, 1, 1), (1, 3, 2))  # the four keys on the bench, as columns
SPARE = (0, 0, 1)
LETTER = ('###', '.#.', '.#.')                # the letter T on nine lamps


def mix(weights, keys):
    return tuple(sum(c * k[i] for c, k in zip(weights, keys, strict=True)) for i in range(len(keys[0])))


def reduce(columns):
    """The reduced form of the matrix with these columns, as rows, and the numbers of the pivot columns."""
    rows, pivots, r = [[F(c[i]) for c in columns] for i in range(len(columns[0]))], [], 0
    for j in range(len(columns)):
        p = next((i for i in range(r, len(rows)) if rows[i][j]), None)
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        rows[r] = [x / rows[r][j] for x in rows[r]]
        for i in range(len(rows)):
            if i != r:
                rows[i] = [x - rows[i][j] * y for x, y in zip(rows[i], rows[r], strict=True)]
        pivots.append(j)
        r += 1
    return rows, pivots


if __name__ == '__main__':
    keys = (U, V, W)
    assert mix(FIRST, keys) == mix(SECOND, keys) == PLACE
    trip = tuple(a - b for a, b in zip(FIRST, SECOND, strict=True))
    assert trip == (2, 2, -2) and mix(trip, keys) == (0, 0)
    assert all(mix((3 - t, 2 - t, t), keys) == PLACE for t in range(-9, 10))
    # the slanted pair: half the sum and half the difference
    assert mix((F(5, 2), F(1, 2)), (S1, S2)) == PLACE
    assert all(mix((F(x + y, 2), F(x - y, 2)), (S1, S2)) == (x, y) for x in range(-5, 6) for y in range(-5, 6))
    # the row of four keys
    a, b, c, d = ROW
    assert b == tuple(2 * x for x in a) and d == mix((1, 1), (a, c))
    r, pivots = reduce(ROW)
    assert pivots == [0, 2] and r == [[1, 2, 0, 1], [0, 0, 1, 1], [0, 0, 0, 0]]
    assert reduce((a, c, SPARE))[1] == [0, 1, 2]                  # the spare key is not made of a and c
    assert reduce(((1, 0, 0), (0, 1, 0), a))[1] == [0, 1, 2]      # and a is not made of the pivot columns of R
    # the plane x + y + z = 0
    p, q = (-1, 1, 0), (-1, 0, 1)
    assert all(mix((y, z), (p, q)) == (-y - z, y, z) for y in range(-4, 5) for z in range(-4, 5))
    assert sum(row.count('#') for row in LETTER) == 5
    print('ok')
