"""Each number of S3 4.4."""

if __name__ == '__main__':
    customers, each = 8, 2
    assert customers * each == each * customers == 16 == 8 + 8 == sum([2] * 8)
    counted = [each * n for n in range(1, 6)]                                      # until the bell is silent
    assert counted == [2, 4, 6, 8, 10] and customers - len(counted) == 3
    wrong = [8, 8, 0, 0, 0, 0, 0, 0]
    assert sum(wrong) == 16 and wrong.count(0) == 6
    spare = 8 - each
    assert spare == 6 == 3 * each                                                  # one full basket helps three others, and there are two of them
    right = [wrong[0] - spare, wrong[1] - spare] + [each] * 3 + [each] * 3
    assert right == [2] * 8 and sum(right) == 16
    assert 9 * 2 == 2 * 9 == 9 + 9 == 18
    assert 10 * 4 == 4 * 10 == 40 and [10 * n for n in range(1, 5)] == [10, 20, 30, 40]
    assert 4 * 5 == 20 and 4 * 4 == 16 and 20 - 16 == 4 and 20 == 4 * 5            # benches
    assert 6 * 6 == 36 and 5 * 2 == 2 * 5 == 10
