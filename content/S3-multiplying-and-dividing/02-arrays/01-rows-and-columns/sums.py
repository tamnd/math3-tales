"""The sums of S3 2.1: fifteen pegs in 3 rows of 5."""

if __name__ == '__main__':
    rows, in_a_row = 3, 5
    pegs = [(row, place) for row in range(1, rows + 1) for place in range(1, in_a_row + 1)]
    assert len(pegs) == rows * in_a_row == 5 + 5 + 5 == 15
    assert [in_a_row * n for n in (1, 2, 3)] == [5, 10, 15]             # the finger goes over one row after the other
    assert all(len([p for p in pegs if p[0] == row]) == 5 for row in range(1, 4))
    assert all(len([p for p in pegs if p[1] == place]) == 3 for place in range(1, 6))
    assert rows + in_a_row == 8 and len(pegs) - 8 == 7                   # what Oliver takes, and what stays
    left = pegs[8:]
    assert len([p for p in left if p[0] == 2]) == 2 and len([p for p in left if p[0] == 3]) == 5
    # Think about it
    assert 2 * 4 == 8 and 4 + 2 == 6                                     # 1: 2 rows of 4 buttons
    assert 15 == 1 * 15                                                  # 3: the fence is one row
