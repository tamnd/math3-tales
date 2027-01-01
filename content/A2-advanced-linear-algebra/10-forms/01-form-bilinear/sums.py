"""The numbers of A2 10.1: one plate in two trades, and the two rules of change."""
from fractions import Fraction
from itertools import product

A = [[2, 1], [1, 2]]
P = [[1, 1], [0, 1]]  # the new rods (1, 0) and (1, 1) are its columns
W = (2, 1)  # the test arrow, in old numbers


def times(m, n):
    return [[sum(a * b for a, b in zip(row, col, strict=True)) for col in zip(*n, strict=True)] for row in m]


def turned(m):
    return [list(c) for c in zip(*m, strict=True)]


def det(m):
    return m[0][0] * m[1][1] - m[0][1] * m[1][0]


def back(m):
    d = Fraction(det(m))
    return [[m[1][1] / d, -m[0][1] / d], [-m[1][0] / d, m[0][0] / d]]


def move(m, v):
    return tuple(sum(a * x for a, x in zip(row, v, strict=True)) for row in m)


def meter(m, u, v):
    """The reading of the plate m for the left arrow u and the right arrow v."""
    return sum(u[i] * m[i][j] * v[j] for i in range(len(u)) for j in range(len(v)))


def three(u, v):
    """The three gauges under the soles: first number, second number, sum."""
    return [(u[0], v[0]), (u[1], v[1]), (sum(u), sum(v))]


def mover_plate(m, p):
    return times(times(back(p), m), p)


def meter_plate(m, p):
    return times(times(turned(p), m), p)


if __name__ == '__main__':
    box = list(product(range(-3, 4), repeat=2))
    for u, v in product(box, box):
        assert meter(A, u, v) == sum(a * b for a, b in three(u, v)) == meter(A, v, u)
    assert three((1, 0), (1, 1)) == [(1, 1), (0, 1), (1, 2)] and meter(A, (1, 0), (1, 1)) == 3
    assert all(meter(A, (1, 0), v) == 2 * v[0] + v[1] for v in box)
    assert meter(A, (2, 0), (1, 1)) == 6 and meter(A, (2, 0), (2, 2)) == 12
    # new rods: the mover, column by column, and the meter, reading by reading
    r = [(1, 0), (1, 1)]
    assert move(A, r[0]) == (2, 1) and move(A, r[1]) == (3, 3)
    assert mover_plate(A, P) == [[1, 0], [1, 3]]
    assert [[meter(A, a, b) for b in r] for a in r] == meter_plate(A, P) == [[2, 3], [3, 6]]
    assert move(P, (1, 1)) == W and meter(A, W, W) == 14
    assert meter([[2, 3], [3, 6]], (1, 1), (1, 1)) == 14 and meter([[1, 0], [1, 3]], (1, 1), (1, 1)) == 5
    assert times(A, P) == [[2, 3], [1, 3]]
    # rods of double length
    two = [[2, 0], [0, 2]]
    assert mover_plate(A, two) == A and meter_plate(A, two) == [[8, 4], [4, 8]]
    half = (Fraction(1, 2), Fraction(1, 2))
    assert meter([[8, 4], [4, 8]], half, half) == meter(A, (1, 1), (1, 1)) == 6
    # what stays: the determinant changes by the square of det P, the eigenvalues 1 and 3 only for the mover
    for a, b, c, d in product(range(-2, 3), repeat=4):
        q = [[a, b], [c, d]]
        if det(q):
            assert det(meter_plate(A, q)) == det(A) * det(q) ** 2 and det(mover_plate(A, q)) == det(A)
    assert det(A) == 3 and det([[8, 4], [4, 8]]) == 48 == 3 * det(two) ** 2 and det(P) == 1
    assert move(A, (1, 1)) == (3, 3) and move(A, (1, -1)) == (1, -1)
    # a quarter turn of the rods: both rules agree
    q = [[0, -1], [1, 0]]
    assert mover_plate(A, q) == meter_plate(A, q) == [[2, -1], [-1, 2]] and turned(q) == back(q)
    # the dot product in slanted rods, and an arrow with the new numbers 3, -1
    one = [[1, 0], [0, 1]]
    assert meter_plate(one, P) == [[1, 1], [1, 2]] and move(P, (3, -1)) == (2, -1)
    assert meter([[1, 1], [1, 2]], (3, -1), (3, -1)) == 5 == 2 * 2 + 1
    # other meters: one cannot see (0, 1), one reads 0 for (1, 1) with itself but not with (1, 0), one is not symmetric
    assert all(meter([[1, 0], [0, 0]], (0, 1), v) == 0 for v in box)
    assert meter([[1, 0], [0, -1]], (1, 1), (1, 1)) == 0 and meter([[1, 0], [0, -1]], (1, 1), (1, 0)) == 1
    s = [[1, 2], [0, 1]]
    assert meter(s, (1, 0), (0, 1)) == 2 and meter(s, (0, 1), (1, 0)) == 0
    for m in (A, one, [[1, 0], [0, -1]], s, [[1, 0], [0, 0]], [[1, 2], [2, 4]]):  # a blind arrow if and only if det is 0
        blind = [u for u in box if u != (0, 0) and all(meter(m, v, u) == 0 for v in [(1, 0), (0, 1)])]
        assert bool(blind) == (det(m) == 0)
    # think about it
    assert meter_plate(A, [[3, 0], [0, 3]]) == [[18, 9], [9, 18]] and meter_plate(A, [[0, 1], [1, 0]]) == A
    print('ok')
