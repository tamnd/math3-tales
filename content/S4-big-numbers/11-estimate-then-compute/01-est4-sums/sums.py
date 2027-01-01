"""The numbers of S4 11.1: visitors of two days, rounded to thousands and to hundreds, and the exact sum."""

DAYS = (3874, 2217)
ASKED = 6000
RECEIPT = (38, 21, 47, 12)


def nearest(n, step):
    """n rounded to the nearest multiple of step; a half goes up."""
    return (n + step // 2) // step * step


if __name__ == '__main__':
    thousands, hundreds = [nearest(d, 1000) for d in DAYS], [nearest(d, 100) for d in DAYS]
    assert thousands == [4000, 2000] and sum(thousands) == ASKED
    assert hundreds == [3900, 2200] and sum(hundreds) == 6100
    assert thousands[0] - DAYS[0] == 126 and DAYS[1] - thousands[1] == 217          # one went up, one went down
    assert hundreds[0] - DAYS[0] == 26 < 50 and DAYS[1] - hundreds[1] == 17         # 6100 is too large by less than fifty
    assert sum(DAYS) == 6091 > ASKED
    # the questions
    assert 126 + 217 == 343 and 217 - 126 == 91 == sum(DAYS) - ASKED
    assert [nearest(d, 1000) for d in (2684, 3198)] == [3000, 3000] and [nearest(d, 100) for d in (2684, 3198)] == [2700, 3200]
    assert 2684 + 3198 == 5882 < 2700 + 3200 == 5900 < 6000
    # the receipt
    assert [nearest(p, 10) for p in RECEIPT] == [40, 20, 50, 10] and sum(nearest(p, 10) for p in RECEIPT) == 120 and sum(RECEIPT) == 118
