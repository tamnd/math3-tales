"""The numbers of A2 5.4: the plate 1 2 over 3 4, its recipe x^2 - 5x - 2, and the table that cancels."""
from fractions import Fraction
from itertools import product


def mul(a, b):
    return [[sum(u * v for u, v in zip(row, col, strict=True)) for col in zip(*b, strict=True)] for row in a]


def one(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def mix(*parts):
    """The plate c1 M1 + c2 M2 + ... from pairs (c, M)."""
    n = len(parts[0][1])
    return [[sum(c * m[i][j] for c, m in parts) for j in range(n)] for i in range(n)]


def char2(a):
    """det(xI - a) for two dials, from the constant term up."""
    (p, q), (r, s) = a
    return [p * s - q * r, -(p + s), 1]


def put(c, a):
    """The recipe c, from the constant term up, with the plate a in the place of x."""
    out, power = mix((0, a)), one(len(a))
    for v in c:
        out, power = mix((1, out), (v, power)), mul(power, a)
    return out


def silent(m):
    return not any(v for row in m for v in row)


I = one(2)
A = [[1, 2], [3, 4]]
RECIPE = char2(A)
SQUARE = mul(A, A)
TRACE_LINE = mix((2, A), (-5, I))
B0 = mix((1, A), (-5, I))
AB0 = mul(A, B0)
CUBE = mul(SQUARE, A)
INVERSE = [[v / Fraction(2) for v in row] for row in B0]
D = [[2, 0, 0], [0, 2, 0], [0, 0, 3]]
PLATES = {n: (n * n + 1, n + 1) for n in (2, 3, 5, 10)}

if __name__ == '__main__':
    assert RECIPE == [-2, -5, 1] and SQUARE == [[7, 10], [15, 22]] == mix((5, A), (2, I)) and silent(put(RECIPE, A))
    assert TRACE_LINE == [[-3, 4], [6, 3]]
    assert B0 == [[-4, 2], [3, -1]] and AB0 == [[2, 0], [0, 2]]
    # the partner plate: (xI - A)(xI + B0) = (x^2 - 5x - 2) I at many x
    for x in range(-6, 7):
        left = mul(mix((x, I), (-1, A)), mix((x, I), (1, B0)))
        assert left == [[(x * x - 5 * x - 2) * v for v in row] for row in I]
    # the three lines, each multiplied from the left, and their sum
    assert mix((1, B0), (-1, A)) == mix((-5, I)) and mix((-1, AB0)) == mix((-2, I))
    lines = [SQUARE, mix((1, AB0), (-1, SQUARE)), mix((-1, AB0))]
    assert silent(mix(*[(1, m) for m in lines]))
    assert CUBE == mix((27, A), (10, I)) == [[37, 54], [81, 118]]
    assert INVERSE == [[-2, 1], [Fraction(3, 2), Fraction(-1, 2)]] and mul(A, INVERSE) == I == mul(INVERSE, A)
    # diag(2, 2, 3): characteristic (x-2)^2 (x-3) = x^3 - 7x^2 + 16x - 12, and (x-2)(x-3) is enough
    assert silent(put([-12, 16, -7, 1], D)) and silent(put([6, -5, 1], D)) and not silent(put([-2, 1], D)) and not silent(put([-3, 1], D))
    # no inverse: the constant term is 0
    assert char2([[1, 2], [2, 4]]) == [0, -5, 1]
    # all plates of two dials on the clocks with two, three and five hours
    for p in (2, 3, 5):
        for a, b, c, d in product(range(p), repeat=4):
            m = [[a, b], [c, d]]
            assert all(v % p == 0 for row in put(char2(m), m) for v in row)
    # the questions
    assert char2([[2, 1], [1, 1]]) == [1, -3, 1] and mul([[2, 1], [1, 1]], [[1, -1], [-1, 2]]) == I
    shear, power = [[1, 1], [0, 1]], I
    for _ in range(100):
        power = mul(power, shear)
    assert power == mix((100, shear), (-99, I)) == [[1, 100], [0, 1]]
    fib = [[1, 1], [1, 0]]
    assert [[v % 2 for v in row] for row in mul(fib, fib)] == [[v % 2 for v in row] for row in mix((1, fib), (1, I))]
    assert [[v % 2 for v in row] for row in mul(mul(fib, fib), fib)] == I
    print('ok')
