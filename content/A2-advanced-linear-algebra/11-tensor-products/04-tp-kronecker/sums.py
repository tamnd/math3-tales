"""Two coupled hands, their plate and an equation with the unknown in the middle: tale A2 11.4."""
from fractions import Fraction as F
from itertools import product

A, B = ((0, -1), (1, 0)), ((0, -1), (1, -1))
C, D = ((2, 1), (0, 3)), ((1, 0), (4, 5))
LEFT, RIGHT = (2, 3), (6, 1)
S, T, GOAL = ((1, 1), (0, 2)), ((1, 0), (0, 2)), ((3, 4), (3, 4))
BAD = ((-1, 0), (0, 5))
SIZE = 40


def mul(p, q):
    return tuple(tuple(sum(a * b for a, b in zip(r, c, strict=True)) for c in zip(*q, strict=True)) for r in p)


def put(p, v):
    return tuple(sum(a * b for a, b in zip(r, v, strict=True)) for r in p)


def table(v, w):
    return tuple(tuple(a * b for b in w) for a in v)


def column(t):
    return tuple(n for line in t for n in line)


def turn(p):
    return tuple(zip(*p, strict=True))


def one(n):
    return tuple(tuple(int(i == j) for j in range(n)) for i in range(n))


def couple(p, q):
    """The Kronecker product: row (i, k) and column (j, l) hold p[i][j] * q[k][l]."""
    return tuple(tuple(p[i][j] * q[k][m] for j in range(len(p[0])) for m in range(len(q[0])))
                 for i in range(len(p)) for k in range(len(q)))


def side(p, q):
    """The two plates side by side, with zeros in the corners."""
    return tuple(r + (0,) * len(q[0]) for r in p) + tuple((0,) * len(p[0]) + r for r in q)


def power(p, n):
    r = one(len(p))
    for _ in range(n):
        r = mul(r, p)
    return r


def back(p):
    return next(n for n in range(1, 100) if power(p, n) == one(len(p)))


def only(p, last=12):
    """The beats after which the plate only multiplies every bag by one number, with this number."""
    found = []
    for n in range(1, last + 1):
        q = power(p, n)
        if q == tuple(tuple(q[0][0] * x for x in r) for r in one(len(p))):
            found.append((n, q[0][0]))
    return found


def add(p, q, c=1):
    return tuple(tuple(a + c * b for a, b in zip(r, s, strict=True)) for r, s in zip(p, q, strict=True))


def det(p):
    rows, d = [[F(a) for a in r] for r in p], F(1)
    for j in range(len(rows)):
        k = next((i for i in range(j, len(rows)) if rows[i][j]), None)
        if k is None:
            return F(0)
        if k != j:
            rows[j], rows[k], d = rows[k], rows[j], -d
        d *= rows[j][j]
        for i in range(j + 1, len(rows)):
            c = rows[i][j] / rows[j][j]
            rows[i] = [a - c * b for a, b in zip(rows[i], rows[j], strict=True)]
    return d


def trace(p):
    return sum(p[i][i] for i in range(len(p)))


