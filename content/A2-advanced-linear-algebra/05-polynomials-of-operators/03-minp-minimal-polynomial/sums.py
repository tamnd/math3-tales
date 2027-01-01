"""The numbers of A2 5.3: two plates with 2, 2, 3 on the diagonal, and the shortest recipe of a plate."""
from fractions import Fraction


def mul(a, b):
    return [[sum(u * v for u, v in zip(row, col, strict=True)) for col in zip(*b, strict=True)] for row in a]


def go(a, v):
    return [sum(p * q for p, q in zip(row, v, strict=True)) for row in a]


def one(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def less(a, c):
    """The plate a - c I."""
    return [[v - (c if i == j else 0) for j, v in enumerate(row)] for i, row in enumerate(a)]


def silent(m):
    return not any(v for row in m for v in row)


def relation(rows):
    """The first row that is a mixture of the rows before it: the coefficients, or None."""
    kept = []
    for k, row in enumerate(rows):
        row, how = [Fraction(v) for v in row], [Fraction(int(i == k)) for i in range(len(rows))]
        for lead, r, h in kept:
            f = row[lead]
            row, how = [u - f * v for u, v in zip(row, r, strict=True)], [u - f * v for u, v in zip(how, h, strict=True)]
        lead = next((i for i, v in enumerate(row) if v), None)
        if lead is None:
            return how[:k + 1]
        f = row[lead]
        kept.append((lead, [v / f for v in row], [v / f for v in how]))
    return None


def shortest(a):
    """The minimal polynomial: the first power that is a mixture of the powers before it."""
    rows, power = [], one(len(a))
    for _ in range(len(a) ** 2 + 1):
        rows.append([v for row in power for v in row])
        power = mul(power, a)
    return relation(rows)


def shortest_of(a, v):
    rows = [list(v)]
    for _ in a:
        rows.append(go(a, rows[-1]))
    return relation(rows)


D = [[2, 0, 0], [0, 2, 0], [0, 0, 3]]
J = [[2, 1, 0], [0, 2, 0], [0, 0, 3]]
D_TWO = mul(less(D, 2), less(D, 3))
J_TWO = mul(less(J, 2), less(J, 3))
J_SQUARE = mul(less(J, 2), less(J, 2))
J_THREE = mul(J_SQUARE, less(J, 3))
UNITS = one(3)
TRACK = {name: [[e, go(less(a, 2), e), go(less(a, 3), go(less(a, 2), e))] for e in UNITS] for name, a in (('D', D), ('J', J))}
E2 = [UNITS[1], go(J, UNITS[1]), go(J, go(J, UNITS[1]))]

if __name__ == '__main__':
    assert silent(D_TWO) and J_TWO == [[0, -1, 0], [0, 0, 0], [0, 0, 0]] and silent(J_THREE)
    assert less(J, 2) == [[0, 1, 0], [0, 0, 0], [0, 0, 1]] and less(J, 3) == [[-1, 1, 0], [0, -1, 0], [0, 0, 0]]
    assert J_SQUARE == [[0, 0, 0], [0, 0, 0], [0, 0, 1]]
    assert shortest(D) == [6, -5, 1] and shortest(J) == [-12, 16, -7, 1]
    # (x - 2)^2 (x - 3) = x^3 - 7x^2 + 16x - 12 = (x - 2)(x^2 - 5x + 6)
    for x in range(-3, 6):
        assert (x - 2) ** 2 * (x - 3) == x ** 3 - 7 * x ** 2 + 16 * x - 12 == (x - 2) * (x ** 2 - 5 * x + 6)
    assert TRACK['J'][1] == [[0, 1, 0], [1, 0, 0], [-1, 0, 0]] and TRACK['J'][2] == [[0, 0, 1], [0, 0, 1], [0, 0, 0]]
    assert go(J, [-1, 0, 0]) == [-2, 0, 0]
    assert [shortest_of(J, e) for e in UNITS] == [[-2, 1], [4, -4, 1], [-3, 1]]
    assert E2 == [[0, 1, 0], [1, 2, 0], [4, 4, 0]] and [E2[2][i] - 4 * E2[1][i] + 4 * E2[0][i] for i in range(3)] == [0, 0, 0]
    assert shortest([[2, 1], [1, 2]]) == [3, -4, 1] and shortest(one(3)) == [-1, 1] and shortest([[0, 0], [0, 0]]) == [0, 1]
    # the questions
    assert shortest([[3, 0], [0, 3]]) == [-3, 1] and shortest([[3, 1], [0, 3]]) == [9, -6, 1]
    assert shortest([[1] * 3] * 3) == [0, -3, 1] and shortest([[1, 0, 0], [0, 2, 0], [0, 0, 1]]) == [2, -3, 1]
    print('ok')
