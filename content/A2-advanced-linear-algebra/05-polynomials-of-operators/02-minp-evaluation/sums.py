"""The numbers of A2 5.2: the plate 2 1 over 1 2 in the place of x."""


def mul(a, b):
    return [[sum(u * v for u, v in zip(row, col, strict=True)) for col in zip(*b, strict=True)] for row in a]


def mix(*parts):
    """The sum of k times plate for pairs (k, plate)."""
    first = parts[0][1]
    return [[sum(k * m[i][j] for k, m in parts) for j in range(len(first[0]))] for i in range(len(first))]


def one(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def go(a, v):
    return [sum(p * q for p, q in zip(row, v, strict=True)) for row in a]


def recipe(p, a):
    """p(a) for a list of coefficients, the constant first."""
    out, power = mix((0, a)), one(len(a))
    for k in p:
        out, power = mix((1, out), (k, power)), mul(power, a)
    return out


A, I = [[2, 1], [1, 2]], one(2)
SQUARE = mul(A, A)
SILENT = recipe([3, -4, 1], A)
WRONG = [[SQUARE[i][j] - 4 * A[i][j] + 3 for j in range(2)] for i in range(2)]
LESS_ONE, LESS_THREE = mix((1, A), (-1, I)), mix((1, A), (-3, I))
READINGS = {v: [list(v), go(A, v), go(SQUARE, v)] for v in ((1, 0), (0, 1))}
PUSH = [5, 1]
STEP = go(LESS_ONE, PUSH)
B = [[1, 1], [0, 1]]
AB, BA = mul(A, B), mul(B, A)
SWAP = recipe([1, -3, 1], A)
R = [[0, -1, 0], [1, 0, 0], [0, 0, 1]]
R_FLOOR, R_AXIS = recipe([1, 0, 1], R), recipe([-1, 1], R)

if __name__ == '__main__':
    zero = [[0, 0], [0, 0]]
    assert SQUARE == [[5, 4], [4, 5]] and SILENT == zero and WRONG == [[0, 3], [3, 0]]
    assert LESS_ONE == [[1, 1], [1, 1]] and LESS_THREE == [[-1, 1], [1, -1]]
    assert mul(LESS_ONE, LESS_THREE) == mul(LESS_THREE, LESS_ONE) == zero
    assert READINGS == {(1, 0): [[1, 0], [2, 1], [5, 4]], (0, 1): [[0, 1], [1, 2], [4, 5]]}
    for r in READINGS.values():
        assert [r[2][i] - 4 * r[1][i] + 3 * r[0][i] for i in range(2)] == [0, 0]
    assert go(A, PUSH) == [11, 7] and STEP == [6, 6] and go(LESS_THREE, STEP) == [0, 0]
    assert AB == [[2, 3], [1, 3]] and BA == [[3, 3], [1, 2]]
    plus, minus = mix((1, A), (1, B)), mix((1, A), (-1, B))
    assert mul(plus, minus) != mix((1, SQUARE), (-1, mul(B, B)))
    assert SWAP == [[0, 1], [1, 0]] and 9 - 9 + 1 == 1 and 1 - 3 + 1 == -1
    assert go(A, [1, 1]) == [3, 3] and go(A, [1, -1]) == [1, -1]
    assert go(SWAP, [1, 1]) == [1, 1] and go(SWAP, [1, -1]) == [-1, 1]
    assert R_FLOOR == [[0, 0, 0], [0, 0, 0], [0, 0, 2]] and R_AXIS == [[-1, -1, 0], [1, -1, 0], [0, 0, 0]]
    assert mul(R_FLOOR, R_AXIS) == mix((0, R))
    for p in ([1, 0, 1], [-1, 1], [2, 5, -1, 3]):
        assert mul(recipe(p, R), R) == mul(R, recipe(p, R))
    # the questions
    assert recipe([2, 0, 1], A) == [[7, 4], [4, 7]] and 9 + 2 == 11 and 1 + 2 == 3
    assert go([[7, 4], [4, 7]], [1, 1]) == [11, 11] and go([[7, 4], [4, 7]], [1, -1]) == [3, -3]
    d = [[0, 1, 0], [0, 0, 2], [0, 0, 0]]  # the derivative of a + bx + cx^2
    assert recipe([0, 0, 0, 1], d) == mix((0, d)) and recipe([0, 0, 1], d) == [[0, 0, 2], [0, 0, 0], [0, 0, 0]]
    print('ok')
