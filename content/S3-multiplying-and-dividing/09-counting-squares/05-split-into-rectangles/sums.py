"""The sums of S3 9.5: the shelf has 35 squares, and the corner of 6 is counted twice in 41."""


def block(rows, columns):
    return {(r, c) for r in rows for c in columns}


if __name__ == '__main__':
    top, side = block(range(1, 4), range(1, 10)), block(range(1, 8), range(1, 3))
    shelf, corner = top | side, top & side
    assert len(top) == 3 * 9 == 27 and len(side) == 7 * 2 == 14
    assert len(top) + len(side) == 41                                   # the wrong sum
    assert len(corner) == 3 * 2 == 6 and len(shelf) == 35 == 41 - 6
    assert len(side - corner) == 4 * 2 == 8 and 27 + 8 == 35            # the first way to cut
    assert len(top - corner) == 3 * 7 == 21 and 14 + 21 == 35           # the second way
    assert 2 * 3 == 6                                                   # one square for each nest of the egg box
    # Now you: the L on squared paper
    tall, foot = block(range(1, 7), range(1, 3)), block(range(5, 7), range(1, 8))
    assert len(tall | foot) == 22 == 6 * 2 + 2 * 5 == 4 * 2 + 2 * 7
    assert len(tall) + len(foot) == 26                                  # with the corner twice
    # Think about it
    back = block(range(1, 3), range(1, 11))
    legs = block(range(3, 6), (1, 2)) | block(range(3, 6), (9, 10))
    assert not back & legs and len(back | legs) == 20 + 6 + 6 == 32
    assert 4 * 10 + 4 * 3 == 52 == 4 * 13
    assert 7 * 9 == 63                                                  # a usual mistake: as if nothing were missing
