"""The numbers of A2 14.3. A round takes a plate apart into a turn Q and a triangle R and puts them together as RQ."""
from fractions import Fraction as F
from math import hypot, log, sqrt


def mul(a, b):
    return [[sum(x * y for x, y in zip(row, col, strict=True)) for col in zip(*b, strict=True)] for row in a]


def flip(a):
    return [list(row) for row in zip(*a, strict=True)]


def two(a, s=0):
    """One round for a plate with two lines, exact: Q times n, R times n, and RQ + s. Here n*n = square."""
    (p, q), (r, t) = [[F(v) for v in row] for row in a]
    p, t = p - s, t - s
    square = p * p + r * r
    Q, R = [[p, -r], [r, p]], [[square, p * q + r * t], [F(0), p * t - r * q]]
    B = [[v / square for v in row] for row in mul(R, Q)]
    return Q, R, square, [[B[0][0] + s, B[0][1]], [B[1][0], B[1][1] + s]]


BELL = [[F(2), F(1)], [F(1), F(2)]]
ROUNDS = [BELL]
for _ in range(4):
    ROUNDS.append(two(ROUNDS[-1])[3])
SHIFTED = [ROUNDS[1], two(ROUNDS[1], F(6, 5))[3]]
ARROWS = [(1, 0)]
for _ in range(3):
    ARROWS.append((2 * ARROWS[-1][0] + ARROWS[-1][1], ARROWS[-1][0] + 2 * ARROWS[-1][1]))


def chain(h, s):
    """One round for a plate with zeros below the second diagonal, in decimals, by plane turns."""
    n = len(h)
    r, turns = [[v - (s if i == j else 0) for j, v in enumerate(row)] for i, row in enumerate(h)], []
    for k in range(n - 1):
        d = hypot(r[k][k], r[k + 1][k])
        c, z = (r[k][k] / d, r[k + 1][k] / d) if d else (1, 0)
        turns.append((c, z))
        for j in range(n):
            r[k][j], r[k + 1][j] = c * r[k][j] + z * r[k + 1][j], -z * r[k][j] + c * r[k + 1][j]
    for k, (c, z) in enumerate(turns):
        for row in r:
            row[k], row[k + 1] = c * row[k] + z * row[k + 1], -z * row[k] + c * row[k + 1]
    return [[v + (s if i == j else 0) for j, v in enumerate(row)] for i, row in enumerate(r)]


def wilkinson(h):
    a, b, c, d = h[-2][-2], h[-2][-1], h[-1][-2], h[-1][-1]
    root = sqrt((a - d) ** 2 / 4 + b * c)
    return min(((a + d) / 2 + root, (a + d) / 2 - root), key=lambda v: abs(v - d))


FIVE = [[5 - i if i == j else 1 if abs(i - j) == 1 else 0 for j in range(5)] for i in range(5)]


def corner(shift, rounds):
    """The size of the last number under the diagonal, before the first round and after each one."""
    h, out = [list(map(float, row)) for row in FIVE], []
    for _ in range(rounds + 1):
        out.append(abs(h[-1][-2]))
        h = chain(h, shift(h))
    return out, h


NONE, SETTLED = corner(lambda h: 0, 60)
QUICK, _ = corner(wilkinson, 4)

if __name__ == '__main__':
    Q, R, square, B = two(BELL)
    assert (Q, R, square) == ([[2, -1], [1, 2]], [[5, 4], [0, 3]], 5) and mul(Q, R) == [[10, 5], [5, 10]]
    assert mul(flip(Q), Q) == [[5, 0], [0, 5]]
    assert B == [[F(14, 5), F(3, 5)], [F(3, 5), F(6, 5)]] and ROUNDS[2] == [[F(122, 41), F(9, 41)], [F(9, 41), F(42, 41)]]
    for P in ROUNDS:
        assert P[0][0] + P[1][1] == 4 and P[0][0] * P[1][1] - P[0][1] * P[1][0] == 3
    for k in range(1, 4):  # the plate seen after the turns that bring e1 to the k-th arrow
        a, b = ARROWS[k]
        S = [[a, -b], [b, a]]
        assert mul(mul(flip(S), BELL), S) == [[v * (a * a + b * b) for v in row] for row in ROUNDS[k]]
        assert (a, b) == ((3 ** k + 1) // 2, (3 ** k - 1) // 2)
    assert [f'{float(v):.4f}' for P in ROUNDS[1:] for v in (P[0][0], P[0][1], P[1][1])] == [
        '2.8000', '0.6000', '1.2000', '2.9756', '0.2195', '1.0244', '2.9973', '0.0740', '1.0027', '2.9997', '0.0247', '1.0003']
    # the shift 1.2 wins two rounds in one, and the next one leaves 0.0001
    assert -SHIFTED[1][0][1] == ROUNDS[3][0][1] == F(27, 365)
    assert f'{abs(float(two(SHIFTED[1], SHIFTED[1][1][1])[3][0][1])):.4f}' == '0.0001'
    # a shift of 2 stalls, and the quarter turn comes back
    assert two(BELL, 2)[3] == [[2, -1], [-1, 2]] and two([[2, -1], [-1, 2]], 2)[3] == BELL and two([[0, -1], [1, 0]])[3] == [[0, -1], [1, 0]]
    assert round(log(10) / log(10 / 9.9)) == 229
    assert [f'{v:.1e}' for v in QUICK[:4]] == ['1.0e+00', '1.1e-01', '3.4e-05', '4.5e-16']
    assert [round(SETTLED[i][i], 4) for i in range(5)] == [5.7462, 4.2077, 3.0, 1.7923, 0.2538]
    # question 1
    assert two([[1, 1], [1, 0]])[3] == [[F(3, 2), F(-1, 2)], [F(-1, 2), F(-1, 2)]]
