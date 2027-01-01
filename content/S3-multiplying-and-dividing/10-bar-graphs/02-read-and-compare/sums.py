"""Each number of S3 10.2."""


def climb(start, top):
    """The ladybird goes from start to top and says each number on which she arrives."""
    return list(range(start + 1, top + 1))


if __name__ == '__main__':
    brown, white = 16, 9
    steps = climb(white, brown)
    assert steps == [10, 11, 12, 13, 14, 15, 16] and len(steps) == brown - white == 7
    assert 16 - len(steps) == white == 9                      # the crumbs that are left are the steps under her
    assert brown + white == 25 and brown + (brown - white) != 25
    assert climb(0, brown)[-1] == 16 and len(climb(0, brown)) == 16      # from the floor Alice would be right
    assert 8 - 3 == 5 and len(climb(3, 8)) == 5               # spoons and forks at home
    assert white + 7 == brown and 12 - 12 == 0
