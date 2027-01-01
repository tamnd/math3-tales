"""The numbers of D11 2.4: bills that are joined two at a time."""
from fractions import Fraction as F
from itertools import combinations
from math import prod

BILLS = [F(1), F(1, 2), F(1, 3), F(1, 4)]


def till(a, b):
    return a + b + a * b


def mean(a, b):
    return (a + b) / 2


def taps(a, b):
    return a * b / (a + b)


def join(bills, i, j, rule=till):
    """The counter after the bills number i and j (i < j) went through the till: the new bill lies in front."""
    return [rule(bills[i], bills[j])] + [v for k, v in enumerate(bills) if k not in (i, j)]


def steps(bills, pairs, rule=till):
    rows = [list(bills)]
    for i, j in pairs:
        rows.append(join(rows[-1], i, j, rule))
    return rows


BIG = steps(BILLS, [(0, 1)] * 3)               # 1 with 1/2, then the new bill with 1/3, then with 1/4
LITTLE = [BILLS, [F(2, 3), F(1), F(1, 2)], [F(3, 2), F(1)], [F(4)]]  # 1/3 with 1/4, then 1/2, then 1


def orders(bills, rule=till):
    """All ways to join until one bill is left: the list of the last bills."""
    if len(bills) == 1:
        return bills
    return [end for i, j in combinations(range(len(bills)), 2) for end in orders(join(bills, i, j, rule), rule)]


def dressed(bills):
    return prod(v + 1 for v in bills)


def turn(a, b):
    """The move of the third question."""
    return F(3, 5) * a - F(4, 5) * b, F(4, 5) * a + F(3, 5) * b


if __name__ == '__main__':
    assert len(orders(BILLS)) == 18 and set(orders(BILLS)) == {4}
    assert BIG == [BILLS, [2, F(1, 3), F(1, 4)], [3, F(1, 4)], [4]]
    assert LITTLE[1:] == [join(BILLS, 2, 3), [till(F(2, 3), F(1, 2)), 1], [till(F(3, 2), F(1))]]
    assert [sum(r) for r in BIG] == [F(25, 12), F(31, 12), F(13, 4), 4]
    assert [prod(r) for r in BIG] == [F(1, 24), F(1, 6), F(3, 4), 4]
    assert [dressed(r) for r in BIG + LITTLE] == [5] * 8
    tips = [F(1, 2), F(2, 3), F(3, 4)], [F(1, 12), F(1, 3), F(3, 2)]
    assert tips[0] == [1 * F(1, 2), 2 * F(1, 3), 3 * F(1, 4)] and tips[1] == [F(1, 3) * F(1, 4), F(2, 3) * F(1, 2), F(3, 2) * 1]
    assert sum(tips[0]) == sum(tips[1]) == F(23, 12) and F(25, 12) + F(23, 12) == 4
    # the rule in general, on many fractions, and 1, 1/2, ..., 1/n gives n
    some = [F(p, q) for p in range(0, 8) for q in range(1, 8)]
    assert all(till(a, b) + 1 == (a + 1) * (b + 1) for a in some for b in some)
    assert all(dressed([F(1, k) for k in range(1, n + 1)]) - 1 == n for n in range(1, 101))
    assert all(set(orders([F(1, k) for k in range(1, n + 1)])) == {n} for n in range(1, 6))
    # the till of the middle: three orders, three ends
    assert sorted(orders([F(1), F(2), F(3)], mean)) == [F(7, 4), 2, F(9, 4)]
    assert mean(mean(F(1), F(2)), F(3)) == F(9, 4) and mean(mean(F(1), F(3)), F(2)) == 2 and mean(mean(F(2), F(3)), F(1)) == F(7, 4)
    # two taps
    assert taps(F(3), F(6)) == 2 and F(1, 3) + F(1, 6) == F(1, 2)
    assert all(1 / taps(a, b) == 1 / a + 1 / b for a in some if a for b in some if b)
    assert set(orders([F(3), F(6), F(2)], taps)) == {1}
    # questions
    assert set(orders([F(1), F(2), F(3)])) == {23} and 2 * 3 * 4 - 1 == 23
    assert set(orders([F(1, 2), F(1, 3), F(1, 4)], lambda a, b: a + b - a * b)) == {F(3, 4)}
    assert all(1 - (a + b - a * b) == (1 - a) * (1 - b) for a in some for b in some)
    assert all(sum(v * v for v in turn(a, b)) == a * a + b * b for a in some for b in some)
    assert 9 + 16 + 144 == 169 and 16 + 36 + 144 == 196 and turn(F(3), F(4)) == (F(-7, 5), F(24, 5))
    print('ok')
