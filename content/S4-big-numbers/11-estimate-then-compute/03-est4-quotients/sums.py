"""The numbers of S4 11.3: 2416 newspapers for eight boys and girls, and the 0 that was lost in the quotient."""

PAPERS, PEOPLE, WRONG = 2416, 8, 32
HOME, FRIENDS = 3528, 7


def packed(n):
    """Bundles of a hundred and loose newspapers."""
    return divmod(n, 100)


if __name__ == '__main__':
    each, rest = divmod(PAPERS, PEOPLE)
    assert (each, rest) == (302, 0) and packed(PAPERS) == (24, 16) and 24 // PEOPLE == 3 and 24 % PEOPLE == 0 and 16 // PEOPLE == 2
    gone = PEOPLE * WRONG
    left = PAPERS - gone
    assert gone == 256 and left == 2160 and packed(left) == (21, 60)
    assert each - WRONG == 270 and PEOPLE * 270 == left and PEOPLE * 300 == 2400 and PEOPLE * 30 == 240
    # at home
    assert divmod(HOME, FRIENDS) == (504, 0) and FRIENDS * 500 == 3500 and packed(HOME) == (35, 28) and FRIENDS * 54 == 378
    # the questions
    assert 1836 / 6 == 306 and 6 * 300 == 1800 and 6 * 36 == 216
    assert 2808 / 4 == 702 and 4 * 72 == 288 and 2808 - 288 == 2520 and 4 * 700 == 2800
    assert 8 * 312 == 2496 and 2496 - PAPERS == 80
