"""Each number of tale S4 8.4."""


def pairs(n):
    return n % 10 in (0, 2, 4, 6, 8)


def fives(n):
    return n % 10 in (0, 5)


if __name__ == '__main__':
    assert all(pairs(n) == (n % 2 == 0) and fives(n) == (n % 5 == 0) and (n % 10 == 0) == (pairs(n) and fives(n)) for n in range(1, 20000))
    assert 3475 == 5 * 695 == 2 * 1737 + 1 == 347 * 10 + 5
    assert 10 == 5 * 2 == 2 * 5 == 3 * 3 + 1 and 8 == 4 * 2 == 5 + 3 and 5 == 2 * 2 + 1
    assert 20768 == 2 * 10384 and 20768 % 5 == 3
    assert 13 == 4 * 3 + 1 and 26 % 3 and 21 % 3 == 0 and 21 % 10 == 1
    cards = (746, 315, 680, 1203, 5552, 9085)
    assert [n for n in cards if pairs(n)] == [746, 680, 5552] and [n for n in cards if fives(n)] == [315, 680, 9085]
    assert 4390 % 2 == 4390 % 5 == 0
    assert 147 == 3 * 49 and 1 + 4 + 7 == 12 == 4 * 3 and 100 == 33 * 3 + 1 and 40 == 13 * 3 + 1
    assert 1719 == 9 * 191 and 1 + 7 + 1 + 9 == 18 == 2 * 9
