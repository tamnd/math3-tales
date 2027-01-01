"""The numbers of tale S3 8.5: between which two numbers a product lies, and the tasks for the reader."""


def between(times, number):
    """The products with the full ten below the number and the full ten above it. The number itself is no full ten."""
    assert number % 10
    low = number // 10 * 10
    return times * low, times * (low + 10)


def side_by_side(times, number):
    """The mistake of Alice: both parts stand beside each other, and nothing is carried."""
    return int(f'{times * (number // 10)}{times * (number % 10)}')


if __name__ == '__main__':
    assert between(3, 28) == (60, 90) and 3 * 28 == 84 and side_by_side(3, 28) == 624
    assert 3 * 8 == 24 and 3 * 2 + 2 == 8
    assert 50 < 84 < 100 and 90 - 84 == 6 and 84 - 60 == 24
    assert between(4, 37) == (120, 160) and 4 * 37 == 148      # at home
    assert [n for n in (95, 148, 171, 128) if 120 < n < 160] == [148, 128]
    assert between(6, 52) == (300, 360) and 6 * 52 == 312 and side_by_side(6, 52) == 3012
    assert 5 * 40 == 200
    for number in range(11, 100):
        for times in range(2, 10):
            if number % 10:
                low, high = between(times, number)
                assert low < times * number < high
    print('sums of 8.5: fine')
