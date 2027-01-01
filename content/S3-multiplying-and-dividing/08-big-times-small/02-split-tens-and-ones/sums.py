"""The numbers of tale S3 8.2: two crates with 34 eggs each, and the tasks for the reader."""


def eggs(crates, racks, loose):
    return 10 * crates * racks + crates * loose


if __name__ == '__main__':
    assert eggs(2, 3, 4) == 60 + 8 == 2 * 34 == 68
    assert 60 + 4 == 64 and 64 + 4 == 68                       # what is on the cart and on his slate, and the four eggs on the floor
    assert eggs(3, 2, 3) == 60 + 9 == 3 * 23 == 69             # at home
    assert eggs(3, 2, 1) == 60 + 3 == 3 * 21 == 63
    assert 2 * 7 == 14 and eggs(2, 3, 7) == 60 + 14 == 2 * 37 == 74
    assert 4 * 9 == 36 and eggs(4, 1, 9) == 40 + 36 == 4 * 19 == 76
    print('sums of 8.2: fine')
