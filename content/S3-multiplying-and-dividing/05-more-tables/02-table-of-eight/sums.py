"""The numbers of S3 5.2: a curtain with seven rows is opened two times, and each time it shows double."""


def opened(rows, times, columns=2):
    """Count the pockets of the curtain after it was opened so many times."""
    for _ in range(times):
        columns += columns
    return sum(1 for _ in range(rows) for _ in range(columns))


if __name__ == '__main__':
    assert [opened(7, n) for n in range(3)] == [7 * 2, 7 * 4, 7 * 8] == [14, 28, 56]
    assert str(2 + 2) + str(8 + 8) == '416'                     # the note: the 2 of 28 is taken as two ones
    assert 416 > 4 * 100 and 56 < 100                           # Alice: not one big tray
    assert (20 + 20) + (8 + 8) == 40 + 16 == 5 * 10 + 6 == 56   # racks and loose eggs
    assert [opened(5, n) for n in range(3)] == [10, 20, 40]     # question 1
    assert [opened(6, n) for n in range(3)] == [12, 24, 48]     # question 2
    assert opened(7, 3) == 7 * 16 == 56 + 56 == 112             # question 3
    assert [opened(9, n) for n in range(3)] == [18, 36, 72]     # the help for the adult
    assert all(n * 8 == 2 * (2 * (n * 2)) for n in range(1, 11))
    assert [59 * 2 ** i for i in range(4)] == [59, 118, 236, 472] and 59 * (32 + 8 + 1) == 59 * 41 == 2419   # Ahmes
