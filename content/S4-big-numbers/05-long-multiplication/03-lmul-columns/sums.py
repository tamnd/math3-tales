"""Each number of S4 5.3."""


def lines(a, b):
    """The lines of a long multiplication: a times each digit of b, with the worth of this digit."""
    return [a * int(d) * 10 ** i for i, d in enumerate(reversed(str(b)))]


if __name__ == '__main__':
    assert lines(46, 25) == [230, 920] and sum(lines(46, 25)) == 1150 == 46 * 25
    assert 5 * 6 == 30 and 5 * 4 + 3 == 23 and 2 * 6 == 12 and 2 * 4 + 1 == 9      # digit by digit: 230 and 92
    assert 92 // 46 == 2 and 92 % 46 == 0 and 10 * 92 == 920 and 230 + 92 == 322
    assert lines(13, 34) == [52, 390] and sum(lines(13, 34)) == 442 and 3 * 13 == 39 and 30 // 3 == 10 and 52 + 39 == 91 and 442 - 91 == 351 == 9 * 39
    assert lines(63, 32) == [126, 1890] and sum(lines(63, 32)) == 2016 and 126 + 189 == 315
    assert 2027 - 1617 == 410
