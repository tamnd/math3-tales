"""The sums of S3 9.3: 5 rows of 8 squares, and a cat on the middle."""

if __name__ == '__main__':
    rows, in_a_row = 5, 8
    assert rows * in_a_row == 40
    assert [in_a_row * n for n in range(1, 6)] == [8, 16, 24, 32, 40]
    hidden = (rows - 2) * (in_a_row - 2)
    assert hidden == 3 * 6 == 18 and 40 - hidden == 22              # what Oliver sees
    assert 2 * in_a_row + 2 * rows == 26 and 26 - 4 == 22           # Think about it 2: the corners are counted twice
    assert 6 * 9 == 54                                              # Now you
    assert 6 * 7 == 42                                              # Think about it 1
