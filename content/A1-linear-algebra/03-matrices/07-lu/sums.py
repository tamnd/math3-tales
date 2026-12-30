"""The numbers of A1 3.7: the three boxes, the card and the rest, two orders, the costs, the zero in the corner and the calculator with three digits."""

A = ((1, 2, 1), (2, 5, 3), (1, 5, 6))  # rows: tea, sugar, candles. Columns: box for one, picnic box, box for long evenings
L = ((1, 0, 0), (2, 1, 0), (1, 3, 1))
U = ((1, 2, 1), (0, 1, 1), (0, 0, 2))
FIRST, SECOND = (7, 17, 20), (3, 7, 8)
TINY = ((.0001, 1), (1, 1))
ROWS, SLIPS = 1000, 100
WORK, EACH = 2 * ROWS**3 / 3, 2 * ROWS**2


def product(a, b):
    return tuple(tuple(sum(x * y for x, y in zip(row, col, strict=True)) for col in zip(*b, strict=True)) for row in a)


def eliminate(m):
    """All the stages of the table and the numbers that are used."""
    stages, used, m = [m], [], [list(r) for r in m]
    for k in range(len(m)):
        for i in range(k + 1, len(m)):
            f = m[i][k] / m[k][k]
            m[i] = [x - f * y for x, y in zip(m[i], m[k], strict=True)]
            used.append((i, k, f))
            stages.append(tuple(tuple(r) for r in m))
    return stages, used


def down(b):
    c = []
    for row, v in zip(L, b, strict=True):
        c.append(v - sum(x * y for x, y in zip(row, c, strict=False)))
    return tuple(c)


def up(c):
    x = [0] * len(c)
    for i in reversed(range(len(c))):
        x[i] = (c[i] - sum(U[i][j] * x[j] for j in range(i + 1, len(c)))) / U[i][i]
    return tuple(x)


def three(v):
    """What the calculator with three digits shows."""
    return float(f'{v:.2e}')


def calculator(rows, right):
    (a, b), (c, d) = rows
    f = three(c / a)
    y = three(three(right[1] - three(f * right[0])) / three(d - three(f * b)))
    return three(three(right[0] - three(b * y)) / a), y


if __name__ == '__main__':
    stages, used = eliminate(A)
    assert stages[-1] == U and [f for *_, f in used] == [2, 1, 3] and product(L, U) == A
    assert stages[2] == ((1, 2, 1), (0, 1, 1), (0, 3, 5))
    assert down(FIRST) == (7, 3, 4) and up((7, 3, 4)) == (3, 1, 2)
    assert down(SECOND) == (3, 1, 2) and up((3, 1, 2)) == (2, 0, 1)
    for x, b in (((3, 1, 2), FIRST), ((2, 0, 1), SECOND)):
        assert tuple(sum(p * q for p, q in zip(row, x, strict=True)) for row in A) == b
    # one customer wants 1 tea and nothing else
    assert up(down((1, 1, 1))) == (4.5, -2.5, 1.5)
    # the costs in millions
    assert round(WORK / 1e6) == 667 and EACH / 1e6 == 2
    assert round((WORK + EACH) * SLIPS / 1e6, -2) == 66900 and round((WORK + EACH * SLIPS) / 1e6) == 867
    assert 70 < (WORK + EACH) * SLIPS / (WORK + EACH * SLIPS) < 78
    # the zero in the corner
    assert product(((0, 1), (1, 0)), ((0, 1), (1, 1))) == ((1, 1), (0, 1))
    # another number in the last column: the card stays. In the first or second column it does not
    for i in range(3):
        for j in range(3):
            other = tuple(tuple(v + (p == i and q == j) for q, v in enumerate(row)) for p, row in enumerate(A))
            assert ([f for *_, f in eliminate(other)[1]] == [2, 1, 3]) == (j == 2)
    assert (three(9999), three(9998), three(.9999)) == (10000, 10000, 1)
    # the slip was not changed: minus seven boxes of the first kind
    assert (1 * -7 + 1 * 10, 1 * 10) == (3, 10) and (0 * 7 + 1 * 3, 1 * 7 + 1 * 3) == (3, 10)
    # a pyramid of squares is about a third of the cube
    assert abs(2 * sum(k * k for k in range(1000)) / (2 / 3 * 1000 ** 3) - 1) < .002
    # the calculator: the true answer is about (1, 1)
    assert calculator(TINY, (1, 2)) == (0, 1)
    assert calculator(TINY[::-1], (2, 1)) == (1, 1)
    det = .0001 - 1
    assert abs((1 - 2) / det - 1.0001) < 1e-6 and abs((.0002 - 1) / det - .9999) < 1e-6
    # the questions
    assert product(((1, 0), (2, 1)), ((2, 3), (0, 1))) == ((2, 3), (4, 7))
    assert (2 * 0 + 3 * 1, 4 * 0 + 7 * 1) == (3, 7)
