"""The numbers of A2 3.6: plates counted by columns in front of the wall and by rows behind it, and Number Eight from both sides."""
from fractions import Fraction as Q

ONE = ((1, 2, 1), (2, 4, 2))
TWO = ((1, 1, 0), (0, 1, 1))
THREE = ((1, 0, 2), (0, 1, 3), (1, 1, 5))
CLOCK = ((1, 1, 0), (0, 1, 1), (1, 0, 1))        # rank 3 over the fractions, rank 2 over the clock with two hours
LOST = (1, -1, 1)                                # a push that the plate TWO does not notice
EIGHT = ((0, 1, 0, 0, 0, 0, 0, 0),
         (0, 0, 1, 0, 0, 0, 0, 0),
         (0, 0, 0, 0, 0, 0, 0, 0),
         (0, 0, 0, 0, 0, 0, 0, 0),
         (0, 0, 0, 0, 0, -1, 0, 0),
         (0, 0, 0, 0, 1, 0, 0, 0),
         (0, 0, 0, 0, 0, 0, 0, -1),
         (0, 0, 0, 0, 0, 0, 1, -1))
RANKS = [8, 6, 5, 4, 4]
SHOPS, DAYS = 1000, 365
COLUMN, ROW = (1, 2), (1, 2, 1)                  # ONE is this column times this row


def read(gauge, push):
    return sum(a * x for a, x in zip(gauge, push, strict=True))


def turned(plate):
    return tuple(zip(*plate, strict=True))


def rank(plate, p=0):
    """The number of independent rows, over the fractions or over the clock with p hours."""
    rows = [[Q(a) if not p else a % p for a in row] for row in plate]
    r = 0
    for c in range(len(rows[0])):
        k = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if k is None:
            continue
        rows[r], rows[k] = rows[k], rows[r]
        inv = pow(rows[r][c], -1, p) if p else 1 / rows[r][c]
        for i in range(r + 1, len(rows)):
            q = rows[i][c] * inv
            rows[i] = [(a - q * b) % p if p else a - q * b for a, b in zip(rows[i], rows[r], strict=True)]
        r += 1
    return r


def times(a, b):
    return tuple(tuple(read(row, col) for col in turned(b)) for row in a)


def after(k):
    """The plate of Number Eight after k beats."""
    m = tuple(tuple(int(i == j) for j in range(8)) for i in range(8))
    for _ in range(k):
        m = times(EIGHT, m)
    return m


if __name__ == '__main__':
    for plate, r in ((ONE, 1), (TWO, 2), (THREE, 2)):
        assert rank(plate) == rank(turned(plate)) == r
    assert ONE[1] == tuple(2 * a for a in ONE[0]) and turned(ONE)[1] == tuple(2 * a for a in turned(ONE)[0]) and turned(ONE)[2] == turned(ONE)[0]
    assert THREE[2] == tuple(a + b for a, b in zip(THREE[0], THREE[1], strict=True))
    c = turned(THREE)
    assert c[2] == tuple(2 * a + 3 * b for a, b in zip(c[0], c[1], strict=True))
    assert turned(TWO)[1] == tuple(a + b for a, b in zip(turned(TWO)[0], turned(TWO)[2], strict=True))
    # the gauges that come home as nothing
    assert all(2 * a - b == 0 for a, b in zip(*ONE, strict=True)) and all(a + b - d == 0 for a, b, d in zip(*THREE, strict=True))
    # rows and columns agree on every plate that we try, over the fractions and over two clocks
    small = [((a, b, d), (e, f, g)) for a in range(3) for b in range(3) for d in range(3) for e in range(3) for f in range(3) for g in range(3)]
    assert all(rank(m, p) == rank(turned(m), p) for m in small for p in (0, 2, 3))
    assert rank(CLOCK) == rank(turned(CLOCK)) == 3 and rank(CLOCK, 2) == rank(turned(CLOCK), 2) == 2
    # the test with the lost push
    assert all(read(row, LOST) == 0 for row in TWO) and read((1, -1, 0), LOST) == 2 and read((1, 0, -1), LOST) == 0
    assert tuple(a - b for a, b in zip(*TWO, strict=True)) == (1, 0, -1)
    span = range(-3, 4)
    for g in [(a, b, d) for a in span for b in span for d in span]:
        assert (read(g, LOST) == 0) == (rank((*TWO, g)) == 2)
    # Number Eight
    assert [read(row, (1,) * 8) for row in EIGHT] == [1, 1, 0, 0, -1, 1, -1, 0]
    assert [rank(after(k)) for k in range(5)] == RANKS == [rank(turned(after(k))) for k in range(5)]
    assert [j + 1 for j, col in enumerate(turned(EIGHT)) if not any(col)] == [1, 4] and [i + 1 for i, row in enumerate(EIGHT) if not any(row)] == [3, 4]
    assert after(4) != after(3) and all(not any(row) for row in after(3)[:4])
    # one column and one row
    assert tuple(tuple(a * b for b in ROW) for a in COLUMN) == ONE
    assert (SHOPS * DAYS, SHOPS + DAYS) == (365_000, 1_365)
    # each two-rowed determinant of the plate ONE is 0
    assert all(ONE[0][i] * ONE[1][j] - ONE[0][j] * ONE[1][i] == 0 for i in range(3) for j in range(3))
    # the questions: a plate with 4 rows and 6 columns; a mixture of rows; another plate
    assert 6 - 3 == 3 and 4 - 3 == 1
    ask = ((1, 0, 1), (0, 1, 2), (1, 1, 3))
    assert rank(ask) == 2 == rank(turned(ask)) and all(read(row, (1, 2, -1)) == 0 for row in ask)
    assert read((3, 1, 5), (1, 2, -1)) == 0 and read((1, 1, 1), (1, 2, -1)) == 2
    assert (3, 1, 5) == tuple(3 * a + b for a, b in zip(ask[0], ask[1], strict=True))
    print('ok')
