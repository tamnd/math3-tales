"""The numbers of tale 9.4: clocks with 7, 9 and 6 hours, the printer's bill, and what a clock can prove."""


def digits(n):
    return sum(int(c) for c in str(n))


SHEETS, PRICE = 2026, 38
RIGHT, FIRST, SECOND = 76988, 76998, 76898  # the true product, and the two bills of the printer

if __name__ == '__main__':
    assert 52 == 7 * 7 + 3 and 40 == 5 * 7 + 5 and 92 == 13 * 7 + 1 and (3 + 5) % 7 == 1
    assert [n for n in range(1, 60) if n % 7 == 3] == [3, 10, 17, 24, 31, 38, 45, 52, 59] and -1 % 7 == 6
    assert 52 * 27 == 1404 == 200 * 7 + 4 and 27 == 3 * 7 + 6 and 18 % 7 == 4 and 49 * 21 + 49 * 6 + 3 * 21 + 18 == 1404
    assert [49 * 21, 49 * 6, 3 * 21, 3 * 6] == [1029, 294, 63, 18] and all(x % 7 == 0 for x in (1029, 294, 63))
    assert SHEETS * PRICE == RIGHT and [digits(n) for n in (SHEETS, PRICE, RIGHT, FIRST, SECOND)] == [10, 11, 38, 39, 38]
    assert [n % 9 for n in (SHEETS, PRICE, RIGHT, FIRST, SECOND)] == [1, 2, 2, 3, 2]
    assert [n % 7 for n in (SHEETS, PRICE, RIGHT, FIRST, SECOND)] == [3, 3, 2, 5, 3] and 3 * 3 % 7 == 2
    assert 2026 == 289 * 7 + 3 and 38 == 5 * 7 + 3 and 76898 == 10985 * 7 + 3 and 2 * 999 + 2 + 2 * 9 + 2 + 6 == 2026
    for n in range(100000):  # a number and the sum of its digits stand at the same hour of nine
        assert n % 9 == digits(n) % 9
    for n in range(2, 30):  # remainders may be taken before one adds or multiplies, and equal remainders mean that n divides the difference
        for a in range(60):
            for b in range(60):
                assert (a + b) % n == (a % n + b % n) % n and a * b % n == (a % n) * (b % n) % n and ((a - b) % n == 0) == (a % n == b % n)
    assert 2 * 3 % 6 == 2 * 0 % 6 == 0 and 3 % 6 != 0
    assert all((2 * a - 2 * b) % 7 or (a - b) % 7 == 0 for a in range(7) for b in range(7))
    # think about it
    assert 7 ** 4 % 10 == 1 and 7 ** 100 % 10 == 1 and [7 ** k % 10 for k in range(1, 5)] == [7, 9, 3, 1]
    assert 4372 * 59 == 257948 and [n % 9 for n in (4372, 59, 257848)] == [7, 5, 7] and 35 % 9 == 8 and [digits(n) for n in (4372, 59, 257848)] == [16, 14, 34]
    assert 2 ** 10 == 1024 == 146 * 7 + 2 and 2 ** 3 % 7 == 1 and 10 % 7 == 3
    # Fibonacci's division
    assert 23 * 607 + 15 == 13976 and [n % 9 for n in (13976, 607, 23)] == [8, 4, 5]
    print('ok')
