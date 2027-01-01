"""The numbers of P1 4.8: a hundred letters in a bag, the first head, the ferry, and a game without a fair price."""
from fractions import Fraction as F

LETTERS = {1: 30, 2: 30, 3: 20, 4: 10, 5: 10}           # mornings in the bag: how many of 100 letters


def left(table, n):
    """How many letters lie in the bag on the morning n."""
    return sum(v for k, v in table.items() if k >= n)


def purse(turns):
    """The mean payment of the doubling game if at most 2**turns pennies can be paid."""
    return sum(F(2 ** n, 2 ** n) for n in range(1, turns + 1)) + F(2 ** turns, 2 ** turns)


def ferry(x):
    """The chance that the ferry is more than x minutes late."""
    return (1 - x / 60) ** 2


if __name__ == '__main__':
    assert sum(LETTERS.values()) == 100 and [k * v for k, v in LETTERS.items()] == [30, 60, 60, 40, 50]
    assert [left(LETTERS, n) for n in range(1, 6)] == [100, 70, 40, 20, 10]
    assert sum(k * v for k, v in LETTERS.items()) == sum(left(LETTERS, n) for n in range(1, 6)) == 240
    assert sum(left(LETTERS, n) for n in range(6)) == 340
    # the first head and the first six
    assert abs(sum(.5 ** (n - 1) for n in range(1, 60)) - 2) < 1e-12 and abs(sum((5 / 6) ** (n - 1) for n in range(1, 400)) - 6) < 1e-12
    for q in (F(1, 2), F(1, 6), F(1, 50)):                 # each column adds the part q of what is missing to 1/q
        assert all((1 - q) ** (n - 1) == q * (1 / q - sum((1 - q) ** (j - 1) for j in range(1, n))) for n in range(1, 30))
    # the ferry
    assert all(abs((60 - x) * (60 - x) / 1800 / 2 - ferry(x)) < 1e-12 for x in range(61))   # half of length times height
    n = 6000
    assert abs(sum(ferry((i + .5) * 60 / n) * 60 / n for i in range(n)) - 20) < 1e-5
    assert [round(ferry(x), 2) for x in (0, 15, 30, 45, 60)] == [1, .56, .25, .06, 0]
    # the doubling game
    assert purse(5) == 6 and purse(10) == 11 and purse(20) == 21 and 2 ** 10 == 1024 and 2 ** 20 == 1048576
    assert F(1, 2 ** 4) == F(1, 16) and 2 ** 5 == 32 and 1 - F(1, 16) == F(15, 16)
    # think about it
    assert sum(F(7 - n, 6) for n in range(1, 7)) == F(21, 6) == F(7, 2)
    assert sum(1 - F((n - 1) ** 2, 36) for n in range(1, 7)) == F(161, 36) and round(161 / 36, 2) == 4.47
    print('ok')
