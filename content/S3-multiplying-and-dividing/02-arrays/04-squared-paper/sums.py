"""The sums of S3 2.4: a drawing on squared paper has one line more than it has squares, across and down."""


def drawing(rows, columns):
    """The squares, and the numbers of lines across and of lines down."""
    return rows * columns, rows + 1, columns + 1


if __name__ == '__main__':
    assert drawing(2, 4) == (8, 3, 5)                                    # what Oliver drew, when he counted 3 lines and 5 lines
    assert 3 * 5 - 2 * 4 == 7                                            # eggs with no nest
    assert drawing(3, 5) == (15, 4, 6)
    # at home: the picture, where somebody laid a bean for each line down, and the first drawing
    assert drawing(2, 4)[2] == 5 and 2 * 5 - 2 * 4 == 2
    assert drawing(2, 3) == (6, 3, 4)
    # Think about it
    assert drawing(2, 6) == (12, 3, 7)
    assert drawing(2, 2)[0] == 4 and drawing(2, 2)[1:] == (3, 3)
    assert drawing(1, 1) == (1, 2, 2)
    # History: a Go board of 19 lines and 19 lines has 18 squares in a row
    assert drawing(18, 18)[1:] == (19, 19)
