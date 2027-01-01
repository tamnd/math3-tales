"""The numbers of the workshop of S3 chapter 8: the play, the game with three dice, and the puzzles."""
from itertools import permutations, product


def products(dice):
    """All products of a number with two digits and a number with one digit that three dice can make: {product: (times, number)}."""
    return {c * (10 * a + b): (c, 10 * a + b) for a, b, c in permutations(dice)}


def digit_by_digit(times, number):
    """The mistake of the cook: both parts stand side by side, and nothing is carried."""
    return int(f'{times * (number // 10)}{times * (number % 10)}')


if __name__ == '__main__':
    assert digit_by_digit(3, 14) == 312 and 3 * 14 == 42 and 30 < 42 < 60
    # the play: rows, columns, new racks, loose eggs at the end, all racks, all eggs
    for rows, columns, new, left, racks, every in ((3, 13, 0, 9, 3, 39), (4, 17, 2, 8, 6, 68), (5, 24, 2, 0, 12, 120), (3, 36, 1, 8, 10, 108)):
        assert divmod(rows * (columns % 10), 10) == (new, left) and rows * (columns // 10) + new == racks and 10 * racks + left == every == rows * columns
    # the game
    assert products((2, 4, 6)) == {92: (2, 46), 128: (2, 64), 104: (4, 26), 248: (4, 62), 144: (6, 24), 252: (6, 42)}
    assert min(products((2, 4, 6)), key=lambda n: abs(n - 100)) == 104
    throws = {tuple(sorted(t)) for t in product(range(1, 7), repeat=3)}
    assert [t for t in sorted(throws) if 100 in products(t)] == [(2, 4, 5)] and products((2, 4, 5))[100] == (4, 25)
    # the puzzles
    assert 2 * 26 == 52 and 2 * 6 == 12 and 2 * 2 + 1 == 5
    assert 4 * 19 == 76 and 40 < 76 < 80 and 5 * 31 == 155 and 150 < 155 < 200 and digit_by_digit(6, 18) == 648 and 6 * 18 == 108 and 60 < 108 < 120
    assert 5 * 13 == 65 == 5 * 10 + 5 * 3 and 5 * 10 + 3 == 53 and 5 * 103 == 515
    assert [d for d in range(10) if 4 * (20 + d) == 96] == [4] and [d for d in range(10) if 4 * d % 10 == 6] == [4, 9] and 4 * 29 == 116
    assert 3 * 42 == 126 and 4 * 32 == 128 and 3 * 4 == 12 == 4 * 3 and (3 * 2, 4 * 2) == (6, 8)
    assert 4 * 28 == 112 and 112 - 110 == 2 and 4 * 20 == 80 and 4 * 30 == 120
    assert products((3, 4, 5)) == {135: (3, 45), 140: (4, 35), 162: (3, 54), 170: (5, 34), 212: (4, 53), 215: (5, 43)}
    print('sums of the workshop: fine')
