"""Each number of S3 10.4."""

WRONG = [0, 2, 4, 10, 20]

if __name__ == '__main__':
    gaps = [b - a for a, b in zip(WRONG, WRONG[1:], strict=False)]
    assert gaps == [2, 2, 6, 10]                                  # equal on the board, and not equal in boxes
    steps = {n: WRONG.index(n) for n in (4, 10)}
    assert steps == {4: 2, 10: 3}
    one = 4 // steps[4]
    assert one == 2 and steps[10] * one == 6                      # two steps were four boxes, so three steps look like six
    assert 10 - 6 == 4                                            # a hat, a boot, a teapot and a flower pot
    assert 10 == 2 * 4 + 2 and 10 > 2 * 4                         # the real stack: Thursday fits in twice, and 2 boxes are left over
    right = list(range(0, 13, 2))
    assert right == [0, 2, 4, 6, 8, 10, 12] and right.index(4) == 2 and right.index(10) == 5 and max(right) > 10
    assert len(range(0, 15, 1)) - 1 == 14 and len(range(0, 15, 2)) - 1 == 7     # 14 eggs: 14 steps of one, 7 steps of two
    spoons, forks, cups = 8, 6, 5
    assert cups % 2 == 1 and cups // 2 == 2                       # the bar of the cups ends half way between 4 and 6
