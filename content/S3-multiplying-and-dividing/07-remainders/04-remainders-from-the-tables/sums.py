"""Each number of S3 7.4."""


def stop(eggs, box=6):
    """The last stop of the line that does not go past the eggs: the full boxes, the number of the stop, and the eggs that are left."""
    boxes = max(n for n in range(eggs + 1) if n * box <= eggs)
    return boxes, boxes * box, eggs - boxes * box


if __name__ == '__main__':
    assert 8 * 6 == 48 > 44 and 48 - 44 == 4                                       # the eighth box needs four eggs that are not there
    assert stop(44) == (7, 42, 2) and divmod(44, 6) == (7, 2)
    assert 44 - 36 == 8 >= 6                                                       # at 36 one more box could be filled
    assert [stop(n) for n in (30, 17, 5)] == [(5, 30, 0), (2, 12, 5), (0, 0, 5)]     # at home
    assert stop(29) == (4, 24, 5) and stop(36) == (6, 36, 0) and stop(50) == (8, 48, 2)
    assert list(range(0, 49, 6)) == [0, 6, 12, 18, 24, 30, 36, 42, 48]
