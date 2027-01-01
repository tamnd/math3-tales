"""Each number of S4 1.1."""

WORTH = (1000, 100, 10, 1)


def value(*buttons):
    """What the buttons are worth in the glasses, the last glass at the right."""
    return sum(b * w for b, w in zip(buttons, WORTH[-len(buttons):], strict=True))


if __name__ == '__main__':
    stairs, floor, turn = 1000, 100, 10
    assert stairs == 10 * floor == 100 * turn and floor == 10 * turn                # ten hundreds are one thousand
    swept = 4 * stairs + 7
    assert swept == 4007 == value(4, 0, 0, 7) and len(str(swept)) == 4
    left = value(4, 7)
    assert left == 47 == int(str(swept).replace('0', '')) and [10 * n for n in range(1, 5)] == [10, 20, 30, 40]
    assert 40 // turn == 4                                                          # the fourth window
    assert swept - left == 3960
    assert swept + 1 == 4008 and [a != b for a, b in zip('4007', '4008', strict=True)] == [False, False, False, True]
    assert value(2, 3, 5, 4) == 2354 and value(3, 0, 4, 6) == 3046
    assert max(sum(map(int, str(n))) for n in (2354, 3046, 4007)) == 14             # the buttons at home are enough
    assert value(5, 0, 3, 0) == 5030 and value(5, 3) == 53
    assert sorted(value(*[int(i == n) for i in range(4)]) for n in range(4)) == [1, 10, 100, 1000]
    assert 4 * 1000 + 0 * 100 + 0 * 10 + 7 * 1 == 4007
