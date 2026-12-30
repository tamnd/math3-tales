"""The numbers of A1 6.3: what went in, what vanished, what came out."""
from fractions import Fraction


def Q(v):
    """The gate that packs: three directions in, two out."""
    return (v[0] + v[1], v[2])


def D(v):
    """The gate at the window: two directions in, a whole plane on the far side, but only one direction comes out."""
    return (v[0] + v[1], 2 * v[0] + 2 * v[1])


# name: went in, vanished, came out, size of the far side
LEDGER = dict(flat=(3, 1, 2, 2), scales=(2, 1, 1, 1), floor=(2, 0, 2, 3), window=(2, 1, 1, 2))

P = (1, -3, 2)  # 1 - 3x + 2x^2
POINTS = [(0, 1), (1, 0), (2, 3)]


def value(p, x):
    return sum(c * x ** k for k, c in enumerate(p))


def rank(rows):
    rows, r = [[Fraction(x) for x in row] for row in rows], 0
    for c in range(len(rows[0])):
        best = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if best is None:
            continue
        rows[r], rows[best] = rows[best], rows[r]
        rows[r] = [x / rows[r][c] for x in rows[r]]
        rows = [row if i == r else [a - row[c] * b for a, b in zip(row, rows[r], strict=True)] for i, row in enumerate(rows)]
        r += 1
    return r


if __name__ == '__main__':
    assert D((1, 0)) == D((0, 1)) == (1, 2) and D((3, 1)) == (4, 8) and D((2, 0)) == (2, 4) and D((1, -1)) == (0, 0)
    assert Q((1, -1, 0)) == (0, 0) and Q((1, 0, 0)) == Q((0, 1, 0)) == (1, 0) and Q((0, 0, 1)) == (0, 1)
    assert Q((2, 3, 7)) == Q((4, 1, 7)) == (5, 7)
    assert rank([[1, 1, 0], [0, 0, 1]]) == 2 and rank([[1, 1], [2, 2]]) == 1 and rank([[1, 0], [0, 1], [0, 0]]) == 2 and rank([[1, 1]]) == 1
    assert rank([[1, 0, 0], [0, 1, 0]]) == 2
    assert all(a == b + c and c <= d for a, b, c, d in LEDGER.values())
    # (2, 3, 7) = -3 (1, -1, 0) + 5 (1, 0, 0) + 7 (0, 0, 1)
    assert tuple(-3 * a + 5 * b + 7 * c for a, b, c in zip((1, -1, 0), (1, 0, 0), (0, 0, 1), strict=True)) == (2, 3, 7)
    assert [value(P, x) for x, _ in POINTS] == [y for _, y in POINTS]
    assert rank([[1, x, x * x] for x, _ in POINTS]) == 3
    assert 100 - 30 == 70
    # a curve bx + cx^2 has the heights b + c and 2b + 4c at 1 and 2, and the second less twice the first is 2c
    for b in range(-3, 4):
        for c in range(-3, 4):
            assert value((0, b, c), 1) == b + c and value((0, b, c), 2) == 2 * b + 4 * c and 2 * b + 4 * c - 2 * (b + c) == 2 * c
    # slope of slope: cubics are lists of four numbers; each step pushes one more direction to zero
    def slope(p):
        return [k * c for k, c in enumerate(p)][1:] + [0]
    basis, line = [[int(i == k) for i in range(4)] for k in range(4)], []
    for _ in range(4):
        basis = [slope(p) for p in basis]
        line.append(rank(basis))
    assert line == [3, 2, 1, 0]
    print('A1 6.3: all sums are right')
