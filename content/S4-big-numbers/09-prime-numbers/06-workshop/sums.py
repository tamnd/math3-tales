"""Each number of the workshop of S4 chapter 9."""
from itertools import permutations


def prime(n):
    return n > 1 and all(n % k for k in range(2, n))


def feed(size, moths):
    gone, meals = {1}, {}
    for m in moths:
        meals[m] = [n for n in range(2 * m, size + 1, m) if n not in gone]
        gone |= set(meals[m])
    return meals, [n for n in range(1, size + 1) if n not in gone]


def pairs(total):
    return [(a, total - a) for a in range(2, total // 2 + 1) if prime(a) and prime(total - a)]


if __name__ == '__main__':
    whole = [n for n in range(101) if prime(n)]
    assert len(whole) == 25 and all(feed(100, order)[1] == whole for order in permutations((2, 3, 5, 7)))
    assert whole == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]
    assert feed(100, (2, 3, 5, 7))[0][7] == [49, 77, 91] and len(feed(100, (7, 5, 3, 2))[0][7]) == 13 and len(feed(100, (2, 3, 5, 7))[0][5]) == 6
    assert [n for n in (57, 59, 87, 89) if prime(n)] == [59, 89] and 3 * 19 == 57 and 3 * 29 == 87 and 3 * 17 == 51 and 7 * 13 == 91
    assert 100 - 1 - 25 == 74 < 80                                                  # beans for the holes of one night
    assert 5 * 7 == 35 and 2 * 17 == 34 and [43 % k for k in (2, 3, 5)] == [1, 1, 3] and prime(43)
    assert 8 * 2 == 16                                                              # the most buttons that one player can need
    column = lambda n: (n - 1) % 6 + 1                                              # noqa: E731
    assert divmod(100, 6) == (16, 4) and {column(n) for n in range(4, 101, 2)} == {2, 4, 6} and {column(n) for n in range(6, 101, 3)} == {3, 6}
    white = feed(100, (2, 3))[1]
    assert {column(n) for n in white if n > 3} == {1, 5} and {column(n) for n in whole if n > 3} == {1, 5} and column(83) == 5 and prime(83)
    assert [n for n in white if not prime(n)] == [25, 35, 49, 55, 65, 77, 85, 91, 95]
    assert [n for n in (15, 17, 21, 23, 27, 29) if prime(n)] == [17, 23, 29] and 3 * 5 == 15 and 3 * 7 == 21 and 3 * 9 == 27
    assert [n for n in range(11, 92, 10) if not prime(n)] == [21, 51, 81, 91] and 9 * 9 == 81
    assert [n for n in range(20, 31) if prime(n)] == [23, 29] and 2 + 9 == 11 and 2 + 3 == 5
    assert 2 * 3 == 6 and 2 * 7 == 14 and 6 * 14 == 84
    assert [(n, n + 2) for n in range(2, 49) if prime(n) and prime(n + 2)] == [(3, 5), (5, 7), (11, 13), (17, 19), (29, 31), (41, 43)]
    assert prime(23) and [(r, 24 // r) for r in range(2, 5) if 24 % r == 0] == [(2, 12), (3, 8), (4, 6)]
    assert [(r, 22 // r) for r in range(2, 12) if 22 % r == 0] == [(2, 11), (11, 2)]
    assert pairs(10) == [(3, 7), (5, 5)] and pairs(16) == [(3, 13), (5, 11)] and pairs(20) == [(3, 17), (7, 13)] and all(pairs(n) for n in range(4, 2000, 2))
