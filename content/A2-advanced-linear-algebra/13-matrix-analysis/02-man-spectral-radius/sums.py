"""The numbers of tale 13.2: the plate 1/2 8 over 0 1/2 in a hall that sends each answer back.

All claims are carried by fractions. A root of a norm is rounded for print only, and it is checked by a power.
"""
from cmath import rect
from fractions import Fraction as F
from math import exp, log, pi, sqrt

H = F(1, 2)
A = ((H, F(8)), (F(0), H))
I2 = ((1, 0), (0, 1))
SIZES = (1, 2, 5, 10, 20, 100)  # the numbers of beats in the table of roots


def push(m, v):
    return tuple(sum(a * x for a, x in zip(row, v, strict=True)) for row in m)


def times(a, b):
    return tuple(tuple(sum(x * y for x, y in zip(row, col, strict=True)) for col in zip(*b, strict=True)) for row in a)


def power(m, k):
    out = tuple(tuple(int(i == j) for j in range(len(m))) for i in range(len(m)))
    for _ in range(k):
        out = times(out, m)
    return out


def row_sum(m):
    return max(sum(map(abs, r)) for r in m)


def echo(k, v=(0, 1)):
    """The pushes 0 to k: each is the answer to the one before."""
    out = [tuple(map(F, v))]
    for _ in range(k):
        out.append(push(A, out[-1]))
    return out


def root(k):
    """The k-th root of the norm of the k-th power: 2**-k (1 + 16 k)."""
    return exp(log(1 + 16 * k) / k) / 2


def totals(k, c=(0, 1)):
    """The pushes x = Ax + c from x = 0: the sum of all echoes so far."""
    out = [(F(0), F(0))]
    for _ in range(k):
        a = push(A, out[-1])
        out.append((a[0] + c[0], a[1] + c[1]))
    return out


if __name__ == '__main__':
    e = echo(20)
    assert e[:7] == [(0, 1), (8, H), (8, F(1, 4)), (6, F(1, 8)), (4, F(1, 16)), (F(5, 2), F(1, 32)), (F(3, 2), F(1, 64))]
    assert e[10][0] == F(80, 512) and round(float(e[10][0]), 3) == 0.156 and round(float(e[20][0]), 4) == 0.0003 and e[20][0] == F(160, 2**19)
    assert e[10][1] == F(1, 1024)
    assert push(A, (1, 0)) == (H, 0)
    # the corner: one of the k beats crosses with the factor 8, the others halve
    for k in range(1, 101):
        p = power(A, k)
        assert p == ((H**k, 8 * k * H**(k - 1)), (0, H**k))
        assert row_sum(p) == H**k * (1 + 16 * k)
        assert push(p, (0, 1)) == echo(k)[k]
    assert (row_sum(A), row_sum(power(A, 2)), row_sum(power(A, 5)), row_sum(power(A, 10))) == (F(17, 2), F(33, 4), F(81, 32), F(161, 1024))
    assert [round(root(k), 2) for k in SIZES] == [8.5, 2.87, 1.2, 0.83, 0.67, 0.54]
    for k in SIZES:  # a second way: the k-th power of the rounded root lies on both sides of the norm
        n = row_sum(power(A, k))
        assert F(str(round(root(k), 3) - .001)[:6])**k < n < F(str(round(root(k), 3) + .001)[:6])**k
    # the unit of 64 for the first dial
    D, Di = ((64, 0), (0, 1)), ((F(1, 64), 0), (0, 1))
    N = times(times(Di, A), D)
    assert N == ((H, F(1, 8)), (0, H)) and row_sum(N) == F(5, 8)
    assert times(times(((F(1, 800), 0), (0, 1)), A), ((800, 0), (0, 1)))[0][1] == F(1, 100)
    # a plate that is not 0 and has the spectral radius 0
    Z = ((0, 8), (0, 0))
    assert times(Z, Z) == ((0, 0), (0, 0)) and row_sum(Z) == 8
    # the border
    T, S = ((0, -1), (1, 0)), ((1, 1), (0, 1))
    assert power(T, 4) == I2 and power(T, 2) == ((-1, 0), (0, -1)) and all(power(S, k)[0][1] == k for k in range(30))
    assert all(power(((H, 0), (0, 1)), k) == ((H**k, 0), (0, 1)) for k in range(30))
    # the loop of real pushes of a complex eigenvector: one beat gives |lambda| times another push of the loop
    K = ((3, -5), (1, -1))  # the eigenvalues are 1 + i and 1 - i
    lam, v = 1 + 1j, (2 + 1j, 1)
    assert all(abs(sum(a * x for a, x in zip(row, v, strict=True)) - lam * y) < 1e-12 for row, y in zip(K, v, strict=True))
    for n in range(24):
        z, turn = rect(1, n * pi / 12), rect(1, (n + 3) * pi / 12)
        got = push(K, tuple((z * x).real for x in v))
        assert all(abs(g - sqrt(2) * (turn * x).real) < 1e-12 for g, x in zip(got, v, strict=True))
    # a symmetric plate has no hump: 1/2 1/4 over 1/4 1/2 has the eigenvalues 3/4 and 1/4
    M = ((H, F(1, 4)), (F(1, 4), H))
    assert push(M, (1, 1)) == (F(3, 4), F(3, 4)) and push(M, (1, -1)) == (F(1, 4), F(-1, 4))
    # the sum of all echoes
    R = ((2, 32), (0, 2))
    B = ((H, -8), (0, H))
    assert times(B, R) == I2 and times(R, B) == I2 and push(R, (0, 1)) == (32, 2) and push(B, (32, 2)) == (0, 1)
    t = totals(20)
    assert t[:7] == [(0, 0), (0, 1), (8, F(3, 2)), (16, F(7, 4)), (22, F(15, 8)), (26, F(31, 16)), (F(57, 2), F(63, 32))]
    assert t[7][0] == 30 and sum(v[0] for v in e[:7]) == 30 and 0 < 32 - t[20][0] < F(1, 1000)
    for start in ((0, 0), (100, -7), (-3, 50)):  # the error of the iteration is an echo without new pushes
        x = tuple(map(F, start))
        for _ in range(12):
            err = (x[0] - 32, x[1] - 2)
            a = push(A, x)
            x = (a[0], a[1] + 1)
            assert (x[0] - 32, x[1] - 2) == push(A, err)
    # the puzzles
    assert times(((0, H), (H, 0)), ((0, H), (H, 0))) == ((F(1, 4), 0), (0, F(1, 4)))
    P = ((F(4, 3), F(2, 3)), (F(2, 3), F(4, 3)))
    assert times(((1, -H), (-H, 1)), P) == I2
    print('ok')
