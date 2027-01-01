"""The numbers of S3 11.5."""


def tie(number, steps):
    """Go forwards: each step is ('times', n) or ('plus', n)."""
    way = [number]
    for name, n in steps:
        way.append(way[-1] * n if name == 'times' else way[-1] + n)
    return way


def untie(end, steps):
    """Go back: the last step first, and each step turned round."""
    way = [end]
    for name, n in reversed(steps):
        assert name == 'plus' or way[-1] % n == 0
        way.append(way[-1] // n if name == 'times' else way[-1] - n)
    return way


if __name__ == '__main__':
    label = [('times', 2), ('plus', 6)]
    assert untie(20, label) == [20, 14, 7] and tie(7, label) == [7, 14, 20] and tie(4, label) == [4, 8, 14]
    assert 20 // 2 - 6 == 4 and 20 // 2 == 7 + 3 and 7 - 4 == 6 // 2        # the three eggs that Oliver misses
    assert untie(24, label) == [24, 18, 9] and tie(9, label) == [9, 18, 24]
    for n in range(1, 11):
        assert untie(tie(n, label)[-1], label)[-1] == n
    assert untie(10, [('plus', 3)])[-1] == 7
    other = [('plus', 6), ('times', 2)]
    assert untie(20, other) == [20, 10, 4] and tie(4, other) == [4, 10, 20]
    assert untie(12, [('times', 2), ('plus', 2)])[-1] == 5
    assert 100 - 1 == 99
    for right, wrong in ((6, 8),):                    # a misread label fits itself
        mine = [('times', 2), ('plus', wrong)]
        assert tie(untie(20, mine)[-1], mine)[-1] == 20 and tie(untie(20, mine)[-1], label)[-1] != 20
