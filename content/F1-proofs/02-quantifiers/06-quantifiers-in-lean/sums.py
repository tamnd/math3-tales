"""The parcel with 7, the mill that answers -x, and the number 1 - y that beats every y: F1 tale 2.6."""

ORDERS = (5, 0, -3)                                        # what the clerk throws into the mill
TRIES = (0, 7, -5)                                         # what Oliver puts into the parcel


def answer(x):
    return -x


def beats(y):
    return 1 - y


if __name__ == '__main__':
    assert 7 * 7 == 49 and 8 * 8 == 64 and (-7) * (-7) == 49
    assert [answer(x) for x in ORDERS] == [-5, 0, 3] and all(x + answer(x) == 0 for x in range(-200, 201))
    assert [beats(y) for y in TRIES] == [1, -6, 6] and all(beats(y) + y == 1 for y in range(-200, 201))
    # with the parcel closed first, one x at most is served by each y
    assert all(sum(x + y == 0 for x in range(-50, 51)) == 1 for y in range(-50, 51))
    # the questions: a larger number, a number that is at most as large as all natural numbers, and n + n = 8
    assert all(x + 1 > x for x in range(-200, 201)) and all(0 <= m for m in range(200)) and 4 + 4 == 8
    assert [n for n in range(50) if n + n == 8] == [4]
    print('ok')
