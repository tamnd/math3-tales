"""The numbers of the workshop of Chapter 9: the second key of a small lock, rows of beans, the trick with 70, 21, 15, and the puzzles."""
from itertools import product
from math import factorial, gcd, lcm

N, SHUT = 55, 3
CASES = {1: (3, 3, 9), 3: (5, 3, 15), 4: (2, 2, 4), 7: (5, 11, 55), 17: (3, 11, 33), 27: (5, 11, 55), 40: (2, 2, 4)}
TRICK = {52: (1, 2, 3), 69: (0, 4, 6), 5: (2, 0, 5)}


def back(d, n=N):
    """The hours m from 0 to n - 1 which 3 turns for shutting and d turns for opening lead back to m."""
    return [m for m in range(n) if pow(pow(m, SHUT, n), d, n) == m]


def groups(n):
    """The sizes of the groups of rows with n beans in two colours, if one lays the first bean at the end again and again."""
    seen, sizes = set(), []
    for row in product('rw', repeat=n):
        group = {row[k:] + row[:k] for k in range(n)}
        if row not in seen:
            seen |= group
            sizes.append(len(group))
    return sorted(sizes)


def home(a, n):
    """The first number of turns by a after which the hand is at 1."""
    return next(k for k in range(1, n) if pow(a, k, n) == 1)


if __name__ == '__main__':
    # 1. the second key
    assert SHUT * 27 == 81 == 2 * 40 + 1 == 4 * 20 + 1 and SHUT * 7 == 21 and SHUT * 47 == 141 == 7 * 20 + 1
    assert [d for d in range(1, 48) if len(back(d)) == N] == [7, 27, 47]
    for d, (five, eleven, both) in CASES.items():
        assert (len(back(d, 5)), len(back(d, 11)), len(back(d))) == (five, eleven, both) and five * eleven == both
    assert max(len(back(d)) for d in range(1, 41) if d not in (7, 27)) == 33
    assert back(1) == [0, 1, 10, 11, 21, 34, 44, 45, 54] and back(3, 11) == back(1, 11) == [0, 1, 10] and back(17, 5) == [0, 1, 4]
    assert [pow(8, k, N) for k in range(1, 8)] == [8, 9, 17, 26, 43, 14, 2]
    assert (home(2, 5), home(2, 11), home(2, 61), home(2, 53)) == (4, 10, 60, 52) and lcm(4, 10) == 20
    assert lcm(60, 52) == 780 == 13 * 60 == 15 * 52 and 4 * 780 == 3120
    assert next(k for k in range(1, 20) if (780 * k + 1) % 17 == 0) == 9 and 9 * 780 + 1 == 7021 == 17 * 413
    assert all(pow(pow(m, 17, 3233), 413, 3233) == m for m in range(3233))
    # 2. rows of beans
    assert groups(4) == [1, 1, 2, 4, 4, 4] and groups(5) == [1, 1] + [5] * 6
    assert groups(6) == [1, 1, 2, 3, 3] + [6] * 9 and groups(7) == [1, 1] + [7] * 18
    # 3. the trick
    for m, (a, b, c) in TRICK.items():
        assert (m % 3, m % 5, m % 7) == (a, b, c) and (70 * a + 21 * b + 15 * c) % 105 == m
    assert [70 * a + 21 * b + 15 * c for a, b, c in TRICK.values()] == [157, 174, 215] and 140 + 84 + 90 == 314 == 2 * 105 + 104
    # puzzles
    assert 918082 % 11 == 0 and 2 - 8 + 0 - 8 + 1 - 9 == -22
    assert 3 ** 10 == 59049 and 49 ** 2 == 2401 and pow(3, 100, 100) == 1
    f = factorial(100)
    assert f % 10 ** 24 == 0 and f // 10 ** 24 % 10 and 100 // 5 + 100 // 25 == 24
    assert [k for k in range(1, 101) if sum(k % d == 0 for d in range(1, k + 1)) % 2] == [k * k for k in range(1, 11)]
    assert [p * p - 1 for p in (5, 7, 11, 13)] == [24, 48, 120, 168] and [k * k % 8 for k in (1, 3, 5, 7)] == [1] * 4
    assert all((p * p - 1) % 24 == 0 for p in range(5, 2000) if all(p % d for d in range(2, p)))
    assert all((n ** 5 - n) % 30 == 0 for n in range(30))
    assert [(x % 3, x % 4, x % 5) for x in (40, 45, 36)] == [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    assert 2 * 40 + 3 * 45 + 4 * 36 == 359 == 5 * 60 + 59 and [59 % k for k in (3, 4, 5)] == [2, 3, 4]
    assert 2 ** 17 == 131072 == 40 * 3233 + 1752 and 2790 * 1752 == 4888080 == 1511 * 3233 + 3017 and pow(130, 17, 3233) == 3017
    assert gcd(61, 53) == 1
    print('sums of the workshop: right')
