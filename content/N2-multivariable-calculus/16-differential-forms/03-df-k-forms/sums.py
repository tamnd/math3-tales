"""The numbers of N2 16.3: the roof in two orders, the piece cut out of its box, three shadows, kinds of forms, brackets."""
from itertools import combinations, permutations, product
from math import comb, dist, isclose, sqrt

U, V = (2, .5), (.7, 1.5)
A, B = (1, 2, 0), (0, 1, 3)


def area(u, v):
    return u[0] * v[1] - u[1] * v[0]


def shadows(u, v):
    """dy^dz, dz^dx, dx^dy"""
    return tuple(u[i] * v[j] - u[j] * v[i] for i, j in ((1, 2), (2, 0), (0, 1)))


def sign(p):
    return (-1) ** sum(p[i] > p[j] for i, j in combinations(range(len(p)), 2))


def wedge(a, b):
    """Forms as {increasing list: number}."""
    out = {}
    for i, x in a.items():
        for j, y in b.items():
            if not set(i) & set(j):
                key = tuple(sorted(i + j))
                out[key] = out.get(key, 0) + sign(i + j) * x * y
    return {k: v for k, v in out.items() if v}


def det(rows):
    n, total = len(rows), 0
    for p in permutations(range(n)):
        term = sign(p)
        for i in range(n):
            term *= rows[i][p[i]]
        total += term
    return total


if __name__ == '__main__':
    # the roof
    assert isclose(area(U, V), 2.65) and isclose(area(V, U), -2.65) and area(U, U) == 0 and isclose(2 * 1.5, 3) and isclose(.5 * .7, .35)
    assert isclose(area((4, 1), V), 5.3) and isclose(area(U, (2.7, 2)), 2.65) and isclose(1 + 2.65, 3.65)
    # the box 2.7 by 2 less six corner pieces
    assert isclose(2.7 * 2, 5.4) and isclose(5.4 - 2 * (2 * .5 / 2) - 2 * (.7 * 1.5 / 2) - 2 * (.7 * .5), 2.65)
    # both wishes give the sign
    both = tuple(p + q for p, q in zip(U, V, strict=True))
    assert area(both, both) == 0 and isclose(area(U, V) + area(V, U), 0, abs_tol=1e-12)
    # the leaning piece
    assert shadows(A, B) == (6, -3, 1) and sum(shadows(A, B)) == 4 and isclose(sqrt(36 + 9 + 1), 6.78, abs_tol=.005)
    assert det([(1, 1, 1), A, B]) == 4 == 1 * 6 + 1 * -3 + 1 * 1
    # four steps in three directions: each answer of the opened brackets has a direction twice
    assert all(len(set(p)) < 4 for p in product(range(3), repeat=4))
    # its true area from the two lengths and the cosine
    la, lb = dist((0, 0, 0), A), dist((0, 0, 0), B)
    c = sum(p * q for p, q in zip(A, B, strict=True)) / la / lb
    assert isclose(la * lb * sqrt(1 - c * c), sqrt(46))
    # the kinds
    assert [[comb(n, k) for k in range(n + 1)] for n in (2, 3, 4)] == [[1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]
    # the brackets at many places
    for x in range(-3, 4):
        for y in range(-3, 4):
            assert wedge({(1,): y, (2,): x}, {(1,): 1, (2,): -1}) == ({(1, 2): -(x + y)} if x + y else {})
    assert -(2 + 1) == -3 and area((1, 2), (1, -1)) == -3

    def one(f, s):
        return f[0] * s[0] + f[1] * s[1]
    first, second, a, b = (1, 2), (1, -1), (1, 0), (0, 1)
    assert [one(first, a), one(first, b), one(second, a), one(second, b)] == [1, 2, 1, -1]
    assert one(first, a) * one(second, b) - one(first, b) * one(second, a) == -3
    twice = {(1, 2): 1, (3, 4): 1}
    assert wedge(twice, twice) == {(1, 2, 3, 4): 2}
    # the order of a pair of two-step pieces does not matter
    assert wedge({(1, 2): 1}, {(3, 4): 1}) == wedge({(3, 4): 1}, {(1, 2): 1})
    # questions
    assert 1 * -1 - 3 * 0 == -1 and wedge({(1,): 1, (2,): 2}, {(1,): 3, (2,): -1}) == {(1, 2): -7} and comb(5, 3) == 10 == comb(5, 2)
    print('ok')
