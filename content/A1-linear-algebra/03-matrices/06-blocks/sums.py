"""The numbers of A1 3.6: the machine in four pieces, the order, the way back, the corner of the inverse and the trips to the cellar."""

A, B, D = ((2, 1), (1, 1)), ((1, 0), (2, 1)), ((1, 1), (1, 2))
ZERO, I = ((0, 0), (0, 0)), ((1, 0), (0, 1))
M = tuple(p + q for p, q in zip(A + ZERO, B + D, strict=True))  # rows: honey, cheese, tea, sugar. Columns: small and large, upper and lower village
X, Y = ((3,), (1,)), ((2,), (4,))


def product(a, b):
    assert len(a[0]) == len(b)
    return tuple(tuple(sum(x * y for x, y in zip(row, col, strict=True)) for col in zip(*b, strict=True)) for row in a)


def plus(a, b, c=1):
    return tuple(tuple(x + c * y for x, y in zip(p, q, strict=True)) for p, q in zip(a, b, strict=True))


def back(m):
    (a, b), (c, d) = m
    assert a * d - b * c == 1
    return ((d, -b), (-c, a))


UPPER, LOWER = plus(product(A, X), product(B, Y)), product(D, Y)
CORNER = tuple(tuple(-v for v in row) for row in product(product(back(A), B), back(D)))
# two 8 by 8 tables, a tray carries 16 numbers
N, TILE = 8, 4
BY_ROWS = N * (N * N // TILE**2)
BY_TILES = (N // TILE) ** 3
ALL_ROWS = 2 * N * N // TILE**2 + BY_ROWS  # the first table once, the result once, and the second table for each row
ALL_TILES = 2 * BY_TILES + N * N // TILE**2  # one tile of each table for each product, and the result

if __name__ == '__main__':
    assert M == ((2, 1, 1, 0), (1, 1, 2, 1), (0, 0, 1, 1), (0, 0, 1, 2))
    assert product(A, X) == ((7,), (4,)) and product(B, Y) == ((2,), (8,))
    assert UPPER == ((9,), (12,)) and LOWER == ((6,), (10,))
    assert product(M, X + Y) == UPPER + LOWER
    # the way back: the lower village first
    assert back(D) == ((2, -1), (-1, 1)) and back(A) == ((1, -1), (-1, 2))
    y = product(back(D), LOWER)
    x = product(back(A), plus(UPPER, product(B, y), -1))
    assert (x, y) == (X, Y)
    # the corner of the inverse is not the inverse of the corner
    assert CORNER == ((1, 0), (-4, 1)) and back(B) == ((1, 0), (-2, 1))
    whole = tuple(p + q for p, q in zip(back(A) + ZERO, CORNER + back(D), strict=True))
    unit = tuple(tuple(int(i == j) for j in range(4)) for i in range(4))
    assert product(M, whole) == unit == product(whole, M)
    wrong = tuple(p + q for p, q in zip(back(A) + ZERO, back(B) + back(D), strict=True))
    assert product(M, wrong) != unit
    assert product(wrong, UPPER + LOWER) == ((3,), (13,), (2,), (4,))  # Oliver's machine: 13 large parcels in place of 1
    assert product(back(A), UPPER) == ((-3,), (15,)) and product(back(A), product(B, y)) == ((-6,), (14,))
    assert (BY_ROWS, BY_TILES, ALL_ROWS, ALL_TILES) == (32, 8, 40, 20)
    # one column for each day, cut after the second day
    days = ((3, 0, 1), (1, 2, 1), (2, 1, 0), (4, 0, 5))
    p, q, r, s = (tuple(row[a:b] for row in days[c:d]) for c, d in ((0, 2), (2, 4)) for a, b in ((0, 2), (2, 3)))
    top = tuple(m + n for m, n in zip(plus(product(A, p), product(B, r)), plus(product(A, q), product(B, s)), strict=True))
    assert product(M, days) == top + product(D, days[2:])
    # the questions
    q = ((1, 2, 0), (3, 4, 0), (0, 0, 5))
    r = ((-2, 1, 0), (1.5, -.5, 0), (0, 0, .2))
    assert product(q, r) == ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    shear = tuple(p + q for p, q in zip(I + ZERO, B + I, strict=True))
    assert product(shear, shear) == tuple(p + q for p, q in zip(I + ZERO, plus(B, B) + I, strict=True))
