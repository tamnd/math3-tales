"""Each number of S3 7.4."""


def stop(eggs, box=6):
    """The last stop of the line that does not go past the eggs: the full boxes, the number of the stop, and the eggs that are left."""
    boxes = max(n for n in range(eggs + 1) if n * box <= eggs)
    return boxes, boxes * box, eggs - boxes * box


if __name__ == '__main__':
    assert 8 * 6 == 48 > 47 and 48 - 47 == 1                                       # the eighth box needs one egg that is not there
    assert stop(47) == (7, 42, 5) and divmod(47, 6) == (7, 5)
    assert min(range(0, 60, 6), key=lambda n: abs(n - 47)) == 48                   # the nearest number of the row is the wrong one, and so for 40 and 17
    assert [min(range(0, 60, 6), key=lambda n: abs(n - e)) - 6 == stop(e)[1] for e in (47, 40, 17, 5)] == [True] * 4
    assert 47 - 36 == 11 >= 6                                                      # at 36 one more box could be filled
    assert [stop(n) for n in (40, 30, 17, 5)] == [(6, 36, 4), (5, 30, 0), (2, 12, 5), (0, 0, 5)]     # at home
    assert stop(27) == (4, 24, 3) and stop(36) == (6, 36, 0) and stop(47 + 6) == (8, 48, 5)
    assert 2 * 3 == 6                                                              # three hens, two days, and no more than one egg a day each
    assert list(range(0, 49, 6)) == [0, 6, 12, 18, 24, 30, 36, 42, 48]
