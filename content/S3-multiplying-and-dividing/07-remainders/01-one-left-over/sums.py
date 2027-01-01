"""Each number of S3 7.1."""


def rounds(eggs, people):
    """Full rounds, and what stays in the middle of the table."""
    done = 0
    while eggs >= people:                                                          # a round starts only when it can reach everybody
        eggs, done = eggs - people, done + 1
    return done, eggs


if __name__ == '__main__':
    middle = [13 - 4 * n for n in range(4)]
    assert middle == [13, 9, 5, 1]                                                 # the middle of the table before round 1, and after each round
    assert rounds(13, 4) == (3, 1) and 3 * 4 + 1 == 13
    assert rounds(16, 4) == (4, 0) and rounds(3, 4) == (0, 3)                      # the spoons at home: 16 and 3 for four cups
    assert rounds(15, 4) == (3, 3)
    assert rounds(10, 3) == (3, 1) and 3 * 3 + 1 == 10                             # question 1
    assert rounds(11, 5) == (2, 1) and rounds(14, 4) == (3, 2)
    assert 12 + 1 == 13                                                            # the baker's dozen
