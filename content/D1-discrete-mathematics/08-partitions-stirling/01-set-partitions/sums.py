"""The numbers of D1 8.1. Each partition is listed one by one and compared with the formulas."""
from itertools import product
from math import comb, factorial, prod


def partitions(items):
    """All partitions of a list into blocks. The blocks and the things in them keep the order of the list."""
    if not items:
        return [[]]
    *rest, last = items
    out = []
    for p in partitions(rest):
        out += [[b + [last] if i == j else b for j, b in enumerate(p)] for i in range(len(p))] + [p + [[last]]]
    return out


def count(n, k):
    """S(n, k), found by listing."""
    return sum(len(p) == k for p in partitions(list(range(1, n + 1))))


def rule(n, k):
    """S(n, k), found with the rule of the tale."""
    if n == 0 or k == 0:
        return int(n == k)
    return k * rule(n - 1, k) + rule(n - 1, k - 1)


def falling(x, k):
    return prod(x - i for i in range(k))


TABLE = [[rule(n, k) for k in range(1, n + 1)] for n in range(1, 7)]
SEVEN = [p for p in partitions([1, 2, 3, 4]) if len(p) == 2]
SIDES = list(product('LR', repeat=4))
PIERS = [rule(3, k) * falling(4, k) for k in (1, 2, 3)]

if __name__ == '__main__':
    assert TABLE == [[1], [1, 1], [1, 3, 1], [1, 7, 6, 1], [1, 15, 25, 10, 1], [1, 31, 90, 65, 15, 1]]
    assert all(count(n, k) == rule(n, k) for n in range(8) for k in range(9))
    # the first ticket
    assert len(SIDES) == 2**4 == 16 and len(SEVEN) == 7 and 16 - 7 == 9
    assert sum(len(set(s)) == 1 for s in SIDES) == 2 and (16 - 2) // 2 == 7
    assert sum(min(map(len, p)) == 1 for p in SEVEN) == 4 and sum(min(map(len, p)) == 2 for p in SEVEN) == 3
    # the fifth jacket
    five = [p for p in partitions([1, 2, 3, 4, 5]) if len(p) == 3]
    assert count(4, 3) == 6 == comb(4, 2) and sum([5] in p for p in five) == 7 and sum([5] not in p for p in five) == 18 == 3 * 6 and len(five) == 25
    assert 3 * 25 + 15 == 90 == count(6, 3)
    # the shortcuts and the painted boats
    assert all(rule(n, 2) == 2 ** (n - 1) - 1 and rule(n, n - 1) == comb(n, 2) for n in range(2, 9))
    assert rule(6, 2) == 31 and rule(6, 5) == 15
    painted = sum(len(set(s)) == 3 for s in product(range(3), repeat=6))
    assert painted == 540 == 90 * factorial(3) == 3**6 - 3 * 2**6 + 3 == 729 - 192 + 3
    # powers
    assert PIERS == [4, 36, 24] and sum(PIERS) == 4**3 == 64
    assert all(x**n == sum(rule(n, k) * falling(x, k) for k in range(n + 1)) for n in range(7) for x in (-2, -1, 0, 1, 2, 3, 4, 7, 0.5))
    x = 0.5
    assert (x, 3 * x * (x - 1), x * (x - 1) * (x - 2), x**3) == (0.5, -0.75, 0.375, 0.125)
    # the questions
    assert count(4, 3) == 6 and 3 * 90 + 31 == 301 == count(7, 3) and rule(8, 2) == 127 == (2**8 - 2) // 2 and 2**8 // 2 == 128
    print('D1 8.1: all sums are right')
