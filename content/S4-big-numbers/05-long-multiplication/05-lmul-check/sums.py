"""Each number of S4 5.5."""


def lines(a, b):
    return [a * int(d) * 10 ** i for i, d in enumerate(reversed(str(b)))]


if __name__ == '__main__':
    assert lines(37, 24) == [148, 740] and lines(24, 37) == [168, 720] and 148 + 740 == 168 + 720 == 888 == 37 * 24
    assert 4 * 7 == 28 and 4 * 3 + 1 == 13 and 4 * 3 + 2 == 14 and 138 + 740 == 878  # one stick carried instead of two
    assert 30 * 20 == 600 and 40 * 30 == 1200 and 600 < 878 < 1200 and 600 < 888 < 1200
    assert 27 + 120 + 740 == 887 == 27 + 140 + 720 and 147 + 740 == 887 == 167 + 720  # 4 x 7 = 27 learned wrongly: the same from both doors
    assert [600 < n < 1200 for n in (88, 898, 8880)] == [False, True, False]       # question 1
    assert lines(18, 23) == [54, 360] and lines(23, 18) == [184, 230] and 54 + 360 == 184 + 230 == 414 == 18 * 23
    assert 20 * 20 == 400 and 10 * 20 == 200 and 20 * 30 == 600
    assert 36 * 24 == 864 and 600 < 801 < 1200 and 600 < 1111 < 1200              # question 2, and Oliver's examples
    assert 400 + 100 + 100 + 25 == 25 * 25 == 625                                  # question 3
