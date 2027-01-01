"""The lost ticket, the peeled table and the box of tale A2 11.3."""
from fractions import Fraction as F
from itertools import combinations, product

LOST = ((2, 4), (3, 6))
CARDS = (((2, 3), (1, 2)), ((4, 6), (F(1, 2), 1)), ((2, 6), (1, 2)), ((-2, -3), (-1, -2)))
ONE = ((1, 0), (0, 1))
BIG = ((2, 4, 6), (1, 5, 3))
PEEL = (((2, 1), (1, 2, 3)), ((0, 1), (0, 3, 0)))
HALVES = ((F(1, 2), (1, 1), (1, 1)), (F(1, 2), (1, -1), (1, -1)))


def table(v, w):
    return tuple(tuple(a * b for b in w) for a in v)


def add(s, t):
    return tuple(tuple(a + b for a, b in zip(p, q, strict=True)) for p, q in zip(s, t, strict=True))


def times(c, t):
    return tuple(tuple(c * a for a in line) for line in t)


def crosses(t):
    """All cross checks: for two rows and two columns the difference of the two cross products."""
    return [t[i][j] * t[k][m] - t[i][m] * t[k][j]
            for i, k in combinations(range(len(t)), 2) for j, m in combinations(range(len(t[0])), 2)]


def rank(t):
    rows, r = [[F(a) for a in line] for line in t], 0
    for j in range(len(rows[0])):
        p = next((i for i in range(r, len(rows)) if rows[i][j]), None)
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        for i in range(r + 1, len(rows)):
            c = rows[i][j] / rows[r][j]
            rows[i] = [a - c * b for a, b in zip(rows[i], rows[r], strict=True)]
        r += 1
    return r


def triple(u, v, w):
    """The box of three lists, as eight numbers with the places (i, j, k)."""
    return {(i, j, k): u[i] * v[j] * w[k] for i, j, k in product((0, 1), repeat=3)}


BOX = {p: int(sum(p) == 1) for p in product((0, 1), repeat=3)}


def near(e):
    """Two triples that come close to BOX."""
    a, b = triple((1, e), (1, e), (1, e)), triple((1, 0), (1, 0), (1, 0))
    return {p: (a[p] - b[p]) / e for p in a}


if __name__ == '__main__':
    assert [table(*c) == LOST for c in CARDS] == [True, True, False, True]
    assert table(*CARDS[2]) == ((2, 4), (6, 12))
    assert crosses(LOST) == [0] == crosses(table(*CARDS[2])) and crosses(ONE) == [1]
    # with whole numbers from -3 to 3 no pair gives ONE, and each pair passes the cross checks
    small = range(-3, 4)
    seen = {table(v, w) for v in product(small, repeat=2) for w in product(small, repeat=2)}
    assert ONE not in seen and LOST in seen and all(crosses(t) == [0] for t in seen)
    # the other way round: each small table with cross check 0 is a row times a list
    for t in product(product(small, repeat=2), repeat=2):
        assert (crosses(t) == [0]) == (rank(t) <= 1)
    assert add(table((1, 0), (1, 0)), table((0, 1), (0, 1))) == ONE
    assert add(*(times(c, table(v, w)) for c, v, w in HALVES)) == ONE
    assert crosses(BIG) == [6, 0, -18] and rank(BIG) == 2
    assert table(*PEEL[0]) == ((2, 4, 6), (1, 2, 3)) and table(*PEEL[1]) == ((0, 0, 0), (0, 3, 0))
    assert add(table(*PEEL[0]), table(*PEEL[1])) == BIG
    # the same table with other measuring: change rows and columns by invertible plates
    p, q = ((1, 1), (0, 1)), ((1, 0, 0), (2, 1, 0), (0, 0, 1))
    mul = lambda a, b: tuple(tuple(sum(x * y for x, y in zip(r, c, strict=True)) for c in zip(*b, strict=True)) for r in a)  # noqa: E731
    assert rank(mul(mul(p, BIG), q)) == 2
    # six squares
    assert len({(i, j) for i in range(2) for j in range(3)}) == 6 and 2 + 3 == 5
    # the box
    e = lambda i: (1, 0) if i == 0 else (0, 1)  # noqa: E731
    boxes = [triple(e(0), e(0), e(1)), triple(e(0), e(1), e(0)), triple(e(1), e(0), e(0))]
    assert {p: sum(b[p] for b in boxes) for p in BOX} == BOX
    for n in (10, 100, 1000):
        d = near(F(1, n))
        assert max(abs(d[p] - BOX[p]) for p in BOX) == F(1, n) and d[1, 1, 1] == F(1, n * n)
    assert [near(F(1, 10))[p] for p in ((0, 0, 0), (0, 0, 1), (0, 1, 1), (1, 1, 1))] == [0, 1, F(1, 10), F(1, 100)]
    # questions
    assert table((1, 2, 4), (3, 1)) == ((3, 1), (6, 2), (12, 4)) and rank(((1, 1), (1, 2))) == 2
    assert add(table((1, 1), (1, 1)), table((0, 1), (0, 1))) == ((1, 1), (1, 2)) and crosses(((3, 1), (6, 2))) == [0]
    print('ok')
