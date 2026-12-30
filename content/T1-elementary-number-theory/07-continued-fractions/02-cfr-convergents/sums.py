"""The numbers of T1 7.2: what the mouse leaves of the tower [2; 3, 4, 2]."""
from fractions import Fraction as F
from math import gcd

FLOORS = [2, 3, 4, 2]


def value(floors):
    x = F(floors[-1])
    for a in reversed(floors[:-1]):
        x = a + 1 / x
    return x


def convergents(floors):
    """The pairs (p, q) by the rule: floor times the last, plus the one before the last."""
    p, q, p1, q1, out = 1, 0, 0, 1, []
    for a in floors:
        p, p1, q, q1 = a * p + p1, p, a * q + q1, q
        out.append((p, q))
    return out


PAIRS = convergents(FLOORS)
MISSES = [F(p * 29 - 67 * q, 29 * q) for p, q in PAIRS]  # how far each wheel is from 67/29

if __name__ == '__main__':
    assert PAIRS == [(2, 1), (7, 3), (30, 13), (67, 29)]
    assert [value(FLOORS[:k]) for k in (1, 2, 3, 4)] == [F(p, q) for p, q in PAIRS]
    # errors of the table, in the text rounded
    assert [round(float(F(p, q)), 5) for p, q in PAIRS] == [2, 2.33333, 2.30769, 2.31034]
    assert [abs(round(float(m), 5)) for m in MISSES] == [0.31034, 0.02299, 0.00265, 0]
    assert MISSES[1] == F(2, 87) and MISSES[2] == F(-1, 377)
    # the hole t: (7t + 2) / (3t + 1)
    for t in [F(1), F(4), F(9, 2), F(17, 5), F(100)]:
        assert 2 + 1 / (3 + 1 / t) == (7 * t + 2) / (3 * t + 1)
    assert (7 * 4 + 2, 3 * 4 + 1) == (30, 13) and (30 * 2 + 7, 13 * 2 + 3) == (67, 29)
    assert (7 * F(9, 2) + 2) / (3 * F(9, 2) + 1) == F(67, 29) and value([2, 3, 5]) == F(37, 16)
    assert 9 * F(1, 1) == 9 and F(9, 29) != F(2 + 7, 1 + 3) and F(2 + 7, 1 + 3) == F(9, 4)
    # crosswise products
    assert (7 * 1 - 2 * 3, 30 * 3 - 7 * 13, 67 * 13 - 30 * 29) == (1, -1, 1) and (67 * 13, 30 * 29) == (871, 870)
    assert F(7, 3) - 2 == F(1, 3) and F(7, 3) - F(30, 13) == F(1, 39) and F(67, 29) - F(30, 13) == F(1, 377)
    # what rests in the small wheel: 13 turns of 67 teeth
    assert divmod(67 * 13, 29) == (30, 1)
    # all solutions of 67x - 29y = 1 with small x
    sols = [(x, y) for x in range(0, 101) for y in range(0, 300) if 67 * x - 29 * y == 1]
    assert sols == [(13, 30), (42, 97), (71, 164), (100, 231)] and 67 * 65 - 29 * 150 == 5
    assert not any((134 * x - 1) % 58 == 0 for x in range(58))
    # matrices
    def mul(a, b):
        return [[sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    m = [[1, 0], [0, 1]]
    for a in FLOORS:
        m = mul(m, [[a, 1], [1, 0]])
    assert m == [[67, 30], [29, 13]]
    # think about it: [2; 3, 1, 4] and the numbers of Fibonacci
    assert convergents([2, 3, 1, 4]) == [(2, 1), (7, 3), (9, 4), (43, 19)] and 43 * 4 - 9 * 19 == 1
    assert [q for _, q in convergents([1] * 7)] == [1, 1, 2, 3, 5, 8, 13]
    # the fourth root of 2 in the history note, and the steps between 7/3 and 30/13
    assert convergents([1, 5, 3, 1, 1]) == [(1, 1), (6, 5), (19, 16), (25, 21), (44, 37)] and value([1, 5, 2]) == F(13, 11)
    assert 19 ** 4 < 2 * 16 ** 4 and 25 ** 4 > 2 * 21 ** 4 and 44 ** 4 < 2 * 37 ** 4 and 69 ** 4 > 2 * 58 ** 4  # 2^(1/4) is between [1;5,3,1,1] and [1;5,3,1,2]
    assert [(2 + 7 * k, 1 + 3 * k) for k in range(1, 5)] == [(9, 4), (16, 7), (23, 10), (30, 13)]
    # general claims for all towers with up to 5 floors and numbers up to 4
    lists = [[a] for a in range(0, 5)]
    fib = [1, 1, 2, 3, 5, 8]
    for x in lists:
        if len(x) < 5:
            lists += [x + [a] for a in range(1, 5)]
        c = convergents(x)
        for n, (p, q) in enumerate(c):
            assert F(p, q) == value(x[:n + 1]) and gcd(p, q) == 1 and q >= fib[n]
            if n:
                r, s = c[n - 1]
                assert p * s - r * q == (-1) ** (n - 1) and q >= s
            if n > 1:
                r, s = c[n - 2]
                assert p * s - r * q == (-1) ** n * x[n]
    print('ok')
