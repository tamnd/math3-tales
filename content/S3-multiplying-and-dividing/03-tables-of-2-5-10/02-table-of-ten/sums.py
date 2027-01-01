"""The numbers of S3 3.2: racks of ten and a bowl for the loose eggs."""


def label(racks, loose):
    """What the label says: the eggs are counted one by one."""
    return len([(r, n) for r in range(racks) for n in range(10)] + [('bowl', n) for n in range(loose)])


if __name__ == '__main__':
    assert label(3, 4) == 34 and label(2, 1) == 21 and label(1, 6) == 16 == 6 + 10
    # six tens, rack by rack
    assert [label(r, 0) for r in range(1, 7)] == [10, 20, 30, 40, 50, 60] and 6 * 10 == 60
    assert 6 - 4 - 1 == 1
    # with fewer than ten loose eggs the number ends in 0 only if the bowl is empty
    assert all((label(r, n) % 10 == 0) == (n == 0) for r in range(11) for n in range(10))
    # now you: 43 straws; take 3 away, or add 7
    assert divmod(43, 10) == (4, 3) and (43 - 3) % 10 == (43 + 7) % 10 == 0
    # think about it
    assert label(3, 0) == 30 and label(6 + 4, 0) == 10 * 10 == 100
    assert next(n for n in range(1, 99) if label(6, n) % 10 == 0) == 10 and label(7, 0) == 70
    print('3.2 holds')
