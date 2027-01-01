"""Each number of S3 4.2."""


def trays(nests):
    """All trays with so many nests, as (rows, columns). A tray and the same tray turned round are one tray."""
    return [(a, nests // a) for a in range(1, nests + 1) if nests % a == 0 and a <= nests // a]


if __name__ == '__main__':
    assert trays(18) == [(1, 18), (2, 9), (3, 6)]                                  # three trays and no fourth one
    assert 18 % 4 and 18 % 5                                                       # with 4 or 5 in a row some beans are left
    assert list(range(6, 19, 6)) == [6, 12, 18]                                    # three rows of six fill the shelf
    assert trays(7) == [(1, 7)] and all(7 % n for n in range(2, 7))
    assert trays(12) == [(1, 12), (2, 6), (3, 4)]
    assert 5 * 4 == 20 and 3 * 6 == 6 * 3 == 2 * 9 == 1 * 18 == 18
    assert 18 - 5 == 13                                                            # the nests that the cat leaves
