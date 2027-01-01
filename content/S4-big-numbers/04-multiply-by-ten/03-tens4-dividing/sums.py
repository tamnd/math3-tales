"""4.3 Oliver and the Eraser: each number of the tale."""

KINDS = (1000, 100, 10, 1)                                   # a crate, a tin, a roll, a single
ALL, BOATS = 4050, 10
OLIVER = 45                                                  # 4050 without its two zeros


def pieces(n):
    assert 0 <= n < 10000
    return tuple(n // k % 10 for k in KINDS)


def smaller(things, times=1):
    """Each piece becomes the next smaller one. A single cannot, so there may be none."""
    for _ in range(times):
        assert things[-1] == 0
        things = (0, *things[:-1])
    return things


def worth(things):
    return sum(k * n for k, n in zip(KINDS, things, strict=True))


RIGHT = ALL // BOATS
LEFT = ALL - BOATS * OLIVER

if __name__ == '__main__':
    assert int(str(ALL).replace('0', '')) == OLIVER and pieces(OLIVER) == (0, 0, 4, 5) and 30 // 10 == 3
    assert pieces(ALL) == (4, 0, 5, 0) and smaller(pieces(ALL)) == (0, 4, 0, 5) and worth((0, 4, 0, 5)) == RIGHT == 405
    assert BOATS * RIGHT == ALL and LEFT == 3600 and pieces(LEFT) == (3, 6, 0, 0)
    # Oliver's packing by hand: 40 rolls are four tins of one crate, and 50 singles are the five rolls
    assert BOATS * 4 == 4 * 10 and BOATS * 5 == 5 * 10 and 10 - 4 == 6
    assert RIGHT - OLIVER == 360 and 360 * BOATS == LEFT
    assert 4000 // 100 == 40 == worth(smaller((4, 0, 0, 0), 2)) and 4000 % 100 == 0
    for n in range(0, 10000, 10):
        assert worth(smaller(pieces(n))) * 10 == n
    for n in range(0, 10000, 100):
        assert worth(smaller(pieces(n), 2)) * 100 == n
    # Now you
    assert 230 // 10 == 23 and 1020 // 10 == 102 and 1300 // 100 == 13
    for n, k in ((230, 1), (1020, 1), (1300, 2)):
        assert worth(smaller(pieces(n), k)) * 10 ** k == n
    # The mathematical secret, Think about it, For the grown-up
    assert 4000 // 1000 == 4 and 720 // 10 == 72 and pieces(720) == (0, 7, 2, 0)
    assert 500 // 10 == 50 and 10 * 5 == 50 and smaller((4, 0, 0, 0), 3) == (0, 0, 0, 4)
    assert divmod(405, 10) == (40, 5)
    print('4.3 holds')