COUPLED = couple(A, B)
SPLIT = SIZE ** 4, 2 * SIZE ** 3
if __name__ == '__main__':
    old, new = table(LEFT, RIGHT), table(put(A, LEFT), put(B, RIGHT))
    assert (put(A, LEFT), put(B, RIGHT)) == ((-3, 2), (-1, 5))
    assert old == ((12, 2), (18, 3)) and new == ((3, -15), (-2, 10))
    assert COUPLED == ((0, 0, 0, 1), (0, 0, -1, 1), (0, -1, 0, 0), (1, -1, 0, 0))
    assert put(COUPLED, column(old)) == column(new) == (3, -15, -2, 10)
    assert mul(mul(A, old), turn(B)) == new and mul(A, old) == ((-18, -3), (12, 2)) and turn(B) == ((0, 1), (-1, -1))
    # a plate that only multiplies every bag: 2 on the left, 1/2 on the right; and the beats at which the two hands do so
    assert couple(((2, 0), (0, 2)), ((F(1, 2), 0), (0, F(1, 2)))) == one(4)
    assert only(A) == [(2, -1), (4, 1), (6, -1), (8, 1), (10, -1), (12, 1)] and only(B) == [(3, 1), (6, 1), (9, 1), (12, 1)]
    assert (back(A), back(B), back(COUPLED), back(side(A, B))) == (4, 3, 12, 12)
    assert back(couple(A, A)) == 2 and power(A, 2) == ((-1, 0), (0, -1))
    assert [n for n in range(1, 13) if one(2) in (power(A, n), power(B, n))] == [3, 4, 6, 8, 9, 12]
    v, w, seen = LEFT, RIGHT, []
    for _ in range(3):
        seen.append((v, w, column(table(v, w))))
        v, w = put(A, v), put(A, w)
    assert seen == [((2, 3), (6, 1), (12, 2, 18, 3)), ((-3, 2), (-1, 6), (3, -18, -2, 12)), ((-2, -3), (-6, -1), (12, 2, 18, 3))]
    for p, q, r, s in product((A, B, C, D), repeat=4):
        assert mul(couple(p, q), couple(r, s)) == couple(mul(p, r), mul(q, s))
        assert turn(couple(p, q)) == couple(turn(p), turn(q)) and trace(couple(p, q)) == trace(p) * trace(q)
    # side by side and coupled
    n3 = ((0, 1, 0), (0, 0, 1), (0, 0, 0))
    assert [len(side(A, n3)), len(couple(A, n3)), len(side(A, B)), len(COUPLED)] == [5, 6, 4, 4]
    assert trace(side(A, B)) == -1 and trace(COUPLED) == 0
    # eigenvalues
    vs, ws = ((2, (1, 0)), (3, (1, 1))), ((1, (1, -1)), (5, (0, 1)))
    big, found = couple(C, D), []
    for (a, v), (b, w) in product(vs, ws):
        assert put(C, v) == tuple(a * x for x in v) and put(D, w) == tuple(b * x for x in w)
        t = column(table(v, w))
        assert put(big, t) == tuple(a * b * x for x in t)
        assert put(add(couple(C, one(2)), couple(one(2), D)), t) == tuple((a + b) * x for x in t)
        found.append(a * b)
    assert found == [2, 10, 3, 15] and sum(found) == trace(big) == trace(C) * trace(D) == 30
    assert det(big) == 900 == det(C) ** 2 * det(D) ** 2 == 2 * 10 * 3 * 15 and (det(C), det(D)) == (6, 5)
    # other order: the same numbers, places exchanged
    p = (0, 2, 1, 3)
    other = couple(D, C)
    assert other != big and tuple(tuple(big[i][j] for j in p) for i in p) == other
    assert SPLIT == (2560000, 128000) and SPLIT[0] // SPLIT[1] == 20 and (SIZE ** 2) ** 2 == SPLIT[0] and SIZE ** 2 == 1600
    # the table in the middle
    ones = ((1, 1), (1, 1))
    assert mul(S, ones) == ((2, 2), (2, 2)) and mul(ones, T) == ((1, 2), (1, 2)) and add(mul(S, ones), mul(ones, T)) == GOAL
    corner = ((0, 1), (0, 0))
    assert mul(S, corner) == corner and mul(corner, T) == ((0, 2), (0, 0))
    m = add(couple(S, one(2)), couple(one(2), turn(T)))
    assert put(m, column(ones)) == column(GOAL) and det(m) == 2 * 3 * 3 * 4
    m = add(couple(S, one(2)), couple(one(2), turn(BAD)))
    assert det(m) == 0 and add(mul(S, ((1, 0), (0, 0))), mul(((1, 0), (0, 0)), BAD)) == ((0, 0), (0, 0))
    # questions
    assert couple(((1, 2),), ((3,), (4,))) == ((3, 6), (4, 8)) and couple(one(2), B) == side(B, B)
    print('ok')
