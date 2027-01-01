"""The sums of S3 2.3: twelve things in rows, and the last row that is full or not full."""


def row_lengths(n):
    """All lengths of a row with which n things leave no gap."""
    return [width for width in range(1, n + 1) if n % width == 0]


def rows(n, width):
    """How many things lie in each row, when the rows are filled one after the other."""
    return [min(width, n - start) for start in range(0, n, width)]


if __name__ == '__main__':
    assert rows(12, 5) == [5, 5, 2] and 3 * 5 - 12 == 3
    assert rows(12, 4) == [4, 4, 4] and 3 * 4 == 12
    assert rows(12, 6) == [6, 6] and 2 * 6 == 12
    # at home
    assert row_lengths(12) == [1, 2, 3, 4, 6, 12]
    assert row_lengths(7) == [1, 7] and row_lengths(10) == [1, 2, 5, 10]
    assert rows(7, 3) == [3, 3, 1]
    assert [rows(7, w)[-1] for w in (2, 3, 4, 5, 6)] == [1, 1, 3, 2, 1]
    assert rows(10, 4) == [4, 4, 2] and [4 - 1, 4 - 1, 2 + 2] == [3, 3, 4]    # the trick of Alice does not always help
    # Think about it
    assert rows(8, 4) == [4, 4]
    assert rows(18, 5) == [5, 5, 5, 3] and 4 * 5 - 18 == 2 and rows(18, 6) == [6, 6, 6]
    assert row_lengths(6) == [1, 2, 3, 6]
    assert row_lengths(11) == [1, 11] and [n for n in range(11, 20) if len(row_lengths(n)) == 2] == [11, 13, 17, 19]  # History
