"""The numbers of S3 11.1."""


def pieces(cuts, ring=False):
    return max(cuts, 1) if ring else cuts + 1


if __name__ == '__main__':
    assert 32 // 2 == 16 and 16 // 2 == 8 and 32 / 4 == 8 and 4 * 8 == 32
    assert pieces(4) == 5 and pieces(3) == 4 and [pieces(n) for n in range(4)] == [1, 2, 3, 4]
    assert pieces(2) == 3 and pieces(5) == 6 and pieces(7) == 8 and pieces(0) == 1
    assert 20 / 4 == 5 and 4 * 5 == 20 and pieces(4, ring=True) == 4 and pieces(4 - 1) == 4
    assert [(2 ** n - 1, 2 ** n) for n in (1, 2, 3)] == [(1, 2), (3, 4), (7, 8)]     # creases and parts after n folds
