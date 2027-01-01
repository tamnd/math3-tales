"""Numbers of A2 12.7: bags without order, polynomials, and the splitting of tables with two and three places."""
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, permutations, product
from math import comb

M = ((1, 2), (0, 3))
Q = (1, 4, 3)


def bags(n, k):
    return list(combinations_with_replacement(range(1, n + 1), k))


def sheets(n, k):
    return list(combinations(range(1, n + 1), k))


def row(bag, n):
    """The bag as a row of rolls 'o' and walls '|' between the kinds."""
    return '|'.join('o' * bag.count(i) for i in range(1, n + 1))


def q(x, y):
    a, b, c = Q
    return a * x * x + b * x * y + c * y * y


def b(u, v):
    """The symmetric rule from its diagonal."""
    return Fraction(q(u[0] + v[0], u[1] + v[1]) - q(*u) - q(*v), 2)


def split(m):
    """The mean of a table and its mirror image, and the rest."""
    r = range(len(m))
    half = Fraction(1, 2)
    return [[half * (m[i][j] + m[j][i]) for j in r] for i in r], [[half * (m[i][j] - m[j][i]) for j in r] for i in r]


def parity(p):
    return sum(p[i] > p[j] for i in range(len(p)) for j in range(i + 1, len(p))) % 2


def mean(t, signed):
    """The mean of a table {places: number} over all orders of its places, with or without signs."""
    out = {}
    for key, x in t.items():
        orders = list(permutations(range(len(key))))
        for p in orders:
            new = tuple(key[i] for i in p)
            out[new] = out.get(new, 0) + Fraction((-1) ** (parity(p) if signed else 0) * x, len(orders))
    return {k: v for k, v in out.items() if v}


def rank(rows):
    rows, r = [[Fraction(x) for x in row] for row in rows], 0
    for c in range(len(rows[0])):
        p = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        for i in range(r + 1, len(rows)):
            f = rows[i][c] / rows[r][c]
            rows[i] = [x - f * y for x, y in zip(rows[i], rows[r], strict=True)]
        r += 1
    return r


def parts(n, k):
    """The sizes of the symmetric part, the alternating part and the rest, counted by ranks."""
    places = list(product(range(1, n + 1), repeat=k))
    ranks = [rank([[mean({p: 1}, signed).get(c, 0) for c in places] for p in places]) for signed in (False, True)]
    return ranks[0], ranks[1], len(places) - sum(ranks)


NOT_SEEN = {(1, 1, 2): 5, (1, 2, 1): -5}

if __name__ == '__main__':
    assert len(bags(3, 2)) == 6 and len(sheets(3, 2)) == 3 and len(bags(3, 3)) == 10
    assert [len(bags(3, k)) for k in range(6)] == [1, 3, 6, 10, 15, 21] == [comb(k + 2, k) for k in range(6)]
    assert [len(sheets(3, k)) for k in range(6)] == [1, 3, 3, 1, 0, 0]
    for n, k in product(range(1, 5), range(6)):
        rows = {row(s, n) for s in bags(n, k)}
        assert len(rows) == comb(n + k - 1, k) and all(len(r) == n + k - 1 for r in rows)
    assert row((1, 1, 3), 3) == 'oo||o'
    # the product of sums: (e1 + e2)(e1 + e2) and the chapter's sheet as a bag
    u, v = (1, 2, 0), (0, 1, 3)
    bag = {s: u[s[0] - 1] * v[s[1] - 1] + (u[s[1] - 1] * v[s[0] - 1] if s[0] != s[1] else 0) for s in bags(3, 2)}
    assert bag == {(1, 1): 0, (1, 2): 1, (1, 3): 3, (2, 2): 2, (2, 3): 6, (3, 3): 0}
    # a symmetric rule from its diagonal
    assert q(1, 0) == 1 and q(0, 1) == 3 and q(1, 1) == 8 and b((1, 0), (0, 1)) == 2
    for s, t in product(product(range(-3, 4), repeat=2), repeat=2):
        assert b(s, t) == s[0] * t[0] + 2 * (s[0] * t[1] + s[1] * t[0]) + 3 * s[1] * t[1] and b(s, s) == q(*s)
    # the rule of the story reads the bags, and a mixture kind by kind
    assert (b((1, 0), (1, 0)), b((1, 0), (0, 1)), b((0, 1), (0, 1))) == (1, 2, 3) and 1 + 2 * 2 + 3 == q(1, 1)
    # on the clock with two hours two rules have one diagonal
    assert all((x[0] * x[1] + x[1] * x[0]) % 2 == 0 for x in product(range(2), repeat=2))
    # two places
    assert split(M) == ([[1, 1], [1, 3]], [[0, 1], [-1, 0]])
    assert split(((0, 4), (2, 1))) == ([[0, 3], [3, 1]], [[0, 1], [-1, 0]])
    assert parts(3, 2) == (6, 3, 0) and parts(2, 2) == (3, 1, 0)
    # three places
    assert parts(3, 3) == (10, 1, 16) and parts(2, 3) == (4, 0, 4)
    assert mean(NOT_SEEN, False) == mean(NOT_SEEN, True) == {}
    # questions
    assert bags(2, 3) == [(1, 1, 1), (1, 1, 2), (1, 2, 2), (2, 2, 2)] and len(bags(4, 2)) == 10 and len(sheets(4, 2)) == 6
    print('A2 12.7: ok')
