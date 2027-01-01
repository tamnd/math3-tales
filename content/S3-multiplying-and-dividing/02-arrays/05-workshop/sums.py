"""The sums of the workshop of S3 Chapter 2: the table of the play, the trays of the lab and the answers of the puzzles."""

LONE = (2, 3, 5, 7, 11, 13, 17, 19, 23)                                  # only rows of one egg, and one long row
TABLE = {4: (1, 2, 4), 6: (1, 2, 3, 6), 8: (1, 2, 4, 8), 9: (1, 3, 9), 10: (1, 2, 5, 10), 12: (1, 2, 3, 4, 6, 12), 14: (1, 2, 7, 14), 15: (1, 3, 5, 15),
         16: (1, 2, 4, 8, 16), 18: (1, 2, 3, 6, 9, 18), 20: (1, 2, 4, 5, 10, 20), 21: (1, 3, 7, 21), 22: (1, 2, 11, 22), 24: (1, 2, 3, 4, 6, 8, 12, 24)}


def lay(eggs, in_row):
    """The number of rows, and the empty nests in the last row."""
    rows = -(-eggs // in_row)
    return rows, rows * in_row - eggs


def no_gap(eggs):
    return tuple(k for k in range(1, eggs + 1) if lay(eggs, k)[1] == 0)


if __name__ == '__main__':
    assert 2 * 6 == 3 * 4 == 12                                          # the tray that came back, and the other one
    # the play
    assert sorted([*LONE, *TABLE]) == list(range(2, 25))
    assert all(no_gap(n) == (1, n) for n in LONE) and all(no_gap(n) == rows for n, rows in TABLE.items())
    assert lay(10, 4) == (3, 2)
    assert [n for n in range(2, 25) if len(no_gap(n)) == 8] == [24] and max(len(no_gap(n)) for n in range(2, 24)) == 6
    # the game: at most five rows of five; in the picture one bean is missing in each row
    assert 5 * 5 == 25 and 2 * 5 - 2 * 4 == 2
    # the tray of card: 30 cm by 12 cm, squares of 6 cm, seven stickers of ten
    assert (30 // 6, 12 // 6) == (5, 2) and 2 * 5 - 7 == 3
    # puzzles
    trays = {'A': 2 * 4, 'B': 3 * 5, 'C': 3 * 4}
    assert trays == {'A': 8, 'B': 15, 'C': 12}
    assert 4 * 5 - 3 == 17
    assert 4 * 6 == 24
    assert (2 + 1) * (5 + 1) == 18                                       # two marks at the side, five marks at the top
    assert lay(9, 4) == (3, 3) and no_gap(9) == (1, 3, 9)
    assert (1 + 1 + 2) * (2 + 1 + 1) == 16
    assert 3 * 4 == 12                                                   # the poem
