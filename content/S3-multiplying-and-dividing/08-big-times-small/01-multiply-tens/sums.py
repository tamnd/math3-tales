"""The numbers of tale S3 8.1: four crates with three racks each, and the tasks for the reader."""


def eggs(crates, racks):
    return crates * racks * 10


if __name__ == '__main__':
    assert 4 * 3 == 12 and eggs(4, 3) == 4 * 30 == 120 == 100 + 2 * 10
    assert 12 == 10 + 2                                        # the eggs of the cushion fill one rack, and two go into the next
    assert 12 < 24 < 120                                       # the cushion is not enough for the crew, the crates are
    assert 4 * 2 == 8 and eggs(4, 2) == 80                     # the second time at home
    assert 2 * 4 == 8 and eggs(2, 4) == 80
    assert 5 * 4 == 20 and eggs(5, 4) == 200 == 2 * 100
    assert eggs(4, 3) == 10 * 12                               # a long hundred is ten dozen
    print('sums of 8.1: fine')
