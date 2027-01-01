"""Each number of S4 3.2."""


def near(n, place):
    return (n + place // 2) // place * place


if __name__ == '__main__':
    assert 6500 - 6499 == 1 and near(6499, 1000) == 6000 and near(6500, 1000) == 7000
    assert (6499 - 6000, 7000 - 6499) == (499, 501) and 6500 - 6000 == 7000 - 6500 == 500
    assert divmod(499, 100) == (4, 99) and divmod(500, 100) == (5, 0)
    assert near(24873, 1000) == 25000 and near(24399, 1000) == 24000
    assert near(3608, 1000) == 4000 and near(3499, 1000) == 3000
    for a in (499, 1499, 2499):
        assert near(a + 1, 1000) - near(a, 1000) == 1000
    for n in range(20000):                                                 # the rule of the next digit
        assert near(n, 1000) == (n // 1000 + (n // 100 % 10 >= 5)) * 1000
