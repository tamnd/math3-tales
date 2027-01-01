"""The numbers of S4 11.4: seven columns of 608 letters, a key that sticks, and two questions to an answer."""

LETTERS, COLUMNS, ASKED, PRINTED = 608, 7, 68, 4265
CARDS = [(412, 3, 1236), (590, 4, 236), (305, 6, 1835)]


def last(a, b):
    """The last digit of a product needs only the last digits."""
    return a % 10 * (b % 10) % 10


if __name__ == '__main__':
    right = LETTERS * COLUMNS
    assert right == 4256 and ASKED * COLUMNS == 476 < LETTERS and 600 * COLUMNS == 4200 and 8 * COLUMNS == 56
    assert sorted(str(right)) == sorted(str(PRINTED)) and PRINTED - 4200 < 100 and last(LETTERS, COLUMNS) == 6 != PRINTED % 10
    # the three cards
    assert [a * b for a, b, c in CARDS] == [1236, 2360, 1830]
    assert [round(a, -2) * b for a, b, c in CARDS] == [1200, 2400, 1800]
    assert [last(a, b) for a, b, c in CARDS] == [6, 0, 0] and 59 * 4 == 236
    # the questions
    assert 34 * 6 == 204 and 300 * 6 == 1800 and 304 * 6 == 1824
    assert (213 * 4, 527 * 3, 45 * 16) == (852, 1581, 720) and (last(213, 4), last(527, 3), last(45, 16)) == (2, 1, 0)
    assert 4356 % 10 == 6 and 4356 - 4200 == 156 and 4356 - right == 100
    # the last digit of a * b depends on the last digits only
    assert all(a * b % 10 == last(a, b) for a in range(200) for b in range(200))
