"""The numbers of S4 11.5: lanterns for 43 coins each, a purse with 500 coins, and the direction in which one rounds."""

PURSE, PRICE, PLACES, SPARE = 500, 43, 11, 1
BISCUIT, BAGS = 8, 2
SHOP, NOTES = (28, 33, 24), 10


def up(n):
    return (n + 9) // 10 * 10


def down(n):
    return n // 10 * 10


if __name__ == '__main__':
    n = PLACES + SPARE
    assert PLACES == len(range(0, 1001, 100)) and n == 12
    assert n * down(PRICE) == 480 and PURSE - 480 == 20 and n * PRICE == 516 and 516 - PURSE == 16 and n * 3 == 36 and 36 - 20 == 16
    assert up(PRICE) == 50 and 10 * up(PRICE) == PURSE and 10 * PRICE == 430 and PLACES * up(PRICE) == 550 > PURSE
    left = PURSE - PLACES * PRICE
    assert PLACES * PRICE == 473 and left == 27 and BAGS * up(BISCUIT) == 20 <= left and left - BAGS * BISCUIT == 11
    # the coins on the counter: eleven full rows and 27 in the twelfth
    assert divmod(PURSE, PRICE) == (11, 27) and PRICE - 27 == 16
    # at home
    assert sum(map(up, SHOP)) == 100 == NOTES * 10 and sum(SHOP) == 85 and [round(p, -1) for p in SHOP] == [30, 30, 20]
    # the questions
    assert 9 * 50 == 450 < 487 and 9 * 43 == 387 and 487 - 387 == 100
    assert 8 * 40 == 320 > 300 and 8 * 43 == 344 and 12 * 40 == 480 > 450
    assert all(down(p) <= p <= up(p) and up(p) - p < 10 for p in range(1000))
