"""Each number of the workshop of S3 Chapter 7."""
if __name__ == '__main__':
    assert [n % 6 for n in range(17, 25)] == [5, 0, 1, 2, 3, 4, 5, 0]                # the play on the table, 17 to 24
    # the game: the cards 10 to 30, a dice, and a track of 15 squares
    assert len(range(10, 31)) == 21 and max(n % d for n in range(10, 31) for d in range(1, 7)) == 5
    assert all(n % 1 == 0 for n in range(10, 31))
    assert [n % 5 for n in (17, 24, 26)] == [2, 4, 1]
    # the puzzles
    assert divmod(10, 3) == (3, 1)
    assert divmod(23, 5) == (4, 3)
    assert [n for n in (2, 6, 4, 0) if n >= 5] == [6] and 6 - 5 == 1
    assert 5 * 6 + 2 == 32 and divmod(32, 6) == (5, 2)
    assert divmod(17, 5) == (3, 2)
    assert divmod(22, 4) == (5, 2)
    assert [n % 3 for n in range(12, 18)] == [0, 1, 2, 0, 1, 2] and 20 % 3 == 2 and 30 % 3 == 0
    assert [n for n in range(1, 20) if n % 6 == 0 and n % 5 == 2] == [12]
