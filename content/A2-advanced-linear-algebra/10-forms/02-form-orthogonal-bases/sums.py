"""The sums of A2 10.2: clear the cross terms of a symmetric form."""
from fractions import Fraction as F
from itertools import product

A = [[1, 2], [2, 1]]
C = [[0, 2], [2, 0]]
T = [[1, 2, 3], [2, 4, 5], [3, 5, 6]]
RODS = [(1, 0), (-2, 1)]
DIAGONALS = [(1, 1), (1, -1)]
N = 1.5


def floor(x, y):
    return x * x + 4 * x * y + y * y


def read(a, u, v):
    return sum(u[i] * a[i][j] * v[j] for i in range(len(u)) for j in range(len(v)))


def clear(a):
    """The rods and their readings: an orthogonal basis for the symmetric plate a, over the fractions."""
    n = len(a)
    left = [tuple(F(int(i == j)) for j in range(n)) for i in range(n)]
    rods = []
    while left:
        k = next((k for k, v in enumerate(left) if read(a, v, v)), None)
        if k is None:
            pair = next(((i, j) for i in range(len(left)) for j in range(i) if read(a, left[i], left[j])), None)
            if pair is None:
                rods += left
                break
            i, j = pair
            left[i] = tuple(p + q for p, q in zip(left[i], left[j], strict=True))
            k = i
        v = left.pop(k)
        rods.append(v)
        left = [tuple(p - read(a, v, w) / read(a, v, v) * q for p, q in zip(w, v, strict=True)) for w in left]
    return rods, [read(a, v, v) for v in rods]


def steps():
    """The plates of the example with three variables, row and column steps together."""
    a = [[F(v) for v in r] for r in T]
    seen = [a]

    def add(a, i, j, c):  # row i gets c times row j, and column i gets c times column j
        a = [r[:] for r in a]
        a[i] = [p + c * q for p, q in zip(a[i], a[j], strict=True)]
        for r in a:
            r[i] += c * r[j]
        return a
    a = add(add(a, 1, 0, -2), 2, 0, -3)
    seen.append(a)
    seen.append(add(a, 1, 2, F(-1, 3)))
    return seen


if __name__ == '__main__':
    span = range(-6, 7)
    for x, y in product(span, span):
        assert floor(x, y) == (x + 2 * y) ** 2 - 3 * y * y == read(A, (x, y), (x, y))
        assert 4 * x * y == (x + y) ** 2 - (x - y) ** 2 == read(C, (x, y), (x, y))
    assert [floor(*p) for p in [(1, 0), (0, 1), (1, 1), (1, -1)]] == [1, 1, 6, -2]
    assert [[read(A, u, v) for v in RODS] for u in RODS] == [[1, 0], [0, -3]]
    assert [[read(C, u, v) for v in DIAGONALS] for u in DIAGONALS] == [[4, 0], [0, -4]]
    assert clear(A) == ([(1, 0), (-2, 1)], [1, -3])
    for x, y, z in product(range(-3, 4), repeat=3):
        q = x * x + 4 * y * y + 6 * z * z + 4 * x * y + 6 * x * z + 10 * y * z
        assert q == read(T, (x, y, z), (x, y, z)) == (x + 2 * y + 3 * z) ** 2 - 3 * (z + F(y, 3)) ** 2 + F(y * y, 3)
    assert steps()[1] == [[1, 0, 0], [0, 0, -1], [0, -1, -3]] and steps()[2] == [[1, 0, 0], [0, F(1, 3), 0], [0, 0, -3]]
    for a in (A, C, T):
        rods, d = clear(a)
        assert all(read(a, u, v) == 0 for u in rods for v in rods if u is not v)
    two = list(product((0, 1), repeat=2))
    assert all((u[0] * u[1] + u[1] * u[0]) % 2 == 0 for u in two) and any((u[0] * v[1] + u[1] * v[0]) % 2 for u in two for v in two)
    # the questions
    for x, y in product(span, span):
        assert x * x + 6 * x * y + 5 * y * y == (x + 3 * y) ** 2 - 4 * y * y
        assert x * x + 4 * x * y + 4 * y * y == (x + 2 * y) ** 2
    assert (F(5, 2) * 2) ** 2 + 39 == 64
    print('ok')
