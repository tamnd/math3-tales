"""The numbers of D1 8.5. For each drawer all ways are listed and compared with the rule in the drawer."""
from itertools import combinations_with_replacement, permutations, product
from math import comb, factorial, perm


def S(n, k):
    if n == 0 or k == 0:
        return int(n == k)
    return k * S(n - 1, k) + S(n - 1, k - 1)


def p(n, k):
    if n < 0 or n == 0 or k == 0:
        return int(n == k == 0)
    return p(n - 1, k - 1) + p(n - k, k)


def rule(row, column, k, n):
    """The rule in a drawer, for k balls (k at least 1) and n boxes. Rows: names on both, on the boxes, on the balls, on neither."""
    few = int(k <= n)
    return [[n**k, perm(n, k), factorial(n) * S(k, n)],
            [comb(n + k - 1, k), comb(n, k), comb(k - 1, n - 1)],
            [sum(S(k, j) for j in range(1, n + 1)), few, S(k, n)],
            [sum(p(k, j) for j in range(1, n + 1)), few, p(k, n)]][row][column]


def listed(row, column, k, n):
    """The number of ways, found by listing. A way without names is the smallest of all its copies."""
    ways = set()
    for w in product(range(n), repeat=k):
        sizes = [w.count(b) for b in range(n)]
        if column == 1 and max(sizes) > 1 or column == 2 and min(sizes) < 1:
            continue
        if row == 0:
            ways.add(w)
        elif row == 1:
            ways.add(tuple(sizes))
        elif row == 2:
            ways.add(min(tuple(q[b] for b in w) for q in permutations(range(n))))
        else:
            ways.add(tuple(sorted(sizes)))
    return len(ways)


CHEST = [[rule(row, column, 4, 3) for column in range(3)] for row in range(4)]
SHARES = [(j, S(4, j), factorial(3) // factorial(3 - j)) for j in (1, 2, 3)]  # blocks, partitions, names for each
HEAPS = {(4,): 3, (3, 1): 6, (2, 2): 3, (2, 1, 1): 3}

if __name__ == '__main__':
    assert CHEST == [[81, 0, 36], [15, 0, 3], [14, 0, 6], [4, 0, 1]]
    for k in range(1, 6):
        for n in range(1, 6):
            assert all(rule(r, c, k, n) == listed(r, c, k, n) for r in range(4) for c in range(3)), (k, n)
    # the half way
    assert 81 / 6 == 13.5 and SHARES == [(1, 1, 3), (2, 7, 6), (3, 6, 6)]
    assert [a * b for _, a, b in SHARES] == [3, 42, 36] and 3 + 42 + 36 == 81 and 1 + 7 + 6 == 14 and 36 // 6 == 6
    # buns that look alike
    seen = {}
    for w in combinations_with_replacement(range(3), 4):
        h = tuple(sorted((w.count(b) for b in set(w)), reverse=True))
        seen[h] = seen.get(h, 0) + 1
    assert seen == HEAPS and sum(HEAPS.values()) == 15 and 15 / 6 == 2.5
    # more boxes than balls
    assert [rule(2, 0, 4, n) for n in (1, 2, 3, 4, 5, 10)] == [1, 8, 14, 15, 15, 15] and [rule(3, 0, 4, n) for n in (1, 2, 3, 4, 5, 10)] == [1, 3, 4, 5, 5, 5]
    # the slips
    assert rule(2, 0, 6, 3) == 1 + 31 + 90 == 122 and rule(2, 2, 6, 3) == 90 and rule(3, 0, 6, 3) == 1 + 3 + 3 == 7 and rule(3, 2, 6, 3) == 3
    assert rule(1, 0, 6, 3) == comb(8, 2) == 28 and rule(0, 0, 6, 3) == 729 and 729 / 6 == 121.5
    # the questions
    assert rule(2, 0, 5, 2) == 16 == 1 + 15 == 2**5 // 2 and rule(3, 0, 7, 3) == 1 + 3 + 4 == 8 and rule(1, 2, 7, 3) == comb(6, 2) == 15
    print('D1 8.5: all sums are right')
