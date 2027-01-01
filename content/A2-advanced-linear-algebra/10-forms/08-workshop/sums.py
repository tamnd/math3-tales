"""The sums of the workshop of A2 Chapter 10. Whole numbers and fractions only."""
from fractions import Fraction as F
from itertools import product
from math import gcd

# Each floor a x^2 + b xy + c y^2 as (a, b, c).
FLOORS = [(1, 4, 1), (1, 1, 1), (1, 2, 1)]
RODS = [(1, 0), (2, 1), (1, 1), (1, 2), (0, 1), (-1, 2), (-1, 1), (-2, 1)]


def height(f, v):
    return f[0] * v[0] ** 2 + f[1] * v[0] * v[1] + f[2] * v[1] ** 2


def twice(f, u, v):
    """Two times the reading of the meter for two arrows."""
    return 2 * f[0] * u[0] * v[0] + f[1] * (u[0] * v[1] + u[1] * v[0]) + 2 * f[2] * u[1] * v[1]


def partner(f, v):
    """A second rod of whole numbers, as short as possible, that reads 0 with v."""
    x, y = -(f[1] * v[0] + 2 * f[2] * v[1]), 2 * f[0] * v[0] + f[1] * v[1]
    if x == y == 0:
        return 1, 0
    k = gcd(x, y) * (1 if y > 0 or (y == 0 and x > 0) else -1)
    return x // k, y // k


def pair(f, v):
    w = partner(f, v)
    return w, height(f, v), height(f, w)


def clock(p):
    """The places with x^2 + y^2 = 0 on the clock with p hours."""
    return [(x, y) for x, y in product(range(p), repeat=2) if (x * x + y * y) % p == 0]


def det(m):
    if len(m) == 1:
        return m[0][0]
    return sum((-1) ** j * m[0][j] * det([r[:j] + r[j + 1:] for r in m[1:]]) for j in range(len(m)))


def read(m, u, v):
    return sum(u[i] * m[i][j] * v[j] for i, j in product(range(len(u)), repeat=2))


def rank(m, p=0):
    """The rank over the fractions, or on the clock with p hours."""
    m, r = [[x % p if p else F(x) for x in row] for row in m], 0
    for c in range(len(m[0])):
        k = next((i for i in range(r, len(m)) if m[i][c]), None)
        if k is None:
            continue
        m[r], m[k] = m[k], m[r]
        for i in range(r + 1, len(m)):
            a, b = m[i][c], m[r][c]
            m[i] = [b * x - a * y for x, y in zip(m[i], m[r], strict=True)]
            m[i] = [x % p if p else x for x in m[i]]
        r += 1
    return r


PRODUCTS = (1 * 3, 1 * 4, 2 * 3, 2 * 4)

if __name__ == '__main__':
    signs = []
    for f in FLOORS:
        seen = set()
        for v in RODS:
            w, a, b = pair(f, v)
            assert twice(f, v, w) == 0 and v[0] * w[1] != v[1] * w[0]
            # The product of the two readings is the determinant of the plate times a square.
            d = v[0] * w[1] - v[1] * w[0]
            assert 4 * a * b == (4 * f[0] * f[2] - f[1] ** 2) * d * d
            seen.add(tuple(sorted((a > 0) - (a < 0) for a in (a, b))))
            print(f, v, w, a, b)
        signs.append(seen)
    assert signs == [{(-1, 1)}, {(1, 1)}, {(0, 1)}]
    # Clocks.
    for p in (3, 7, 11):
        assert clock(p) == [(0, 0)]
    for p, n in ((5, 9), (13, 25), (17, 33)):
        assert len(clock(p)) == n == 2 * p - 1
    assert set(clock(13)) == {(x, k * x % 13) for x in range(13) for k in (5, 8)}
    assert sorted({x * x % 11 for x in range(11)}) == [0, 1, 3, 4, 5, 9] and 5 * 5 % 13 == 12
    assert sorted({x * x % 13 for x in range(13)}) == [0, 1, 3, 4, 9, 10, 12]
    # Puzzle 1.
    m, r = [[1, 3], [1, 2]], [(1, 1), (1, -1)]
    n = [[read(m, u, v) for v in r] for u in r]
    assert n == [[7, -3], [1, -1]] and det(m) == -1 and det(n) == -4 == det([[1, 1], [1, -1]]) ** 2 * det(m)
    # Puzzle 2, twice the plate of xy + yz + zx.
    m, r = [[0, 1, 1], [1, 0, 1], [1, 1, 0]], [(1, 1, 0), (-1, 1, 0), (-1, -1, 1)]
    assert [[F(read(m, u, v), 2) for v in r] for u in r] == [[1, 0, 0], [0, -1, 0], [0, 0, -1]]
    for x, y, z in product(range(-3, 4), repeat=3):
        assert x * y + y * z + z * x == F((x + y + 2 * z) ** 2, 4) - F((x - y) ** 2, 4) - z * z
    # Puzzle 3.
    assert all((x * x - y * y) % 4 != 2 for x, y in product(range(4), repeat=2))
    for k in range(1, 40):
        assert (k + 1) ** 2 - (k - 1) ** 2 == 4 * k and k * k - (k - 1) ** 2 == 2 * k - 1
    assert F(3, 2) ** 2 - F(1, 2) ** 2 == 2
    # Puzzle 4.
    m = [[2, 1, 0], [1, -1, 1], [0, 1, 3]]
    assert [det([row[:k] for row in m[:k]]) for k in (1, 2, 3)] == [2, -3, -11]
    for x, y, z in product(range(-3, 4), repeat=3):
        assert read(m, (x, y, z), (x, y, z)) == 2 * (x + F(y, 2)) ** 2 - F(3, 2) * (y - F(2, 3) * z) ** 2 + F(11, 3) * z * z
    # Puzzle 5.
    assert all(x * x - 4 * x * y + 4 * y * y == (x - 2 * y) ** 2 for x, y in product(range(-4, 5), repeat=2))
    # Puzzle 6: x^3 + y^3 - 3xy at (1 + h, 1 + k).
    for h, k in product(range(-3, 4), repeat=2):
        assert (1 + h) ** 3 + (1 + k) ** 3 - 3 * (1 + h) * (1 + k) == -1 + 3 * h * h - 3 * h * k + 3 * k * k + h ** 3 + k ** 3
    # Puzzle 7.
    m = [[0, 1, 0, 1], [-1, 0, 1, 0], [0, -1, 0, 1], [-1, 0, -1, 0]]
    r = [(1, 0, 0, 0), (0, 1, 0, 0), (1, 0, 1, 0), (0, -1, 0, 1)]
    assert [[read(m, u, v) for v in r] for u in r] == [[0, 1, 0, 0], [-1, 0, 0, 0], [0, 0, 0, 2], [0, 0, -2, 0]]
    assert det(m) == 4 and rank(m) == 4 and rank(m, 2) == 2
    # Puzzle 8: (t + x)(t - x) - (y - iz)(y + iz).
    for t, x, y, z in product(range(-2, 3), repeat=4):
        assert (t + x) * (t - x) - (y * y + z * z) == t * t - x * x - y * y - z * z
    assert 3 * 1 - 2 == 1 == 4 - 1 - 1 - 1
    # The next door.
    assert PRODUCTS == (3, 4, 6, 8) and 3 + 8 == 11 and 4 - 6 == -2 and 2 * 3 + 4 + 6 + 2 * 8 == 32
    print('ok')
