"""Each number of S4 5.1."""


def by_hand(number, times):
    """Multiply digit by digit. Returns the digits that stay and what goes under the cap, from the ones on."""
    stay, cap, waits = [], [], 0
    for digit in reversed(str(number)):
        value = int(digit) * times + waits
        waits, left = divmod(value, 10)
        stay.append(left)
        cap.append(waits)
    return stay, cap


if __name__ == '__main__':
    assert by_hand(246, 3) == ([8, 3, 7], [1, 1, 0]) and 3 * 246 == 738
    assert 3 * 6 == 18 and 3 * 4 == 12 and 12 + 1 == 13 and 3 * 2 == 6 and 6 + 1 == 7
    assert 600 + 20 + 8 == 628 and 628 + 100 + 10 == 738                           # without the cap, and what was under it
    assert 3 * (4 + 1) == 15                                                       # the stick counted in each box: two sticks too many
    assert by_hand(307, 4) == ([8, 2, 2], [2, 0, 1]) and 4 * 307 == 1228 and 4 * 7 == 28 == 4 * 7 and 4 * 3 == 12
    assert by_hand(132, 3) == ([6, 9, 3], [0, 0, 0]) and 3 * 132 == 396            # question 1: nothing under the cap
    assert by_hand(125, 4) == ([0, 0, 5], [2, 1, 0]) and 4 * 125 == 500            # question 3
    assert by_hand(999, 9)[1] == [8, 8, 8] and 9 * 9 + 8 == 89                     # a cap never gets more than 8 things
