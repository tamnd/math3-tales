"""The sums of A2 10.4: the signature of a real quadratic form."""
from fractions import Fraction as F
from itertools import product

DAY = [((1, 0), F(1)), ((-2, 1), F(-3))]
NIGHT = [((F(1, 2), F(1, 2)), F(3, 2)), ((F(1, 2), F(-1, 2)), F(-1, 2))]
FLOOR = [[1, 2], [2, 1]]
SPACE = [[1, 2, 3], [2, 4, 5], [3, 5, 6]]
BELT = [[2, 1, 0], [1, 2, 1], [0, 1, 2]]
EIGHT = [[0, 1, 0, 0, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0, 0, 0], [0] * 8, [0] * 8,
         [0, 0, 0, 0, 0, -1, 0, 0], [0, 0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, -1], [0, 0, 0, 0, 0, 0, 1, -1]]


def read(a, u, v):
    return sum(u[i] * a[i][j] * v[j] for i in range(len(u)) for j in range(len(v)))


def det(a):
    if not a:
        return 1
    return sum((-1) ** j * a[0][j] * det([r[:j] + r[j + 1:] for r in a[1:]]) for j in range(len(a)))


def corners(a):
    return [det([r[:k] for r in a[:k]]) for k in range(len(a) + 1)]


def signature(a):
    """The numbers of plus, minus and zero squares, by clearing rows and columns with fractions."""
    a, n, d = [[F(v) for v in r] for r in a], len(a), []

    def add(i, j, c):
        a[i] = [p + c * q for p, q in zip(a[i], a[j], strict=True)]
        for r in a:
            r[i] += c * r[j]
    left = list(range(n))
    while left:
        k = next((k for k in left if a[k][k]), None)
        if k is None:
            pair = next(((i, j) for i in left for j in left if a[i][j]), None)
            if pair is None:
                break
            add(*pair, 1)
            continue
        for i in left:
            if i != k:
                add(i, k, -a[i][k] / a[k][k])
        d.append(a[k][k])
        left.remove(k)
    plus = sum(v > 0 for v in d)
    return plus, len(d) - plus, n - len(d)


def kinds(n):
    return [(p, m, n - p - m) for p in range(n, -1, -1) for m in range(n - p, -1, -1)]


if __name__ == '__main__':
    for x, y in product(range(-6, 7), repeat=2):
        q = x * x + 4 * x * y + y * y
        assert q == (x + 2 * y) ** 2 - 3 * y * y == F(3, 2) * (x + y) ** 2 - F(1, 2) * (x - y) ** 2 == read(FLOOR, (x, y), (x, y))
    for rods in (DAY, NIGHT):
        assert all(read(FLOOR, v, v) == d for v, d in rods) and read(FLOOR, rods[0][0], rods[1][0]) == 0
    assert signature(FLOOR) == (1, 1, 0) and corners(FLOOR) == [1, 1, -3]
    assert signature(SPACE) == (2, 1, 0) and corners(SPACE) == [1, 1, 0, -1]
    assert signature(BELT) == (3, 0, 0) and corners(BELT) == [1, 2, 3, 4]
    for x in (3, -1):
        assert det([[1 - x, 2], [2, 1 - x]]) == 0
    # the eigenvalues of SPACE: one below 0, one between 0 and 1, one above 11
    p = [det([[SPACE[i][j] - (x if i == j else 0) for j in range(3)] for i in range(3)]) for x in (F(-1), F(0), F(1), F(11), F(12))]
    assert p[0] > 0 > p[1] and p[2] > 0 and p[3] > 0 > p[4]
    assert len(kinds(2)) == 6 and len(kinds(3)) == 10
    # corners and squares agree if no corner is 0
    for a, b, c, d, e, f in product((-1, 1, 2), repeat=6):
        m = [[a, b, c], [b, d, e], [c, e, f]]
        k = corners(m)
        if 0 not in k:
            assert signature(m)[1] == sum(p * q < 0 for p, q in zip(k, k[1:], strict=False))
    # x^2 + 2axy + y^2
    for a in (F(-2), F(-1), F(-1, 2), F(0), F(1, 2), F(99, 100), F(1), F(101, 100), F(2)):
        want = (2, 0, 0) if abs(a) < 1 else (1, 0, 1) if abs(a) == 1 else (1, 1, 0)
        assert signature([[1, a], [a, 1]]) == want
    # Number Eight: v with T v
    two = [[F(EIGHT[i][j] + EIGHT[j][i], 2) for j in range(8)] for i in range(8)]
    assert signature(two) == (1, 2, 5)
    beat = lambda v: [v[1], v[2], 0, 0, -v[5], v[4], -v[7], v[6] - v[7]]
    for v in product((-1, 0, 1), repeat=8):
        assert beat(v) == [sum(p * q for p, q in zip(r, v, strict=True)) for r in EIGHT]
        assert read(EIGHT, v, v) == v[1] * (v[0] + v[2]) - v[7] ** 2
    # the questions
    assert signature([[0, 1], [1, 0]]) == (1, 1, 0) and signature([[1, 3], [3, 9]]) == (1, 0, 1)
    assert signature([[1, 0, 0], [0, 0, 1], [0, 1, 0]]) == (2, 1, 0)
    print('ok')
