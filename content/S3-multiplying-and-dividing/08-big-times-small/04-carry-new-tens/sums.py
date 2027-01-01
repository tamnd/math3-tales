"""The numbers of tale S3 8.4: the written way with the small digit, the wrong way of Oliver, and the tasks for the reader."""


def written(number, times):
    """Returns the small digit, the digit of the ones, and the product."""
    tens, ones = divmod(number, 10)
    new, left = divmod(times * ones, 10)
    return new, left, 10 * (times * tens + new) + left


if __name__ == '__main__':
    assert written(47, 3) == (2, 1, 141) and 3 * 7 == 21 and 3 * 4 + 2 == 14
    assert 10 * 3 * (4 + 2) + 1 == 181 and 181 - 141 == 40 and 3 * 2 == 6 == 2 + 4
    assert written(26, 3) == (1, 8, 78) and 3 * 6 == 18 and 3 * 2 + 1 == 7          # at home
    assert 10 * 3 * (2 + 1) + 8 == 98
    assert 10 * 12 + 1 == 121 == 141 - 20                      # the roof is forgotten
    assert written(25, 4) == (2, 0, 100) and 4 * 2 + 2 == 10
    assert written(43, 2) == (0, 6, 86)
    assert written(37, 7)[2] == 259 and 7 * 7 == 49 and 7 * 3 + 4 == 25
    for number in range(10, 100):
        for times in range(2, 10):
            assert written(number, times)[2] == number * times
    print('sums of 8.4: fine')
