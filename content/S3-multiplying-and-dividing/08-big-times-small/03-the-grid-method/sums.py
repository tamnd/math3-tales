"""The numbers of tale S3 8.3: a tray of 6 rows with 17 eggs in a row, taken apart beside a column, and the tasks for the reader."""


def parts(rows, columns, cut):
    """The eggs on the two pieces, if one takes the tray apart to the right of the column cut."""
    return rows * cut, rows * (columns - cut)


if __name__ == '__main__':
    assert parts(6, 17, 10) == (60, 42) and 60 + 42 == 6 * 17 == 102
    assert 6 * 1 + 42 == 48 and 102 - 48 == 60 - 6 == 54       # Oliver's first slate
    assert all(sum(parts(6, 17, cut)) == 102 for cut in range(1, 17))
    assert parts(6, 17, 9) == (54, 48)
    assert parts(4, 16, 10) == (40, 24) and 4 * 16 == 64       # at home
    assert parts(3, 24, 20) == (60, 12) and 3 * 24 == 72 == 30 + 30 + 12
    print('sums of 8.3: fine')
