"""The numbers of A2 10.6: meters that read 0 for an arrow with itself."""
from fractions import Fraction as F
from itertools import permutations, product

PAIR = [[0, 1], [-1, 0]]
SPACE = [[0, 1, 2], [-1, 0, 3], [-2, -3, 0]]
FOUR = [[0, 1, 1, 2], [-1, 0, 2, 1], [-1, -2, 0, 1], [-2, -1, -1, 0]]
U, V = (3, 1), (1, 2)
FIELD = [(1, 1), (4, 2), (5, 5), (2, 4)]


def form(a, u, v):
    n = len(a)
    return sum(u[i] * a[i][j] * v[j] for i in range(n) for j in range(n))


def area(u, v):
    return u[0] * v[1] - u[1] * v[0]


def cross(u, v):
    return (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])


def det(m):
    n, total = len(m), 0
    for p in permutations(range(n)):
        sign, term = 1, 1
        for i in range(n):
            term *= m[i][p[i]]
            for j in range(i):
                sign *= -1 if p[j] > p[i] else 1
        total += sign * term
    return total


def rank(m):
    m, r = [[F(x) for x in row] for row in m], 0
    for c in range(len(m[0])):
        k = next((i for i in range(r, len(m)) if m[i][c]), None)
        if k is None:
            continue
        m[r], m[k] = m[k], m[r]
        for i in range(r + 1, len(m)):
            t = m[i][c] / m[r][c]
            m[i] = [x - t * y for x, y in zip(m[i], m[r], strict=True)]
        r += 1
    return r


def pairs(a):
    """Sort the unit arrows into pairs with the reading 1 and a rest."""
    n = len(a)
    rest = [[F(i == j) for j in range(n)] for i in range(n)]
    out = []
    while True:
        hit = next(((u, w) for u in rest for w in rest if form(a, u, w)), None)
        if hit is None:
            return out, rest
        e, w = hit
        f = [x / form(a, e, w) for x in w]
        rest = [v for v in rest if v is not e and v is not w]
        rest = [[x - form(a, v, f) * y + form(a, v, e) * z for x, y, z in zip(v, e, f, strict=True)] for v in rest]
        out.append((e, f))


RODS = [((1, 0), (0, 1)), ((2, 1), (1, 1)), ((2, 0), (1, F(1, 2)))]
READ = [area(p, q) for p, q in zip(FIELD, FIELD[1:] + FIELD[:1], strict=True)]

if __name__ == '__main__':
    assert form(PAIR, U, V) == area(U, V) == 5 == -form(PAIR, V, U)
    # the area 5 by a box of 4 by 3 without its corners
    assert 4 * 3 - 2 * F(3 * 1, 2) - 2 * F(1 * 2, 2) - 2 * 1 == 5
    near = list(product(range(-2, 3), repeat=2))
    assert all(form(PAIR, u, u) == 0 for u in near)
    # two hours: the sign changes, the arrow (1, 0) reads 1 with itself
    two = list(product(range(2), repeat=2))
    one = [[1, 0], [0, 0]]
    assert all((form(one, u, v) + form(one, v, u)) % 2 == 0 for u in two for v in two)
    assert form(one, (1, 0), (1, 0)) == 1
    # the field of the surveyor: 8 as half of the sum and as one parallelogram
    assert READ == [-2, 10, 10, -2] and F(sum(READ), 2) == 8 == area((3, 1), (1, 3))
    # space
    a = (3, -2, 1)
    cube = list(product(range(-2, 3), repeat=3))
    assert all(form(SPACE, a, v) == 0 == form(SPACE, v, a) for v in cube)
    assert all(form(SPACE, u, v) == sum(x * y for x, y in zip(a, cross(u, v), strict=True)) for u in cube[::7] for v in cube[::5])
    assert pairs(SPACE) == ([([1, 0, 0], [0, 1, 0])], [[3, -2, 1]])
    assert det(SPACE) == 0 and rank(SPACE) == 2
    # four directions
    ps, rest = pairs(FOUR)
    assert ps == [([1, 0, 0, 0], [0, 1, 0, 0]), ([2, -1, 1, 0], [F(1, 4), F(-1, 2), 0, F(1, 4)])] and rest == []
    rods = [r for p in ps for r in p]
    assert [[form(FOUR, u, v) for v in rods] for u in rods] == [[0, 1, 0, 0], [-1, 0, 0, 0], [0, 0, 0, 1], [0, 0, -1, 0]]
    assert form(FOUR, (2, -1, 1, 0), (1, -2, 0, 1)) == 4
    assert 1 * 1 - 1 * 1 + 2 * 2 == 4 and det(FOUR) == 16
    # the rank is even: all small plates with three and some with four rows
    for x, y, z in product(range(-2, 3), repeat=3):
        m = [[0, x, y], [-x, 0, z], [-y, -z, 0]]
        assert det(m) == 0 and rank(m) in (0, 2) and form(m, (z, -y, x), (5, 7, 9)) == 0
    for p in product(range(-1, 2), repeat=6):
        x, y, z, u, v, w = p
        m = [[0, x, y, z], [-x, 0, u, v], [-y, -u, 0, w], [-z, -v, -w, 0]]
        assert rank(m) in (0, 2, 4) and det(m) == (x * w - y * v + z * u) ** 2 and rank(m) == 2 * len(pairs(m)[0])
    # other rods with the same plate
    assert all(area(e, f) == 1 for e, f in RODS)
    # the shadow of (1, 0, 0) and (0, 0, 2): 4² = 14 times its area squared, and the area squared is 8/7
    assert form(SPACE, (1, 0, 0), (0, 0, 2)) == 4 and 4 ** 2 == 14 * F(8, 7)
    # answers
    assert area((2, 5), (4, 1)) == -18
    k = [[0, 0, 1], [0, 0, 2], [-1, -2, 0]]
    assert pairs(k) == ([([1, 0, 0], [0, 0, 1])], [[-2, 1, 0]])
    print('ok')
