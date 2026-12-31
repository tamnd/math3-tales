"""The numbers of D1 6.4: a pile that doubles and gets something extra, the yard that owes a stone, and guesses of the right shape."""
from fractions import Fraction


def pile(first, extra, days, factor=2):
    """The stones on day 1, 2, 3, ...: each day the factor times the day before, and the extra of the day."""
    row = [first]
    for day in range(2, days + 1):
        row.append(factor * row[-1] + extra(day))
    return row


ONE = pile(1, lambda n: 1, 12)
FOUR = pile(4, lambda n: 1, 12)
LINE = pile(1, lambda n: n, 12)
PIECES = [1]
for _n in range(1, 13):
    PIECES.append(PIECES[-1] + _n)

if __name__ == '__main__':
    days = range(1, 13)
    assert ONE[:5] == [1, 3, 7, 15, 31] and FOUR[:5] == [4, 9, 19, 39, 79]
    assert [y - x for x, y in zip(ONE, FOUR, strict=True)][:5] == [3, 6, 12, 24, 48]
    assert [2**n for n in days][1] == 4 and 2 * 2 + 1 == 5
    assert [c for c in range(-50, 51) if c == 2 * c + 1] == [-1] and pile(-1, lambda n: 1, 6) == [-1] * 6
    assert ONE == [2**n - 1 for n in days] and FOUR == [5 * 2**(n - 1) - 1 for n in days]
    assert ONE[8] == 511 and ONE[9] == 1023 and [n for n in days if ONE[n - 1] > 1000][0] == 10
    assert FOUR[7] == 639 and FOUR[8] == 1279 and FOUR[9] == 2559
    assert [2**(n - 1) - 1 for n in days][:3] == [0, 1, 3]
    # The extra n: the line -n - 2, and then the start 1.
    assert LINE[:5] == [1, 4, 11, 26, 57] and pile(-3, lambda n: n, 12) == [-n - 2 for n in days]
    assert LINE == [2**(n + 1) - n - 2 for n in days]
    # The extra 3**n: the row 3 * 3**n.
    assert pile(9, lambda n: 3**n, 8) == [3 * 3**n for n in range(1, 9)]
    # The taken shapes: the lines of 6.1 and the stones of 6.3.
    assert PIECES[:5] == [1, 2, 4, 7, 11] and all(PIECES[n] == 1 + n * (n + 1) // 2 for n in range(13))
    board = [Fraction(n, 4) * 2**n for n in range(1, 9)]
    assert all(board[i] == 2 * board[i - 1] + Fraction(2**(i + 1), 4) for i in range(1, 8))
    # The way to them: the steps of the text, and the length that folding needs.
    assert all(Fraction(n * n + n, 2) - Fraction((n - 1)**2 + n - 1, 2) == n for n in days) and PIECES[4] == 1 + 10 == 1 + 4 * 5 // 2
    assert all((2**n + 4) * (2**n - 1) == 4**n + 3 * 2**n - 4 for n in days) and ONE[9] - 1000 == 23
    # Puzzles.
    assert pile(1, lambda n: 2, 8, 3) == [2 * 3**(n - 1) - 1 for n in range(1, 9)] and pile(1, lambda n: 2, 3, 3) == [1, 5, 17]
    assert pile(2, lambda n: 2**n, 8, 3) == [2 * 3**n - 2 * 2**n for n in range(1, 9)] and pile(2, lambda n: 2**n, 3, 3) == [2, 10, 38]
    print('6.4: all numbers are right')
