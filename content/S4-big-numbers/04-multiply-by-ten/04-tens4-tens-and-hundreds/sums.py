"""4.4 Thirty Sailors at the Counter: each number of the tale."""

ROLL, TIN, CRATE = 10, 100, 1000
SAILORS, TINS = 30, 4
ROWERS, ROLLS = 50, 4

ROWS = SAILORS // 10
CRATES = ROWS * TINS                                         # ten people with a tin each are a crate
ROWER_ROWS = ROWERS // 10
TINS_FOR_ROWERS = ROWER_ROWS * ROLLS                         # ten people with a roll each are a tin


def order(people, each):
    """Rows of ten, what one row needs, how many packs in all, and what each pack holds."""
    pack = 100 if each % 100 == 0 else 10
    assert people % 10 == 0 and each % pack == 0
    rows, one = people // 10, each // pack
    return rows, one, rows * one, pack * 10


if __name__ == '__main__':
    assert SAILORS * TINS == 120 and 10 * TIN == CRATE and 10 * ROLL == TIN
    assert (ROWS, CRATES) == (3, 12) and SAILORS * TINS * TIN == CRATES * CRATE == 12000
    assert 10 * TINS * TIN == 4000 and order(30, 400) == (3, 4, 12, 1000)
    assert (ROWER_ROWS, TINS_FOR_ROWERS) == (5, 20) and ROWERS * ROLLS * ROLL == TINS_FOR_ROWERS * TIN == 2000
    assert order(50, 40) == (5, 4, 20, 100) and 2 * TIN == 200 and 20 == 2 * 10
    assert CRATES * CRATE - SAILORS == 11970
    for people in range(10, 100, 10):
        for one in range(1, 10):
            for pack in (10, 100):
                _, _, packs, worth = order(people, one * pack)
                assert packs * worth == people * one * pack
    # Now you
    assert order(20, 30) == (2, 3, 6, 100) and 20 * 30 == 600
    assert order(40, 200) == (4, 2, 8, 1000) and 40 * 200 == 8000
    assert order(50, 60) == (5, 6, 30, 100) and 50 * 60 == 3000
    # Think about it, For the grown-up
    assert order(20, 300) == (2, 3, 6, 1000) and 20 * 300 == 6000
    assert order(60, 50) == (6, 5, 30, 100) and 60 * 50 == 3000 and 60 * 10 == 600 > 300
    assert order(30, 40)[2:] == order(20, 60)[2:] == order(40, 30)[2:] == (12, 100)
    assert 30 * 20 == 600
    print('4.4 holds')
