"""Each number of S3 7.3."""

if __name__ == '__main__':
    assert divmod(19, 5) == (3, 4) and 3 * 5 + 4 == 19
    assert 2 * 5 + 9 == 19 and 9 - 4 == 5                                          # after two bags: nine on the plate, and five of them have no hollow
    assert [divmod(n, 5) for n in range(15, 21)] == [(3, 0), (3, 1), (3, 2), (3, 3), (3, 4), (4, 0)]
    for size in range(1, 11):
        left = {n % size for n in range(100)}
        assert left == set(range(size)) and max(left) == size - 1                  # the plate for bags of this size needs one hollow less
    assert divmod(11, 3) == (3, 2) and divmod(12, 3) == (4, 0) and divmod(13, 3) == (4, 1)
    assert divmod(22, 4) == (5, 2) and 4 * 4 + 6 == 22                             # question 1
    assert [n for n in range(50) if n % 3 == 2 and n % 5 == 3 and n % 7 == 2] == [23]  # the puzzle of Sun Zi
