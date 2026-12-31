"""The numbers of tale 3.1. Each count is done by listing."""
from itertools import combinations, product
from math import comb, factorial


def stair(n):
    """The steps 0 to n, made only by adding the two stones above."""
    rows = [[1]]
    while len(rows) <= n:
        a = [0] + rows[-1] + [0]
        rows.append([a[i] + a[i + 1] for i in range(len(a) - 1)])
    return rows


STAIR = stair(10)
WAYS = [w for w in product('LR', repeat=5) if w.count('R') == 2]
CREWS = [''.join(c) for c in combinations('ABCDE', 2)]


def way(crew, rowers='ABCDE'):
    """The way down that belongs to a crew: in the boat is a hop to the right."""
    return ''.join('R' if r in crew else 'L' for r in rowers)


if __name__ == '__main__':
    assert STAIR[5] == [1, 5, 10, 10, 5, 1] and STAIR[4] == [1, 4, 6, 4, 1]
    assert len(WAYS) == 10 == len(CREWS) == 4 + 6
    assert sorted(map(way, CREWS)) == sorted(''.join(w) for w in WAYS)
    assert way('BD') == 'LRLRL'
    assert [sum(r) for r in STAIR[:6]] == [1, 2, 4, 8, 16, 32]
    assert sum(w[-1] == 'R' for w in WAYS) == 4 and sum('E' in c for c in CREWS) == 4
    assert 10 * 9 * 8 * 7 == 5040 and 5040 // 24 == 210 == STAIR[10][4] == len(list(combinations(range(10), 4)))
    for n in range(11):
        assert sum(STAIR[n]) == 2 ** n
        for k in range(n + 1):
            assert STAIR[n][k] == comb(n, k) == factorial(n) // (factorial(k) * factorial(n - k)) == len(list(combinations(range(n), k)))
    for n in range(1, 11):
        assert comb(n, 2) + comb(n + 1, 2) == n * n
    assert 1 + 10 + 45 == 56 and comb(6, 2) == 15 and comb(6, 3) == 20
    assert 1 + 3 + 6 + 10 + 15 == 35 == comb(7, 3)
    print('ok')
