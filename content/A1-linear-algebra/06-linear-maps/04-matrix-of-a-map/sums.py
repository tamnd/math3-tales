"""The numbers of A1 6.4: a gate, the table with its columns, and two gates in a row."""


def T(v):
    """The gate without a label."""
    return (v[0] + 3 * v[1], 2 * v[0] + v[1])


def F(v):
    """The red gate of tale 6.1, which is not linear."""
    return (v[0] + 1, v[1])


A = [[1, 3], [2, 1]]
WRONG = [[1, 2], [3, 1]]  # the results written as rows
S = [[2, 0], [0, 1]]
FLAT = [[1, 0, 0], [0, 1, 0]]
SLOPE = [[0, 1, 0], [0, 0, 2]]  # parabolas to lines, bases 1, x, x^2 and 1, x
SLOPE_BACK = [[0, 1, 0], [2, 0, 0]]  # the same gate, basis x^2, x, 1 before it
KITCHEN = [[50, 200], [10, 80]]  # flour and sugar for a roll and for a cake


def use(m, v):
    return tuple(sum(a * b for a, b in zip(row, v, strict=True)) for row in m)


def times(m, n):
    """The matrix of "first n, then m"."""
    return [[sum(row[k] * n[k][j] for k in range(len(n))) for j in range(len(n[0]))] for row in m]


if __name__ == '__main__':
    assert T((1, 0)) == (1, 2) and T((0, 1)) == (3, 1) and T((4, 2)) == (10, 10) == use(A, (4, 2))
    assert tuple(4 * a + 2 * b for a, b in zip((1, 2), (3, 1), strict=True)) == (10, 10)
    assert all(T((x, y)) == use(A, (x, y)) for x in range(-5, 6) for y in range(-5, 6))
    assert use(WRONG, (4, 2)) == (8, 14)
    assert F((1, 0)) == (2, 0) and F((0, 1)) == (1, 1) and use([[2, 1], [0, 1]], (4, 2)) == (10, 2) and F((4, 2)) == (5, 2)
    assert use(FLAT, (3, 1, 5)) == (3, 1)
    assert use(SLOPE, (5, 3, 4)) == (3, 8) == use(SLOPE_BACK, (4, 3, 5))
    # the curve x^2 climbs by 2xh + h^2 from x to x + h
    assert all((x + h) ** 2 - x**2 == 2 * x * h + h * h for x in range(-3, 4) for h in range(-3, 4))
    assert use(KITCHEN, (12, 3)) == (1200, 360)
    assert times(S, A) == [[2, 6], [2, 1]] and times(A, S) == [[2, 3], [4, 1]]
    assert use(S, T((1, 0))) == (2, 2) and T(use(S, (1, 0))) == (2, 4)
    assert T((2, 0)) == (2, 4) and T((0, 1)) == (3, 1) and use(S, (1, 0)) == (2, 0) and use(S, (0, 1)) == (0, 1)
    assert 100 * 100 == 10000
    # think about it: the quarter turn and the gate that sends (1, 0) and (0, 1) to (3, 0) and (3, 0)
    assert use([[3, 3], [0, 0]], (1, -1)) == (0, 0)
    assert use([[0, -1], [1, 0]], (2, 1)) == (-1, 2)
    print('A1 6.4: all sums are right')
