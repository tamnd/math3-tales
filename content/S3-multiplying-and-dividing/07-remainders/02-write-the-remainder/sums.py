"""Each number of S3 7.2."""

if __name__ == '__main__':
    assert divmod(23, 6) == (3, 5) and 3 * 6 == 18 and 18 + 5 == 23
    assert [6 * n for n in (1, 2, 3)] == [6, 12, 18]
    assert divmod(24, 6) == (4, 0) and divmod(20, 6) == (3, 2)                     # at home
    assert divmod(17, 5) == (3, 2) and 3 * 5 + 2 == 17                             # question 1
    assert 4 * 6 + 3 == 27 and divmod(27, 6) == (4, 3)                             # question 2
    assert 2 * 6 + 11 == 23 and 11 >= 6                                            # question 3: the sum is right, and one more box can be filled
    # the clay tablets: 164571 men get 7 measures each, and 3 are left over. The second tablet says 164160 men
    store = 164571 * 7 + 3
    assert divmod(store, 7) == (164571, 3) and store == 2400 * 480
    assert 164571 - 164160 == 411
