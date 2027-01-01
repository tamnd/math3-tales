"""The numbers of S4 6.1: 936 peppermints for six boats, 435 for three plates, and 936 for five boats."""


def share(tins, rolls, mints, boats):
    """The share of one boat as tins, rolls and singles, how many of each kind are opened, and what is left."""
    a, open_tins = divmod(tins, boats)
    b, open_rolls = divmod(10 * open_tins + rolls, boats)
    c, left = divmod(10 * open_rolls + mints, boats)
    return (a, b, c), (open_tins, open_rolls), left


if __name__ == '__main__':
    assert 9 * 100 + 3 * 10 + 6 == 936
    assert share(9, 3, 6, 6) == ((1, 5, 6), (3, 3), 0) and 936 // 6 == 156 and 6 * 156 == 936
    assert 10 * 3 + 3 == 33 and 6 * 5 == 30 and 30 + 6 == 36 == 6 * 6
    # the cards at home: 4, 3, 5 and a bank of ten tens and ten ones
    assert share(4, 3, 5, 3) == ((1, 4, 5), (1, 1), 0) and 3 * 145 == 435
    assert 3 + 10 == 13 and 5 + 10 == 15
    # five boats
    assert share(9, 3, 6, 5) == ((1, 8, 7), (4, 3), 1) and 5 * 187 + 1 == 936 and 10 * 4 + 3 == 43 and 10 * 3 + 6 == 36
    # a swap of a roll for ten singles changes nothing
    assert 156 - 10 + 10 == 156
    # two packs, three people: neither pack goes round
    assert 2 // 3 == 0
    print('6.1 holds')
