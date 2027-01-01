"""Numbers of A2 12.3: what a plate does to sheets, and the determinant as one number."""
from fractions import Fraction
from itertools import combinations, permutations, product

T, S, FLAT = ((2, 1), (1, 3)), ((0, 1), (2, 0)), ((1, 2), (2, 4))
M = ((1, 2, 0), (3, 1, 2), (0, 1, 1))
OUT, BACK = ((1, 0), (1, 1), (0, 2)), ((1, 2, 0), (0, 1, 3))
SHEETS = [((1, 0), (0, 1)), ((2, 0), (0, 1)), ((3, 0), (1, 2)), ((0, 2), (1, 1))]


def mul(a, b):
    return tuple(tuple(sum(x * y for x, y in zip(row, col, strict=True)) for col in zip(*b, strict=True)) for row in a)


def act(a, x):
    return tuple(sum(p * q for p, q in zip(row, x, strict=True)) for row in a)


def area(u, v):
    return u[0] * v[1] - u[1] * v[0]


def det(a):
    """The sum over all orders."""
    total, n = 0, len(a)
    for p in permutations(range(n)):
        term = (-1) ** sum(p[i] > p[j] for i in range(n) for j in range(i + 1, n))
        for i in range(n):
            term *= a[i][p[i]]
        total += term
    return total


def by_rows(a):
    """The second way: row operations with fractions."""
    a, out, n = [[Fraction(x) for x in row] for row in a], Fraction(1), len(a)
    for c in range(n):
        r = next((r for r in range(c, n) if a[r][c]), None)
        if r is None:
            return 0
        if r != c:
            a[c], a[r], out = a[r], a[c], -out
        out *= a[c][c]
        for r in range(c + 1, n):
            q = a[r][c] / a[c][c]
            a[r] = [x - q * y for x, y in zip(a[r], a[c], strict=True)]
    return out


def compound(a, k=2):
    """The plate for parcels with k edges: each place is a small determinant from k rows and k columns."""
    return tuple(tuple(det([[a[i][j] for j in cols] for i in rows]) for cols in combinations(range(len(a[0])), k)) for rows in combinations(range(len(a)), k))


if __name__ == '__main__':
    assert (act(T, (1, 0)), act(T, (0, 1))) == ((2, 1), (1, 3))
    after = [(act(T, u), act(T, v)) for u, v in SHEETS]
    assert [area(*s) for s in SHEETS] == [1, 2, 6, -2] and [area(*s) for s in after] == [5, 10, 30, -10]
    assert after[1] == ((4, 2), (1, 3)) and after[2] == ((6, 3), (4, 7)) and after[3] == ((2, 6), (3, 4))
    small = list(product(range(-2, 3), repeat=2))
    assert all(area(act(T, u), act(T, v)) == 5 * area(u, v) for u in small for v in small)
    # another tile: with 2 by 2 tiles both numbers are a quarter, and the factor stays. In the basis (1, 1), (0, 1) the matrix is new, the determinant is not
    p, q = ((1, 0), (1, 1)), ((1, 0), (-1, 1))
    assert mul(p, q) == ((1, 0), (0, 1)) and mul(q, mul(T, p)) == ((3, 1), (1, 2)) and det(((3, 1), (1, 2))) == 5
    assert act(T, (1, 1)) == (3, 4) == tuple(3 * a + b for a, b in zip((1, 1), (0, 1), strict=True))
    # two plates in a row
    assert det(T) == 5 and det(S) == -2 and mul(S, T) == ((1, 3), (4, 2)) and det(mul(S, T)) == -10
    assert mul(T, S) == ((2, 2), (6, 1)) and det(mul(T, S)) == -10
    assert act(S, (2, 1)) == (1, 4) and act(S, (1, 3)) == (3, 2) and area((1, 4), (3, 2)) == -10
    # the flat plate, and the way back
    assert det(FLAT) == 0 and act(FLAT, (2, -1)) == (0, 0) and act(FLAT, (1, 0)) == (1, 2) and act(FLAT, (0, 1)) == (2, 4)
    back = tuple(tuple(Fraction(x, 5) for x in r) for r in ((3, -1), (-1, 2)))
    assert mul(back, T) == ((1, 0), (0, 1)) and det(back) == Fraction(1, 5)
    # Number Eight: a plate with a column of zeros
    chain = [[0] * 8 for _ in range(8)]
    for i, j, x in ((0, 1, 1), (1, 2, 1), (4, 5, -1), (5, 4, 1), (6, 7, -1), (7, 6, 1), (7, 7, -1)):
        chain[i][j] = x
    assert [chain[i][0] for i in range(8)] == [0] * 8 and by_rows(chain) == 0
    # three edges: the plate for sheets
    c = compound(M)
    assert c == ((-5, 2, 4), (1, 1, 2), (3, 3, -1)) and det(M) == -7 == by_rows(M) and det(c) == 49 == by_rows(c)
    assert act(M, (1, 0, 0)) == (1, 3, 0) and act(M, (0, 0, 1)) == (0, 2, 1) and 1 * 2 - 3 * 0 == 2
    n = ((1, 0, 2), (0, 1, 1), (1, 1, 0))
    assert compound(mul(M, n)) == mul(compound(M), compound(n))
    # through the larger room and back. The columns of OUT, and the three places of the row
    assert tuple(zip(*OUT, strict=True)) == ((1, 1, 0), (0, 1, 2)) and (1 * 1 - 2 * 0, 1 * 3 - 0 * 0, 2 * 3 - 0 * 1) == (1, 3, 6)
    assert mul(BACK, OUT) == ((3, 2), (1, 7)) and det(mul(BACK, OUT)) == 19
    assert compound(BACK) == ((1, 3, 6),) and compound(OUT) == ((1,), (2,), (2,)) and 1 * 1 + 3 * 2 + 6 * 2 == 19
    assert det(mul(OUT, BACK)) == 0 == by_rows(mul(OUT, BACK))
    print('A2 12.3: ok')
