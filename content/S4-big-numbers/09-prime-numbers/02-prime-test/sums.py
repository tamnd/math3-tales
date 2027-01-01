"""Each number of S4 9.2."""


def prime(n):
    return n > 1 and all(n % k for k in range(2, n))


if __name__ == '__main__':
    assert all(prime(n) for n in (3, 5, 7, 29, 37)) and not any(prime(n) for n in (9, 51, 39, 45, 91))
    buttons = 1 + 3                                                                # his own one, and three from the tin
    assert buttons == 4 and buttons - 1 == 3 and 4 + 4 == 8 and 10 + 10 == 20
    assert 3 * 3 == 9 and 3 * 17 == 51 and 51 % 2 == 1 and 17 + 17 + 17 == 51
    assert [divmod(29, r) for r in (2, 3, 5)] == [(14, 1), (9, 2), (5, 4)] and 5 * 5 < 29 < 6 * 6 == 36
    assert [37 % r for r in (2, 3, 5)] == [1, 1, 2] and 39 == 3 * 13 and 45 == 3 * 15 == 5 * 9
    assert [91 % r for r in (2, 3, 5)] == [1, 1, 1] and 91 == 7 * 13 and 49 == 7 * 7
    for n in range(2, 49):  # the rule: three tries are enough from 2 to 48. A scarf that stands on its end, with one patch in a row, does not count
        assert prime(n) == all(n % r or n // r == 1 for r in (2, 3, 5))
    assert 7 * 4 == 4 * 7 == 28 and all(29 // r < 6 for r in range(6, 30))
    for n in range(2, 121):
        assert prime(n) == all(n % r or n == r for r in (2, 3, 5, 7))
    assert all(not prime(n) and n // 2 > 1 for n in range(4, 200, 2)) and prime(2)
    assert all(n % 2 == 0 for n in range(4, 400, 4)) and all(n % 2 == 0 for n in range(6, 600, 6))
    digits = int(136_279_841 * __import__('math').log10(2)) + 1
    assert digits == 41_024_320
