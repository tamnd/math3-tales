"""Each number of S3 4.1."""


def turned(tray):
    """A quarter turn to the right of a tray, which is a list of rows."""
    return [list(row) for row in zip(*tray[::-1], strict=True)]


if __name__ == '__main__':
    tray = [[(r, c) for c in range(7)] for r in range(3)]
    after = turned(tray)
    assert len(after) == 7 and {len(row) for row in after} == {3}                   # 7 rows of 3
    assert sorted(sum(tray, [])) == sorted(sum(after, [])) and len(sum(tray, [])) == 21     # no egg came, no egg went
    assert after[0][-1] == tray[0][0]                                              # the red dot: from the top left to the top right
    assert turned(turned(turned(after))) == tray                                   # four clicks are a full turn
    assert 3 * 7 == 7 * 3 == 21 and 7 + 7 + 7 == 21 and sum([3] * 7) == 21
    assert 3 * 4 == 4 * 3 == 12 and 5 * 8 == 8 * 5 == 40
    assert 7 - 3 == 4 and 3 - 7 < 0
