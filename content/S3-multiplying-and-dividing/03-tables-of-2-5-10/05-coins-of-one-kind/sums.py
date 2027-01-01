"""The numbers of S3 3.5: twelve coins of three kinds, counted heap by heap."""
from itertools import product

PAID, HOME, KINDS = {2: 6, 5: 4, 10: 2}, {2: 5, 5: 3, 10: 2}, (2, 5, 10)


def worth(coins):
    return sum(value * many for value, many in coins.items())


if __name__ == '__main__':
    assert [value * many for value, many in PAID.items()] == [12, 20, 20] and worth(PAID) == 52 == 50 + 2
    coins = sum(PAID.values())
    # the wrong way counts each coin as a two, and it gives another answer to the question of the baker
    assert coins == 12 and 2 * coins == 24 < 50 <= worth(PAID)
    # two tens in one hand and ten coins of 2 or more on the table: 24 cannot be right
    assert 2 * 10 == 20 and coins - 2 == 10 and 20 + 10 * 2 > 24
    assert [value * many for value, many in HOME.items()] == [10, 15, 20] and worth(HOME) == 45 and sum(HOME.values()) == 10
    assert 4 * 5 == 2 * 10 and 3 * 5 == 15 == 7 * 2 + 1
    assert {v: 30 // v for v in KINDS if 30 % v == 0} == {2: 15, 5: 6, 10: 3}
    assert {v: 35 // v for v in KINDS if 35 % v == 0} == {5: 7}
    # to give back 2 shells there is one way with these coins
    assert [c for c in product(range(3), repeat=3) if sum(a * b for a, b in zip(c, KINDS, strict=True)) == 2] == [(1, 0, 0)]
    print('3.5 holds')
