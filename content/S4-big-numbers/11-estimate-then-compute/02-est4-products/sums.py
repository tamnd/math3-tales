"""The numbers of S4 11.2: 28 rows with 43 chairs between a small and a big rug, and Oliver's sum one place too far to the left."""

ROWS, CHAIRS = 28, 43
SMALL, LARGE, NEAR = (20, 40), (30, 50), (30, 40)
TICKETS = 750
HOME = (32, 57)


def times(pair):
    return pair[0] * pair[1]


def tens(n):
    """The tens below and above n."""
    return n // 10 * 10, n // 10 * 10 + 10


if __name__ == '__main__':
    exact = ROWS * CHAIRS
    assert (times(SMALL), times(NEAR), exact, times(LARGE)) == (800, 1200, 1204, 1500)
    assert TICKETS < times(SMALL) < exact < times(LARGE) and exact - TICKETS == 454
    # English: 28 above, 43 below. Vietnamese: 43 above, 28 below.
    assert 28 * 3 == 84 and 28 * 40 == 1120 and 84 + 1120 == exact
    assert 43 * 8 == 344 and 43 * 20 == 860 and 344 + 860 == exact
    assert 840 + 11200 == 3440 + 8600 == 12040 == 10 * exact > times(LARGE)
    # the best rug: too long and too narrow
    assert (30 - 28) * 40 == 80 and 28 * (43 - 40) == 84 and 1200 - 80 + 84 == exact
    # at home
    assert times(HOME) == 1824 and tens(32) == (30, 40) and tens(57) == (50, 60) and 30 * 50 == 1500 and 40 * 60 == 2400 and 30 * 60 == 1800
    # the questions
    assert 19 * 62 == 1178 and 10 * 60 == 600 and 20 * 70 == 1400 and 20 * 60 == 1200
