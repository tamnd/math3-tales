"""The numbers of A2 7.4: two plates with equal recipes and different lists. A recipe is a tuple, the constant first."""
from fractions import Fraction
from itertools import combinations, product

LEFT = ((0, 1, 0, 0), (0, 0, 0, 0), (0, 0, 0, 1), (0, 0, 0, 0))  # (a, b, c, d) becomes (b, 0, d, 0)
RIGHT = ((0, 1, 0, 0), (0, 0, 0, 0), (0, 0, 0, 0), (0, 0, 0, 0))  # (a, b, c, d) becomes (b, 0, 0, 0)
TURNS = ((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 1), (0, 0, 0, 0))  # a key that turns and forgets dial 3


def use(m, v):
    return tuple(sum(a * b for a, b in zip(row, v, strict=True)) for row in m)


def mul(m, n):
    return tuple(zip(*(use(m, c) for c in zip(*n, strict=True)), strict=True))


def trim(p):
    p = list(p)
    while p and p[-1] == 0:
        p.pop()
    return tuple(p)


def padd(p, q):
    n = max(len(p), len(q))
    return trim((p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(n))


def pmul(p, q):
    out = [0] * max(len(p) + len(q) - 1, 0)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return trim(out)


def pdiv(p, q):
    """Quotient and remainder."""
    p, out = [Fraction(a) for a in p], [Fraction(0)] * max(len(p) - len(q) + 1, 0)
    while len(p) >= len(q):
        c = p[-1] / q[-1]
        out[len(p) - len(q)] = c
        for k in range(1, len(q) + 1):
            p[-k] -= c * q[-k]
        p.pop()
    return trim(out), trim(p)


def pgcd(p, q):
    while q:
        p, q = q, pdiv(p, q)[1]
    return tuple(Fraction(a) / p[-1] for a in p) if p else ()


def pdet(t):
    if not t:
        return (1,)
    out = ()
    for j, a in enumerate(t[0]):
        if a:
            out = padd(out, pmul(((-1) ** j,), pmul(a, pdet([r[:j] + r[j + 1:] for r in t[1:]]))))
    return out


def factors(m):
    """The list that is left of xI - m, from the greatest common divisors of the minors."""
    n = len(m)
    t = [tuple(trim((-m[i][j], int(i == j))) for j in range(n)) for i in range(n)]
    out, before = [], (1,)
    for k in range(1, n + 1):
        d = ()
        for r in combinations(range(n), k):
            for c in combinations(range(n), k):
                d = pgcd(d, pdet([tuple(t[i][j] for j in c) for i in r]))
        out.append(pdiv(d, before)[0])
        before = d
    return out


def stairs(*sizes):
    """Ones above the diagonal inside each stair, for the number 0."""
    n, starts = sum(sizes), {sum(sizes[:k]) for k in range(len(sizes))}
    return tuple(tuple(int(j == i + 1 and j not in starts) for j in range(n)) for i in range(n))


def shapes(n, top=None):
    """All ways to build stairs with n steps, the longest first."""
    if n == 0:
        return [()]
    return [(k, *rest) for k in range(min(n, top or n), 0, -1) for rest in shapes(n - k, k)]


ONE, X, X2 = (1,), (0, 1), (0, 0, 1)

if __name__ == '__main__':
    zero = ((0,) * 4,) * 4
    v = (5, 6, 7, 8)
    assert use(LEFT, v) == (6, 0, 8, 0) and use(RIGHT, v) == (6, 0, 0, 0)
    assert mul(LEFT, LEFT) == zero == mul(RIGHT, RIGHT) and zero not in (LEFT, RIGHT)
    assert (LEFT, RIGHT) == (stairs(2, 2), stairs(2, 1, 1))
    # the two lists
    a, b = factors(LEFT), factors(RIGHT)
    assert a == [ONE, ONE, X2, X2] and b == [ONE, X, X, X2]
    for t in (a, b):
        whole = ONE
        for d in t:
            whole = pmul(whole, d)
        assert whole == (0, 0, 0, 0, 1) and t[-1] == X2 and sum(len(d) - 1 for d in t) == 4
        assert all(pdiv(q, p)[1] == () for p, q in zip(t, t[1:], strict=False))
    # the key that turns
    assert mul(TURNS, LEFT) == mul(RIGHT, TURNS) and use(TURNS, (0, 0, 1, 0)) == (0, 0, 0, 0)
    # all keys with bits 0 and 1 that turn: columns 1 and 3 lie on the line of dial 1, and the key loses something
    turning = 0
    for bits in product((0, 1), repeat=16):
        s = (bits[:4], bits[4:8], bits[8:12], bits[12:])
        if s[1][0] or s[1][2] or s[2][0] or s[2][2] or s[3][0] or s[3][2]:
            continue  # these cannot turn, as the next assert shows for the whole pattern
        if mul(s, LEFT) == mul(RIGHT, s):
            turning += 1
            assert (s[0][0], s[0][2]) == (s[1][1], s[1][3])  # r and t are copied from columns 2 and 4
            assert pdet([tuple(trim((x,)) for x in row) for row in s]) == ()
    assert turning > 1
    # columns 1 and 3 of a key that turns: S LEFT has the columns 0, s1, 0, s3, and RIGHT S has only a first row
    s = ((1, 2, 3, 4), (5, 6, 7, 8), (9, 10, 11, 12), (13, 14, 15, 16))
    assert tuple(zip(*mul(s, LEFT), strict=True)) == ((0,) * 4, (1, 5, 9, 13), (0,) * 4, (3, 7, 11, 15))
    assert mul(RIGHT, s) == ((5, 6, 7, 8), (0,) * 4, (0,) * 4, (0,) * 4)
    # a change of dials keeps the list
    s, back = ((1, 1, 0, 0), (0, 1, 0, 0), (0, 0, 1, 2), (0, 0, 0, 1)), ((1, -1, 0, 0), (0, 1, 0, 0), (0, 0, 1, -2), (0, 0, 0, 1))
    assert mul(s, back) == tuple(tuple(int(i == j) for j in range(4)) for i in range(4))
    assert factors(mul(mul(s, RIGHT), back)) == b
    # up to three steps the longest stair decides, with four steps it does not
    for n in (2, 3):
        assert len({s[0] for s in shapes(n)}) == len(shapes(n))
    assert [s for s in shapes(4) if s[0] == 2] == [(2, 2), (2, 1, 1)] and [len(shapes(n)) for n in (2, 3, 4)] == [2, 3, 5]
    # x and x + 1 are no list
    assert factors(((0, 0), (0, -1))) == [ONE, (0, 1, 1)]
    # think about it
    assert factors(stairs(3, 1)) == [ONE, ONE, X, (0, 0, 0, 1)] and factors(stairs(2, 2)) != factors(stairs(3, 1))
    d = ((2, 0, 0), (0, 2, 0), (0, 0, 5))
    assert factors(d) == [ONE, (-2, 1), (10, -7, 1)]
    print('ok')
