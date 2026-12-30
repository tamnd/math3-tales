"""The sums of T1 1.4: days read from two, three or four small dials."""
from math import gcd, prod

BELLS = (3, 4, 5, 7)


def days(m, n):
    """grid[a][b] is the list of the days below lcm(m, n) with place a at m and place b at n."""
    size = m * n // gcd(m, n)
    grid = [[[] for _ in range(n)] for _ in range(m)]
    for d in range(size):
        grid[d % m][d % n].append(d)
    return grid


def helper(k, dials):
    """The day that shows 1 on dial number k and 0 on all other dials."""
    size = prod(dials)
    found = [d for d in range(size) if all(d % n == (1 if i == k else 0) for i, n in enumerate(dials))]
    assert len(found) == 1
    return found[0]


HELP = [helper(k, BELLS) for k in range(4)]
UNITS15 = [x for x in range(15) if gcd(x, 15) == 1]
ROOTS15 = [x for x in range(15) if x * x % 15 == 1]


def phi(n):
    return sum(gcd(a, n) == 1 for a in range(n))


if __name__ == '__main__':
    g = days(3, 4)
    assert all(len(c) == 1 for row in g for c in row) and g[2][3] == [11]
    assert [d for d in range(12) if d % 3 == 2] == [2, 5, 8, 11] and [d for d in range(12) if d % 4 == 3] == [3, 7, 11]
    assert helper(0, (3, 4)) == 4 and helper(1, (3, 4)) == 9 and 2 * 4 + 3 * 9 == 35 == 2 * 12 + 11
    h = days(4, 6)
    assert sum(len(c) for row in h for c in row) == 12 and all(bool(h[a][b]) == ((a - b) % 2 == 0) for a in range(4) for b in range(6))
    assert h[1][2] == [] and h[3][5] == [11]
    assert prod(BELLS) == 420 and HELP == [280, 105, 336, 120] and sum(HELP) == 841
    assert 2 * 280 + 105 + 6 * 120 == 1385 == 3 * 420 + 125 and [125 % n for n in BELLS] == [2, 1, 0, 6]
    assert 4 * 5 * 7 == 140 and 140 % 3 == 2 and 280 % 3 == 1
    assert 105 % 4 == 1 and (84 % 5, 4 * 84, 336 % 5) == (4, 336, 1) and (60 % 7, 2 * 60, 120 % 7) == (4, 120, 1)
    assert 1 % 3 == 4 % 3 and 1 % 3 != 5 % 3
    assert ROOTS15 == [1, 4, 11, 14] and len(UNITS15) == 8 == phi(3) * phi(5)
    assert [(x % 3, x % 5) for x in ROOTS15] == [(1, 1), (1, 4), (2, 1), (2, 4)]
    assert all(phi(m * n) == phi(m) * phi(n) for m in range(1, 25) for n in range(1, 25) if gcd(m, n) == 1)
    assert phi(100) == phi(4) * phi(25) == 40 and phi(8) == 4 and phi(2) * phi(4) == 2
    # 7 * 8 on the dials of 3 and 4
    assert (7 % 3, 7 % 4, 8 % 3, 8 % 4) == (1, 3, 2, 0) and 56 % 12 == 8 == g[2][0][0]
    # the questions
    assert [d for d in range(20) if d % 4 == 3 and d % 5 == 2] == [7] and helper(0, (4, 5)) == 5 and helper(1, (4, 5)) == 16
    assert 3 * 5 + 2 * 16 == 47
    assert [d for d in range(60) if d % 6 == 1 and d % 10 == 3] == [13, 43] and not [d for d in range(60) if d % 6 == 1 and d % 10 == 4]
    assert [x for x in range(21) if x * x % 21 == 1] == [1, 8, 13, 20]
    print('ok')
