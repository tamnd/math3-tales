"""The numbers of tale 13.6: the plate 1 2 over 4 3, its quotients, and three plates with zeros. All sums are exact, and only the golden ratio is a decimal."""
from fractions import Fraction as F
from itertools import product
from math import sqrt

A = ((1, 2), (4, 3))
SWAP = ((0, 1), (1, 0))
ONEWAY = ((1, 1), (0, 1))
LOOP = ((0, 1), (1, 1))
GOLD = (1 + sqrt(5)) / 2


def push(m, v):
    return tuple(sum(a * x for a, x in zip(r, v, strict=True)) for r in m)


def walk(m, v, n):
    out = [v]
    for _ in range(n):
        out.append(push(m, out[-1]))
    return out


def share(v):
    return F(v[0], sum(v))


def quotients(m, v):
    return [F(a, x) for a, x in zip(push(m, v), v, strict=True) if x]


def least(t):
    """The least quotient of A at the push with the shares t and 1 - t."""
    return min(quotients(A, (F(t), 1 - F(t))))


OLIVER, ALICE = walk(A, (1, 0), 5), walk(A, (0, 1), 5)
BOUNDS = [(min(q), max(q)) for q in (quotients(A, v) for v in OLIVER[1:5])]


def product_of(m, n):
    return tuple(tuple(sum(m[i][k] * n[k][j] for k in range(len(n))) for j in range(len(n))) for i in range(len(m)))


def positive(m):
    return all(x > 0 for r in m for x in r)


def irreducible(m):
    """From each dial to each dial along the arrows, with at least one step, by trying all numbers of steps."""
    n, p, seen = len(m), m, [[x > 0 for x in r] for r in m]
    for _ in range(n):
        p = product_of(p, m)
        seen = [[a or b > 0 for a, b in zip(r, q, strict=True)] for r, q in zip(seen, p, strict=True)]
    return all(map(all, seen))


def primitive(m):
    """Some power is positive. For n dials the powers up to n^2 - 2n + 2 decide (Wielandt); a few more do no harm."""
    p = m
    for _ in range(len(m) ** 2 + 2):
        if positive(p):
            return True
        p = product_of(p, m)
    return False


if __name__ == '__main__':
    assert OLIVER == [(1, 0), (1, 4), (9, 16), (41, 84), (209, 416), (1041, 2084)]
    assert ALICE == [(0, 1), (2, 3), (8, 17), (42, 83), (208, 417), (1042, 2083)]
    assert [round(float(share(v)), 3) for v in OLIVER[:5]] == [1, .2, .36, .328, .334]
    assert [round(float(share(v)), 3) for v in ALICE[:5]] == [0, .4, .32, .336, .333]
    # the eigenvectors, and the walk once more through them
    assert push(A, (1, 2)) == (5, 10) and push(A, (1, -1)) == (-1, 1)
    for k in range(5):
        assert OLIVER[k] == tuple(F(5 ** k, 3) * a + F(2 * (-1) ** k, 3) * b for a, b in zip((1, 2), (1, -1), strict=True))
        assert ALICE[k] == tuple(F(5 ** k, 3) * a - F((-1) ** k, 3) * b for a, b in zip((1, 2), (1, -1), strict=True))
    # quotients
    assert BOUNDS[0] == (4, 9) and BOUNDS[1] == (F(41, 9), F(84, 16)) and BOUNDS[2] == (F(416, 84), F(209, 41))
    assert [round(float(x), 2) for x in BOUNDS[1]] == [4.56, 5.25] and [round(float(x), 2) for x in BOUNDS[2]] == [4.95, 5.10]
    assert quotients(A, (1, 1)) == [3, 7] and quotients(A, (1, 2)) == [5, 5]
    for v in product(range(1, 20), repeat=2):
        q = quotients(A, v)
        assert min(q) <= 5 <= max(q) and (min(q) == 5) == (v[1] == 2 * v[0])
        assert min(quotients(A, push(A, v))) >= min(q)
    # the repair in the proof: the push (1, 1) with the least quotient 3, the surplus (0, 4), one beat more
    assert push(A, (1, 1)) == (3, 7) and push(A, (0, 4)) == (8, 12) and push(A, (3, 7)) == (17, 33)
    assert tuple(a - 3 * b for a, b in zip((17, 33), (3, 7), strict=True)) == (8, 12) and min(quotients(A, (3, 7))) == F(33, 7) > 3
    assert round(33 / 7, 2) == 4.71 and round(17 / 3, 2) == 5.67
    assert max(least(F(k, 300)) for k in range(301)) == 5 == least(F(1, 3))
    assert least(F(1)) == 1 and least(F(0)) == 3
    # signs cancel: (1, -1) without signs is (1, 1), and each row gives less than 3 and 7
    assert all(abs(a) < b for a, b in zip(push(A, (1, -1)), push(A, (1, 1)), strict=True))
    # zeros
    assert walk(SWAP, (1, 0), 4) == [(1, 0), (0, 1), (1, 0), (0, 1), (1, 0)]
    assert push(SWAP, (1, 1)) == (1, 1) and push(SWAP, (1, -1)) == (-1, 1)
    assert walk(ONEWAY, (0, 1), 4) == [(0, 1), (1, 1), (2, 1), (3, 1), (4, 1)] and walk(ONEWAY, (1, 0), 3)[-1] == (1, 0)
    assert product_of(LOOP, LOOP) == ((1, 1), (1, 2))
    # the swap: the surplus visits both dials but never stands on both, and I + SWAP puts it on both
    assert all(min(v) == 0 for v in walk(SWAP, (0, 4), 6)) and min(push(((1, 1), (1, 1)), (0, 4))) > 0
    assert [(irreducible(m), primitive(m)) for m in (SWAP, ONEWAY, LOOP, A)] == [(True, False), (False, False), (True, True), (True, True)]
    fib = walk(LOOP, (1, 0), 6)
    assert fib == [(1, 0), (0, 1), (1, 1), (1, 2), (2, 3), (3, 5), (5, 8)]
    assert abs(GOLD * GOLD - GOLD - 1) < 1e-12 and round(GOLD, 3) == 1.618 and push(LOOP, (1, GOLD))[0] == GOLD
    assert round(1 / (1 + GOLD), 2) == .38 and round(GOLD / (1 + GOLD), 2) == .62
    assert quotients(LOOP, (5, 8)) == [F(8, 5), F(13, 8)]
    # all plates of size 3 with entries 0 and 1: irreducible exactly when (I + P)^2 is positive
    for bits in product((0, 1), repeat=9):
        p = tuple(bits[3 * i:3 * i + 3] for i in range(3))
        q = tuple(tuple(x + (i == j) for j, x in enumerate(r)) for i, r in enumerate(p))
        assert irreducible(p) == positive(product_of(q, q))
        assert irreducible(p) or not primitive(p)
    # the exercises: rows 1 1 over 2 2, and the ring of three
    assert push(((1, 1), (2, 2)), (1, 2)) == (3, 6) and push(((1, 1), (2, 2)), (1, -1)) == (0, 0)
    assert sorted(map(sum, ((1, 2, 0), (0, 1, 3), (1, 1, 1)))) == [3, 3, 4]
    ring = ((0, 0, 1), (1, 0, 0), (0, 1, 0))
    assert irreducible(ring) and not primitive(ring) and primitive(((1, 0, 1), (1, 0, 0), (0, 1, 0)))
    print('ok')
