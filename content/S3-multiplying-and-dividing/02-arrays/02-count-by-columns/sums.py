"""The sums of S3 2.2: one market tray, counted by rows and by columns, and the egg in the corner."""

if __name__ == '__main__':
    rows, columns = 4, 6
    eggs = {(r, c) for r in range(1, rows + 1) for c in range(1, columns + 1)}
    assert len(eggs) == rows * columns == columns * rows == 24
    assert [6 * n for n in range(1, 5)] == [6, 12, 18, 24]
    assert [4 * n for n in range(1, 7)] == [4, 8, 12, 16, 20, 24]
    red, blue = {e for e in eggs if e[0] == 1}, {e for e in eggs if e[1] == 1}
    assert len(red) + len(blue) == 10 and len(red & blue) == 1 and len(red | blue) == 9
    assert len(eggs - red - blue) == 15 and 9 + 15 == 24
    # at home: an egg box for 6 and one for 10
    assert 2 * 3 == 3 * 2 == 6 and 3 + 2 - 1 == 4
    assert 2 * 5 == 5 * 2 == 10 and 5 + 2 - 1 == 6
    # Think about it
    assert 2 * 10 == 10 + 10 == 20
    assert 5 + 3 - 1 == 7 and 3 * 5 == 15
    assert rows * columns + columns * rows == 48 == 2 * 24
