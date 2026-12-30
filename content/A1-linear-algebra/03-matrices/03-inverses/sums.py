"""The numbers of A1 3.3: the way back, the press, the two bills of Edmund, and the sign that became a cheese."""
from fractions import Fraction as F

BOTH = ((2, 0), (0, 3))
M = ((2, 1), (1, 1))
BACK = ((1, -1), (-1, 2))
PRESS = ((1, 0), (0, 0))
SLY = ((1, 2), (2, 4))
STRETCH, TURN = ((2, 0), (0, 1)), ((0, -1), (1, 0))
SCALES = ((1, 2, 5), (4, 3, 2))
I = ((1, 0), (0, 1))
BILLS, PRICES = (11, 7), (4, 3)  # two tins of tea and one of biscuits, one tin of each


def product(a, b):
    if len(a[0]) != len(b):
        raise ValueError('the inner sizes do not match')
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))) for i in range(len(a)))


def times(m, x):
    return tuple(sum(a * b for a, b in zip(row, x, strict=True)) for row in m)


def area(m):
    (a, b), (c, d) = m
    return a * d - b * c


def inverse(m):
    (a, b), (c, d) = m
    n = F(area(m))
    return (d / n, -b / n), (-c / n, a / n)


def both_tables(m):
    """[A | I] becomes [I | inverse of A] with row operations. It returns the right half, or None if a pivot is missing."""
    n = len(m)
    t = [[F(v) for v in row] + [F(int(i == j)) for j in range(n)] for i, row in enumerate(m)]
    for j in range(n):
        p = next((i for i in range(j, n) if t[i][j]), None)
        if p is None:
            return None
        t[j], t[p] = t[p], t[j]
        t[j] = [v / t[j][j] for v in t[j]]
        for i in range(n):
            if i != j:
                t[i] = [v - t[i][j] * w for v, w in zip(t[i], t[j], strict=True)]
    return tuple(tuple(row[n:]) for row in t)


CHEESE = product(STRETCH, TURN)


if __name__ == '__main__':
    assert inverse(BOTH) == ((F(1, 2), 0), (0, F(1, 3)))
    assert inverse(M) == BACK == both_tables(M)
    assert product(BACK, M) == product(M, BACK) == I
    upside = ((F(1, 2), 1), (1, 1))  # each number of M upside down
    assert product(upside, M) == ((2, F(3, 2)), (3, 2)) != I
    assert times(M, (1, -1)) == (1, 0) and times(M, (-1, 2)) == (0, 1)
    assert times(PRESS, (1, 4)) == times(PRESS, (1, 1)) == (1, 0)
    assert times(SLY, (2, -1)) == (0, 0) and both_tables(SLY) is None and both_tables(PRESS) is None
    assert area(M) == 1 and area(SLY) == 0 and area(PRESS) == 0
    assert times(M, PRICES) == BILLS and times(BACK, BILLS) == PRICES
    assert (1 * 11 - 1 * 7, -1 * 11 + 2 * 7) == PRICES
    assert times(BACK, (9, 6)) == (3, 3)  # a week with other prices
    assert CHEESE == ((0, -2), (1, 0))
    assert inverse(TURN) == ((0, 1), (-1, 0))
    way_back = product(inverse(TURN), inverse(STRETCH))
    assert way_back == ((0, 1), (F(-1, 2), 0)) == inverse(CHEESE)
    assert product(way_back, CHEESE) == I != product(product(inverse(STRETCH), inverse(TURN)), CHEESE)
    assert [[2 - 1, 1 - 1, 1 - 0, 0 - 1], [1, 1, 0, 1]] == [[1, 0, 1, -1], [1, 1, 0, 1]]
    assert [1 - 1, 1 - 0, 0 - 1, 1 - -1] == [0, 1, -1, 2]
    assert times(SCALES, (11, 0, 5)) == times(SCALES, (0, 18, 0)) == (36, 54)
    tall, flat = ((1, 0), (0, 1), (0, 0)), ((1, 0, 0), (0, 1, 0))  # two numbers become three, and back
    assert product(flat, tall) == I and product(tall, flat) == ((1, 0, 0), (0, 1, 0), (0, 0, 0))
    assert times(flat, (3, 2, 5)) == (3, 2) and times(tall, (3, 2)) == (3, 2, 0)
    assert area(product(upside, M)) == F(-1, 2)  # a splinter with half of the area
    # answers
    assert inverse(((3, 1), (5, 2))) == ((2, -1), (-5, 3))
    assert area(((1, 3), (2, 6))) == 0 and area(((1, 3), (2, 7))) == 1
    lean = ((1, 1), (0, 1))
    assert inverse(lean) == ((1, -1), (0, 1))
