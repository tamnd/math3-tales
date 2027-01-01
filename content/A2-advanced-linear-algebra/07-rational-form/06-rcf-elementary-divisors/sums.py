"""The numbers of A2 7.6: blocks that can be cut, blocks that cannot, and the way back. A recipe is a tuple, the constant first."""
from fractions import Fraction
from itertools import combinations

SPREAD, KNOCK = ((2, 0), (0, 3)), (1, 1)
STAIR = ((2, 1), (0, 2))
TWO, THREE = (-2, 1), (-3, 1)
STEPS, QUARTER, THIRD = (0, 0, 0, 1), (1, 0, 1), (1, 1, 1)  # x^3, x^2 + 1, x^2 + x + 1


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

def times(*parts):
    out = (1,)
    for p in parts:
        out = pmul(out, p)
    return out


def collect(kinds):
    """From the powers of each kind, largest first, back to the list of the blocks, the last block at the end."""
    n = max(len(powers) for _, powers in kinds)
    return [times(*(times(*[q] * powers[k]) for q, powers in kinds if k < len(powers))) for k in reversed(range(n))]


if __name__ == '__main__':
    assert pmul(TWO, THREE) == (6, -5, 1) and companion((6, -5, 1)) == ((0, -6), (1, 5))
    # the knock falls apart
    p, q = apply(THREE, SPREAD, KNOCK), apply(TWO, SPREAD, KNOCK)
    assert p == (-1, 0) and q == (0, 1) and tuple(b - a for a, b in zip(p, q, strict=True)) == KNOCK
    assert apply(TWO, SPREAD, p) == (0, 0) == apply(THREE, SPREAD, q) and padd(TWO, tuple(-c for c in THREE)) == (1,)
    assert factors(SPREAD) == factors(companion((6, -5, 1))) == [(1,), (6, -5, 1)]
    # a 1 from x - 1 and x - 4, and from x^2 + 1 and x
    assert padd((-1, 1), (4, -1)) == (3,) and padd(QUARTER, pmul((0, -1), (0, 1))) == (1,)
    # the stair refuses: for two rooms with one dial the list would be x - 2 twice
    assert factors(STAIR) == [(1,), (4, -4, 1)] == factors(companion((4, -4, 1))) != factors(((2, 0), (0, 2)))
    v = (0, 1)
    u = apply(TWO, STAIR, v)
    assert u == (1, 0) and use(STAIR, v) == tuple(2 * a + b for a, b in zip(v, u, strict=True)) and use(STAIR, u) == (2, 0)
    # Number Eight in four pieces
    m = times(STEPS, QUARTER, THIRD)
    assert m == (0, 0, 0, 1, 1, 2, 1, 1)
    four = blocks(companion(STEPS), companion((0, 1)), companion(QUARTER), companion(THIRD))
    run = beats(four, (1, 0, 0, 0, 1, 0, 1, 0), 7)
    assert rank(run[:7]) == 7 and all(r[3] == 0 for r in run) and apply(m, four, run[0]) == (0,) * 8  # so three of the pieces are one block of size 7
    assert collect([((0, 1), (3, 1)), (QUARTER, (1,)), (THIRD, (1,))]) == [(0, 1), m]
    # x^3 and x side by side are empty after three beats, a block for x^4 is not
    small, big = blocks(companion(STEPS), ((0,),)), companion((0, 0, 0, 0, 1))
    assert all(apply(STEPS, small, e) == (0,) * 4 for e in eye(4)) and apply(STEPS, big, (1, 0, 0, 0)) != (0,) * 4
    # Oliver's other way to join them: x^3 alone, and x (x^2 + 1)(x^2 + x + 1) with degree 5
    other = times((0, 1), QUARTER, THIRD)
    assert len(other) - 1 == 5 and pdiv(other, STEPS)[1] != () != pdiv(STEPS, other)[1]
    # the example with five dials
    d1, d2 = collect([(TWO, (2, 1)), (THREE, (1, 1))])
    assert (d1, d2) == (times(TWO, THREE), times(TWO, TWO, THREE)) and pdiv(d2, d1)[1] == () and len(d1) + len(d2) - 2 == 5
    five = blocks(STAIR, ((2,),), ((3,),), ((3,),))
    assert factors(five) == [(1,), (1,), (1,), d1, d2]
    # 3 beats and a round of 12
    x4, x3 = (-1, 0, 0, 0, 1), (-1, 0, 0, 1)
    assert pdiv(x4, QUARTER)[1] == () == pdiv(x3, THIRD)[1]
    long = beats(EIGHT, (1, 2, 3, 4, 5, 6, 7, 8), 30)
    assert all(r[:4] == (0,) * 4 for r in long[3:]) and long[2][:4] != (0,) * 4 and all(long[k] == long[k + 12] for k in range(3, 18))
    assert all(long[3][4:] != long[3 + k][4:] for k in range(1, 12))
    # over the complex numbers
    assert ((-1j) * 1j, 1j - 1j) == (1, 0)
    # think about it
    assert collect([((-1, 1), (2, 1, 1)), ((2, 1), (1,))]) == [(-1, 1), (-1, 1), times((-1, 1), (-1, 1), (2, 1))]
    assert times((-1, 1), (1, 1), QUARTER) == x4
    print('ok')
