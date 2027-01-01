"""The numbers of A2 7.5: a plate built from its label, and the blocks of Number Eight. A recipe is a tuple, the constant first."""
from fractions import Fraction
from itertools import combinations, product

CAKE = ((2, 1, 0), (0, 2, 0), (0, 0, 2))  # the plate that came back
BUILT = ((2, 0, 0), (0, 0, -4), (0, 1, 4))  # the plate built from the label x - 2, x^2 - 4x + 4
V, W, BAD = (0, 1, 0), (0, 0, 1), (0, 1, 1)
LINE, DOUBLE = (-2, 1), (4, -4, 1)
EIGHT_M = (0, 0, 0, 1, 1, 2, 1, 1)  # x^3 (x^2 + 1)(x^2 + x + 1)
EIGHT_KNOCK = (0, 0, 1, 0, 1, 0, 1, 0)  # dials 3, 5 and 7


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


def eye(n):
    return tuple(tuple(int(i == j) for j in range(n)) for i in range(n))


def blocks(*parts):
    n = sum(len(p) for p in parts)
    out, at = [], 0
    for p in parts:
        for row in p:
            out.append((0,) * at + tuple(row) + (0,) * (n - at - len(p)))
        at += len(p)
    return tuple(out)


def companion(p):
    n = len(p) - 1
    return tuple(tuple(-p[i] if j == n - 1 else int(i == j + 1) for j in range(n)) for i in range(n))


def apply(p, m, v):
    """The recipe p applied to the knock v."""
    out, now = (0,) * len(v), tuple(v)
    for c in p:
        out = tuple(a + c * b for a, b in zip(out, now, strict=True))
        now = use(m, now)
    return out


def rank(rows):
    rows, r = [[Fraction(x) for x in row] for row in rows], 0
    for c in range(len(rows[0])):
        p = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        for i in range(r + 1, len(rows)):
            f = rows[i][c] / rows[r][c]
            rows[i] = [a - f * b for a, b in zip(rows[i], rows[r], strict=True)]
        r += 1
    return r


def beats(m, v, n):
    out = [tuple(v)]
    for _ in range(n):
        out.append(use(m, out[-1]))
    return out


EIGHT = blocks(((0, 1, 0), (0, 0, 1), (0, 0, 0)), ((0,),), ((0, -1), (1, 0)), ((0, -1), (1, -1)))

if __name__ == '__main__':
    # the plate from the label
    assert pmul(LINE, LINE) == DOUBLE and companion(LINE) == ((2,),) and companion(DOUBLE) == ((0, -4), (1, 4))
    assert BUILT == blocks(companion(LINE), companion(DOUBLE))
    assert factors(CAKE) == [(1,), LINE, DOUBLE] == factors(BUILT)
    # the knocks on the cake plate
    a, b, c = 5, 6, 7
    assert apply(LINE, CAKE, (a, b, c)) == (b, 0, 0)
    assert beats(CAKE, V, 2) == [V, (1, 2, 0), (4, 4, 0)] and apply(DOUBLE, CAKE, V) == (0, 0, 0)
    assert tuple(4 * p - 4 * q for p, q in zip((1, 2, 0), V, strict=True)) == (4, 4, 0) and use(CAKE, W) == (0, 0, 2)
    s = tuple(zip(W, V, use(CAKE, V), strict=True))  # the key from the built plate to the cake plate
    assert s == ((0, 0, 1), (0, 1, 2), (1, 0, 0)) and mul(CAKE, s) == mul(s, BUILT) and rank(s) == 3
    # the other order of the two blocks is the same machine
    assert factors(blocks(companion(DOUBLE), companion(LINE))) == factors(BUILT)
    # a bad second knock shares a line with the first room
    assert beats(CAKE, BAD, 1) == [BAD, (1, 2, 2)] and rank([BAD, (1, 2, 2)]) == 2 and rank([V, (1, 2, 0), BAD, (1, 2, 2)]) == 3
    assert tuple(p - 2 * q for p, q in zip((1, 2, 2), BAD, strict=True)) == (1, 0, 0) == tuple(p - 2 * q for p, q in zip((1, 2, 0), V, strict=True))
    # no knock reaches more than two dimensions
    assert max(rank(beats(CAKE, k, 2)) for k in product(range(-2, 3), repeat=3)) == 2
    # Number Eight
    assert EIGHT_M == pmul(pmul((0, 0, 0, 1), (1, 0, 1)), (1, 1, 1))
    run = beats(EIGHT, EIGHT_KNOCK, 7)
    assert [rank(run[:k]) for k in range(1, 9)] == [1, 2, 3, 4, 5, 6, 7, 7]
    assert all(r[3] == 0 for r in run) and [r[:3] for r in run[:4]] == [(0, 0, 1), (0, 1, 0), (1, 0, 0), (0, 0, 0)]
    assert [r[4:6] for r in run[:5]] == [(1, 0), (0, 1), (-1, 0), (0, -1), (1, 0)] and [r[6:] for r in run[:4]] == [(1, 0), (0, 1), (-1, -1), (1, 0)]
    assert run[7] == (0, 0, 0, 0, 0, -1, 0, 1) == tuple(-r3 - r4 - 2 * r5 - r6 for r3, r4, r5, r6 in zip(*run[3:7], strict=True))
    q = (11, 12, 13, 14, 15, 16, 17, 18)
    assert use(EIGHT, q) == (q[1], q[2], 0, 0, -q[5], q[4], -q[7], q[6] - q[7])
    # tidying xI - C for the block of size 2: x times row 2 to row 1, then x - 4 times column 1 to column 2
    top, low = ((0, 1), (4,)), ((-1,), (-4, 1))
    top = tuple(padd(p, pmul((0, 1), r)) for p, r in zip(top, low, strict=True))
    assert top == ((), DOUBLE) and padd(low[1], pmul((-4, 1), low[0])) == ()
    second = (0, 0, 0, 1, 0, 0, 0, 0)
    key = tuple(zip(second, *run[:7], strict=True))
    built = blocks(companion((0, 1)), companion(EIGHT_M))
    assert rank(key) == 8 and mul(EIGHT, key) == mul(key, built) and [row[7] for row in built] == [0, 0, 0, 0, -1, -1, -2, -1]
    for p in (EIGHT_M,):
        for k in range(8):
            assert apply(p, EIGHT, eye(8)[k]) == (0,) * 8
    # think about it
    d = ((3, 0, 0), (0, 3, 0), (0, 0, 5))
    assert factors(d) == [(1,), (-3, 1), (15, -8, 1)] and companion((15, -8, 1)) == ((0, -15), (1, 8))
    assert companion((-1, 0, 1)) == ((0, 1), (1, 0)) and pmul((-1, 1), (1, 1)) == (-1, 0, 1)
    print('ok')
