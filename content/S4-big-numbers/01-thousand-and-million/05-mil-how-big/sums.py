"""Each number of S4 1.5."""


def span(seconds):
    """Days, hours, minutes and seconds."""
    return seconds // 86400, seconds % 86400 // 3600, seconds % 3600 // 60, seconds % 60


if __name__ == '__main__':
    assert span(100) == (0, 0, 1, 40) and span(1000) == (0, 0, 16, 40) and 16 * 60 == 960 and 960 + 40 == 1000
    assert span(10000) == (0, 2, 46, 40) and span(100000) == (1, 3, 46, 40) and span(1000000) == (11, 13, 46, 40)
    one = 13 * 3600                                                                 # one o'clock in the afternoon
    assert span(one + 10000) == (0, 15, 46, 40) and span(one + 100000) == (1, 16, 46, 40)          # before tea; tomorrow, a quarter to five
    assert 3 * 3600 == 10800 == 3600 + 3600 + 3600                                  # from one to four
    assert 1000000 // 1000 == 1000 and 1000 - 1 == 999
    assert 12 * 86400 > 1000000 > 11 * 86400 and 86400 / 2 < 1000000 - 11 * 86400 < 86400 * .6     # eleven whole days, and a little more than half a day
    assert 86400 < 100000 and 3 * 3600 < 100000 - 86400 < 4 * 3600
    assert 365 * 24 < 366 * 24 < 10000 and 9 * 10000 == 90000 and 1000000 / 10000 == 100
    assert 5 * 20 == 4 * 25 == 100 and 20 * (200 * 250) == 1000000 == 1000 * 1000 and 10 * 100 == 1000
    assert 200 - 151 + 1 == 50
    assert abs(1000000 / 89 - 11200) < 60                                          # Jeremy Harper
    assert 2 * 86400 > 100000                                                       # a weekend
