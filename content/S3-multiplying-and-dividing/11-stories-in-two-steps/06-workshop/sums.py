"""The numbers of the workshop of S3 chapter 11."""
from itertools import product

PURSE = (10, 5, 5, 2, 2, 2, 2, 1, 1)


def payable(purse):
    """Every amount that can be paid exactly."""
    sums = {0}
    for coin in purse:
        sums |= {a + coin for a in sums}
    return sums


def nearer(a, b, aim=20):
    return min(abs(a - aim), abs(b - aim))


if __name__ == '__main__':
    # the letters of the play
    assert (8 + 5, 11 - 4, 4 * 6, 18 // 3, 3 * 5, 16 - 9, 9 + 6, 12 // 3) == (13, 7, 24, 6, 15, 7, 15, 4)
    assert 3 * 6 == 18 and 3 * 4 == 12 and 7 + 4 == 11 and 7 + 9 == 16
    # the shop: each order costs from 5 to 30, and the purse can pay each of them
    prices = {4 * a + b for a, b in product(range(1, 7), repeat=2)}
    assert min(prices) == 5 and max(prices) == 30 == sum(PURSE)
    assert set(range(5, 31)) <= payable(PURSE)
    assert 4 * 5 + 2 == 22 and 4 * 2 + 5 == 13 and nearer(22, 13) == 2
    for a, b in product(range(1, 7), repeat=2):
        assert (4 * a + b - b) / 4 == a                                   # the seller goes back
    # the parcel at home
    assert 5 * 2 + 3 == 13 and (13 - 3) / 2 == 5
    # the puzzles
    assert 5 + 1 == 6 and 5 - 1 == 4
    assert 4 + 3 == 7 and 3 * 4 == 12 and 4 - 3 == 1
    assert 4 * 6 - 5 == 19 and 9 + 4 + 6 + 5 + 2 == 26
    assert 3 * 5 + 4 == 19 and 3 * 4 + 5 == 17 and 5 * 3 + 4 == 19
    assert (22 // 2 + 4) / 3 == 5 and (5 * 3 - 4) * 2 == 22
    assert 4 * 6 - 5 == 19 and (19 + 5) / 4 == 6 and 5 * 6 - 4 == 26 and (26 + 4) / 5 == 6
    assert [(p, 3 * p) for p in range(21) if p + 3 * p == 20] == [(5, 15)]
