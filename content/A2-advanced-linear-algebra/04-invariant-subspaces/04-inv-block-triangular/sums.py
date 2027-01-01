"""The numbers of A2 4.4: one machine measured with several sets of rods. All sums are exact."""
from fractions import Fraction
from itertools import combinations, product

T = ((2, 1), (1, 2))                              # the plate that Oliver polishes
U, W, W2 = (1, 1), (0, 1), (1, -1)                # the rod in the room, a first and a better second rod
ASK = ((1, 2, 0), (0, 3, 0), (4, 5, 6))           # the plate with three rods
ORDER = (2, 0, 1)                                 # e3, e1, e2
CRATES = ((1, -1, 1), (1, 1, 0), (0, 0, 2))       # the machine of 4.3
SHEAR = ((1, 1), (0, 1))


def apply(m, v):
    return tuple(sum(a * x for a, x in zip(row, v, strict=True)) for row in m)


def times(a, b):
    return tuple(tuple(sum(x * y for x, y in zip(row, col, strict=True)) for col in zip(*b, strict=True)) for row in a)


def address(v, rods):
    """The two numbers of v, measured with two rods (Cramer)."""
    (a, c), (b, d) = rods
    q = a * d - b * c
    return tuple(int(x) if x.denominator == 1 else x for x in (Fraction(v[0] * d - b * v[1], q), Fraction(a * v[1] - v[0] * c, q)))


def plate(m, rods):
    """The plate of m for the given rods: column j is the address of the answer to rod j."""
    return tuple(zip(*(address(apply(m, r), rods) for r in rods), strict=True))


def shuffled(m, order):
    """The plate after the rods are put into another order."""
    return tuple(tuple(m[i][j] for j in order) for i in order)


def asks(m, j):
    """The rods that the answer to rod j needs."""
    return {i for i in range(len(m)) if m[i][j]}


def det(m):
    if len(m) == 1:
        return m[0][0]
    return sum((-1) ** j * m[0][j] * det([row[:j] + row[j + 1:] for row in m[1:]]) for j in range(len(m)))


if __name__ == '__main__':
    assert apply(T, U) == (3, 3) and apply(T, W) == (1, 2) and apply(T, W2) == (1, -1)
    assert plate(T, (U, W)) == ((3, 1), (0, 1)) and plate(T, (W, U)) == ((1, 0), (1, 3)) and plate(T, (U, W2)) == ((3, 0), (0, 1))
    # who asks whom: the rooms among the rods, tested by the plate and by many vectors
    assert [asks(ASK, j) for j in range(3)] == [{0, 2}, {0, 1, 2}, {2}]
    rooms = [set(c) for k in (1, 2) for c in combinations(range(3), k) if all(asks(ASK, j) <= set(c) for j in c)]
    assert rooms == [{2}, {0, 2}]
    for c in ({0}, {1}, {2}, {0, 1}, {0, 2}, {1, 2}):
        inside = [v for v in product(range(-2, 3), repeat=3) if all(i in c for i in range(3) if v[i])]
        assert (c in rooms) == all(all(i in c for i in range(3) if apply(ASK, v)[i]) for v in inside)
    assert shuffled(ASK, ORDER) == ((6, 4, 5), (0, 1, 2), (0, 0, 3))
    # two marks on one slat: with the line of (1, 1) the answers share a slat, with the line of (1, 0) they do not
    for k in range(-5, 6):
        a, b = apply(T, (0, 1)), apply(T, (k, 1 + k))
        assert (b[0] - a[0], b[1] - a[1]) == (3 * k, 3 * k)
    assert apply(T, (1, 2)) == (4, 5) and apply(T, (1, 1)) == (3, 3) and (3 - 1, 3 - 2) == (2, 1)
    # determinants and characteristic polynomials, checked at more points than their degree
    assert det(T) == det(plate(T, (U, W))) == 3 and det(ASK) == 6 * 1 * 3 == 18
    for x in range(-5, 8):
        assert det([[x * (i == j) - T[i][j] for j in range(2)] for i in range(2)]) == (x - 3) * (x - 1) == x * x - 4 * x + 3
        assert det([[x * (i == j) - ASK[i][j] for j in range(3)] for i in range(3)]) == (x - 6) * (x - 1) * (x - 3)
        assert det([[x * (i == j) - CRATES[i][j] for j in range(3)] for i in range(3)]) == (x * x - 2 * x + 2) * (x - 2)
    # the shear keeps one line only
    grid = [v for v in product(range(-6, 7), repeat=2) if any(v)]
    assert all((v[0] * apply(SHEAR, v)[1] == v[1] * apply(SHEAR, v)[0]) == (v[1] == 0) for v in grid)
    # the questions
    m = ((3, 1), (0, 1))
    assert times(m, m) == ((9, 4), (0, 1)) and times(T, T) == ((5, 4), (4, 5)) and plate(times(T, T), (U, W)) == ((9, 4), (0, 1))
    q = ((4, 1), (2, 3))
    assert apply(q, (1, 1)) == (5, 5) and plate(q, ((1, 1), (0, 1))) == ((5, 1), (0, 2)) and det(q) == 10
    r = ((1, 0, 2), (3, 4, 5), (0, 0, 6))
    assert [asks(r, j) for j in range(3)] == [{0, 1}, {1}, {0, 1, 2}] and shuffled(r, (1, 0, 2)) == ((4, 3, 5), (0, 1, 2), (0, 0, 6))
    print('ok')
