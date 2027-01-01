"""Each number of S4 9.3: what each moth finds, what stays, and the tasks."""


def prime(n):
    return n > 1 and all(n % k for k in range(2, n))


def feed(size, moths):
    """New holes of each moth, in this order."""
    gone, meals = {1}, {}
    for m in moths:
        assert m not in gone
        meals[m] = [n for n in range(2 * m, size + 1, m) if n not in gone]
        gone |= set(meals[m])
    return meals, [n for n in range(1, size + 1) if n not in gone]


if __name__ == '__main__':
    meals, left = feed(100, (2, 3, 5, 7))
    assert [len(meals[m]) for m in (2, 3, 5, 7)] == [49, 16, 6, 3] and meals[7] == [49, 77, 91]
    assert left == [n for n in range(101) if prime(n)] and len(left) == 25 and left[:6] == [2, 3, 5, 7, 11, 13]
    assert meals[2][:4] == [4, 6, 8, 10] and meals[2][-1] == 100 and meals[3][:2] == [9, 15] and 6 in meals[2] and 12 in meals[2]
    gone2 = set(meals[2])
    assert [n in gone2 for n in range(6, 100, 3)] == [k % 2 == 0 for k in range(len(range(6, 100, 3)))]     # hole, supper, hole, supper
    assert set(range(8, 101, 4)) <= gone2 and set(range(5, 101, 5)) & (gone2 | set(meals[3])) >= {10, 15, 20}
    before = gone2 | set(meals[3]) | set(meals[5])
    assert {14, 21, 28, 35, 42} <= before and 14 in meals[2] and 21 in meals[3] and 7 * 7 == 49
    assert {11 * k for k in range(2, 10)} <= before | set(meals[7]) and 11 * 10 == 110 > 100 and 11 * 11 == 121
    assert meals[5] == [25, 35, 55, 65, 85, 95] and {10, 15, 20} <= gone2 | set(meals[3])
    assert 5 * 3 == 15 and not any(13 % m == 0 for m in range(2, 13))
    small, fifty = feed(50, (2, 3, 5, 7))
    assert fifty == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47] and len(fifty) == 15 and small[7] == [49]
    assert 27 in meals[3] and (27 - 3) // 3 == 8 and [m for m in (2, 3, 5, 7) if 60 % m == 0] == [2, 3, 5] and 56 % 7 == 63 % 7 == 0
    big = feed(200, (2, 3, 5, 7))[1]
    assert [n for n in big if not prime(n)][:3] == [121, 143, 169] and 13 * 13 == 169
    assert all(prime(n) for n in feed(200, (2, 3, 5, 7, 11, 13))[1]) and feed(200, (2, 3, 5, 7, 11, 13))[0][13] == [169]
    assert all(prime(n) for n in feed(31, (2, 3, 5))[1])
    for n in range(4, 101):
        assert prime(n) or any(n % k == 0 for k in range(2, 11) if k < n)
