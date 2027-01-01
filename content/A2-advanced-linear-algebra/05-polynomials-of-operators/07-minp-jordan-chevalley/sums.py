"""The numbers of A2 5.7: a clean cut, a cut in the wrong place, and the cut that the rooms show."""
from itertools import product

B, N = [[2, 1], [0, 2]], [[0, 1], [0, 0]]
C, DIAGONAL = [[1, 1], [0, 2]], [[1, 0], [0, 2]]
A = [[2, 1, 1], [0, 2, 0], [0, 0, 3]]
E3 = [[0, 0, 1], [0, 0, 0], [0, 0, 1]]
S3 = [[2, 0, 1], [0, 2, 0], [0, 0, 3]]
N3 = [[0, 1, 0], [0, 0, 0], [0, 0, 0]]
BEATS = (1, 2, 3, 10)


def go(a, v):
    return tuple(sum(p * q for p, q in zip(row, v, strict=True)) for row in a)


def mul(a, b):
    return [list(r) for r in zip(*(go(a, c) for c in zip(*b, strict=True)), strict=True)]


def add(a, b, k=1):
    return [[p + k * q for p, q in zip(u, v, strict=True)] for u, v in zip(a, b, strict=True)]


def one(n, k=1):
    return [[k * int(i == j) for j in range(n)] for i in range(n)]


def power(a, n):
    out = one(len(a))
    for _ in range(n):
        out = mul(out, a)
    return out


def zero(a):
    return not any(any(row) for row in a)


if __name__ == '__main__':
    assert add(one(2, 2), N) == B and zero(mul(N, N))
    for n in range(1, 12):
        assert power(B, n) == [[2 ** n, n * 2 ** (n - 1)], [0, 2 ** n]]
    assert power(B, 10) == [[1024, 5120], [0, 1024]] and [power(B, n)[0] for n in BEATS] == [[2, 1], [4, 4], [8, 12], [1024, 5120]]
    # Oliver's cut
    assert add(DIAGONAL, N) == C and mul(DIAGONAL, N) == [[0, 1], [0, 0]] and mul(N, DIAGONAL) == [[0, 2], [0, 0]]
    assert add(mul(DIAGONAL, DIAGONAL), mul(DIAGONAL, N), 2) == [[1, 2], [0, 4]] and mul(C, C) == [[1, 3], [0, 4]]
    assert go(DIAGONAL, go(N, (0, 1))) == (1, 0) and go(N, go(DIAGONAL, (0, 1))) == (2, 0)
    assert go(C, (1, 0)) == (1, 0) and go(C, (1, 1)) == (2, 2) and zero(mul(add(C, one(2), -1), add(C, one(2), -2)))
    # the plate with three dials
    M = add(A, one(3, 2), -1)
    assert M == [[0, 1, 1], [0, 0, 0], [0, 0, 1]] and mul(M, M) == E3 and add(one(3, 2), E3) == S3 and add(A, S3, -1) == N3
    assert add(add(mul(A, A), A, -4), one(3, 6)) == S3
    assert zero(mul(N3, N3)) and mul(S3, N3) == mul(N3, S3) == [[0, 2, 0], [0, 0, 0], [0, 0, 0]]
    assert zero(mul(mul(M, M), add(A, one(3, 3), -1))) and not zero(mul(M, add(A, one(3, 3), -1)))
    for v, c in (((1, 0, 0), 2), ((0, 1, 0), 2), ((1, 0, 1), 3)):
        assert go(S3, v) == tuple(c * u for u in v)
    assert [go(A, v) for v in ((1, 0, 0), (0, 1, 0), (1, 0, 1))] == [(2, 0, 0), (1, 2, 0), (3, 0, 3)]
    assert [go(N3, v) for v in ((1, 0, 0), (0, 1, 0), (1, 0, 1))] == [(0, 0, 0), (1, 0, 0), (0, 0, 0)]
    # how the rooms are found, and a hundred beats
    for v in product(range(-3, 4), repeat=3):
        a, b, c = v
        assert go(M, v) == (b + c, 0, c) and go(M, go(M, v)) == (c, 0, c)
    assert go(S3, go(N3, (0, 1, 0))) == go(N3, go(S3, (0, 1, 0))) == (2, 0, 0) and go(S3, (0, 1, 0)) == (0, 2, 0)
    assert power(A, 100) == add(power(S3, 100), mul(power(S3, 99), N3), 100) and go(power(A, 100), (0, 1, 0)) == (100 * 2 ** 99, 2 ** 100, 0)
    # the cut along the diagonal fails here because of the 1 at the right
    d, rest = [[2, 0, 0], [0, 2, 0], [0, 0, 3]], [[0, 1, 1], [0, 0, 0], [0, 0, 0]]
    assert mul(d, rest) == [[0, 2, 2], [0, 0, 0], [0, 0, 0]] and mul(rest, d) == [[0, 2, 3], [0, 0, 0], [0, 0, 0]]
    # a search: no other whole S and N with small numbers fit B
    found = []
    for p, q, r, s in product(range(-3, 6), repeat=4):
        sp = [[p, q], [r, s]]
        n = add(B, sp, -1)
        if zero(mul(n, n)) and mul(sp, n) == mul(n, sp) and (sp[0][1] == sp[1][0] == 0 and p == s or (p - s) ** 2 + 4 * q * r > 0):
            found.append(sp)
    assert found == [one(2, 2)]
    # the questions
    Q = [[3, 1], [-1, 1]]
    assert zero(power(add(Q, one(2, 2), -1), 2)) and mul(Q, Q) == [[8, 4], [-4, 0]] == add(one(2, 4), add(Q, one(2, 2), -1), 4)
    assert mul(DIAGONAL, DIAGONAL) == [[1, 0], [0, 4]]
    W = [[2, 1, 0], [0, 2, 0], [0, 0, 5]]
    assert add(W, [[2, 0, 0], [0, 2, 0], [0, 0, 5]], -1) == N3 and mul(W, N3) == mul(N3, W)
    print('ok')
