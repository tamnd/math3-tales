"""Each number of S4 5.4."""


def lines(a, b):
    return [a * int(d) * 10 ** i for i, d in enumerate(reversed(str(b)))]


if __name__ == '__main__':
    assert lines(305, 42) == [610, 12200] and sum(lines(305, 42)) == 12810 == 305 * 42
    assert 35 * 42 == 1470 and 305 - 35 == 270 and 300 - 30 == 270
    assert 350 - 35 == 315 and 50 - 5 == 45 and 270 + 45 == 315                    # question 1
    assert [300 * 40, 0 * 40, 5 * 40, 300 * 2, 0 * 2, 5 * 2] == [12000, 0, 200, 600, 0, 10] and 12000 + 200 + 600 + 10 == 12810
    assert 2 * 5 == 10 and 2 * 0 + 1 == 1 and 2 * 3 == 6                           # the 1 in 610 comes from the cap
    assert 4 * 5 == 20 and 4 * 0 + 2 == 2 and 4 * 3 == 12                          # 1220
    assert 204 * 3 == 612 and 24 * 3 == 72 and [3 * 2, 3 * 0, 3 * 4] == [6, 0, 12]
    assert 240 * 3 == 720 and 3 * 4 == 12 and 3 * 2 + 1 == 7
    assert int('0305') == 305
