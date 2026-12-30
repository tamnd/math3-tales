"""The numbers of A1 9.1: a man with a coin, three squares, two false coins, and a Sunday."""
from fractions import Fraction as F

HALF = F(1, 2)
P = [[HALF, 0, HALF], [HALF, HALF, 0], [0, HALF, HALF]]  # column = from, row = to: Clock, Fountain, Book
HEADS = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]  # a coin with two heads
TAILS = [[0, 0, 1], [1, 0, 0], [0, 1, 0]]  # a coin with two tails
SUNDAY = [[HALF, 0, F(1, 4)], [HALF, HALF, 0], [0, HALF, F(3, 4)]]  # two coins in Book Square, and he goes on only after two tails
CLOCK, FOUNTAIN, BOOK = [1, 0, 0], [0, 1, 0], [0, 0, 1]
THIRD = [F(1, 3)] * 3


def step(m, x):
    return [sum(m[i][j] * x[j] for j in range(3)) for i in range(3)]


def product(m, n):
    return [[sum(m[i][k] * n[k][j] for k in range(3)) for j in range(3)] for i in range(3)]


def walk(m, x, hours):
    out = [x]
    for _ in range(hours):
        out.append(step(m, out[-1]))
    return out


def power(m, n):
    out = HEADS
    for _ in range(n):
        out = product(out, m)
    return out


SUGAR = [[int(32 * v) for v in x] for x in walk(P, CLOCK, 5)]

if __name__ == '__main__':
    assert 2 ** 10 == 1024 and 2 ** 20 == 1048576
    assert walk(P, CLOCK, 2) == [[1, 0, 0], [HALF, HALF, 0], [F(1, 4), HALF, F(1, 4)]]
    assert SUGAR == [[32, 0, 0], [16, 16, 0], [8, 16, 8], [8, 12, 12], [10, 10, 12], [11, 10, 11]]
    assert all((32 * v).denominator == 1 for x in walk(P, CLOCK, 5) for v in x) and any((32 * v).denominator > 1 for v in walk(P, CLOCK, 6)[-1])
    # each column adds to 1, in each of the four machines, and also after many steps
    for m in (P, HEADS, TAILS, SUNDAY, power(P, 7)):
        assert all(sum(row[j] for row in m) == 1 for j in range(3))
    # the steady state, and the streams between the squares
    assert step(P, THIRD) == THIRD and HALF * F(1, 3) == F(1, 6)
    sun = [F(1, 4), F(1, 4), HALF]
    assert all(v > 0 for row in power(SUNDAY, 2) for v in row) and .47 < walk(SUNDAY, CLOCK, 6)[-1][2] < .53
    assert step(SUNDAY, sun) == sun and sun[0] / 2 == sun[1] / 2 == sun[2] / 4 == F(1, 8)
    # after two hours three quarters of the chance is the same for each start; the other quarter stays in one lump
    two = power(P, 2)
    assert two == [[F(1, 4), F(1, 4), HALF], [HALF, F(1, 4), F(1, 4)], [F(1, 4), HALF, F(1, 4)]]
    rest = [[4 * (v - F(1, 4)) for v in row] for row in two]
    assert sorted(map(sorted, rest)) == [[0, 0, 1]] * 3 and power(rest, 3) == HEADS
    # so the start counts for one quarter after 2 hours and for 1 in 1,048,576 after 20 hours
    assert F(1, 4) ** 10 == F(1, 1048576)
    for k in range(1, 6):
        a, b = walk(P, CLOCK, 2 * k)[-1], walk(P, BOOK, 2 * k)[-1]
        assert sum(abs(p - q) for p, q in zip(a, b, strict=True)) == 2 * F(1, 4) ** k
    # the false coins: both have the steady state 1/3, and both do not go to it
    for m in (HEADS, TAILS):
        assert step(m, THIRD) == THIRD
        assert all(0 in [v for row in power(m, n) for v in row] for n in range(1, 13))
    assert power(TAILS, 3) == HEADS
    # questions: a coin that stays three times in four, and two places with chances 0.1 and 0.2
    slow = [[F(3, 4), 0, F(1, 4)], [F(1, 4), F(3, 4), 0], [0, F(1, 4), F(3, 4)]]
    assert step(slow, THIRD) == THIRD and all(v > 0 for row in power(slow, 2) for v in row)
    town = [F(2, 3), F(1, 3)]
    assert [F(9, 10) * town[0] + F(2, 10) * town[1], F(1, 10) * town[0] + F(8, 10) * town[1]] == town
