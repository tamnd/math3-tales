"""Every number of N1 2.3 that a reader can check. The door of the boat stands at one mark of the quay at each bell."""
from fractions import Fraction as F


def boat(n):
    """She swings past 14, and each swing is half as wide as the one before."""
    return 14 + 8 * F(-1, 2) ** (n - 1)


bells = [boat(n) for n in range(1, 41)]
assert [float(b) for b in bells[:7]] == [22, 10, 16, 13, 14.5, 13.75, 14.125]
assert F(12 + 18, 2) == 15 and 15 - 12 == 18 - 15 == 3                       # the middle, and three metres on each side

long_one, short_one = [abs(b - 12) < 3 for b in bells], [abs(b - 18) < 3 for b in bells]
assert not any(p and q for p, q in zip(long_one, short_one, strict=True))    # never both at one bell
assert [p for p in long_one[:6]] == [False, True, False, True, True, True]
assert [p for p in short_one[:6]] == [False, False, True, False, False, False]
assert all(long_one[3:]) and not any(short_one[3:])                          # from bell 4 on she is on the side of twelve
assert all(abs(b - 12) > 1 for b in bells[4:]) and abs(bells[3] - 12) == 1   # and yet never again within a metre of it
assert all(abs(b - 14) < 2 for b in bells[3:]) and abs(bells[2] - 14) == 2   # nearer than two metres to 14 from bell 4 on
assert min(bells) == 10 and max(bells) == 22 and bells[0] == 22 and bells[1] == 10
assert 22 - 10 == 12                                                         # twelve metres of straw
assert 2 * 20 + 1 == 41                                                      # the sacks


def puzzle(n):
    """Puzzle 1: 1 plus or minus 6/n."""
    return 1 + F(6, n) * (-1) ** n


row = [puzzle(n) for n in range(1, 400)]
assert row[:6] == [-5, 4, -1, F(5, 2), F(-1, 5), 2]
assert all(abs(a - 1) < 1 for a in row[6:]) and abs(row[5] - 1) == 1 and (min(row), max(row)) == (-5, 4)
fault = [n if n % 10 == 0 else 5 for n in range(1, 200)]                     # puzzle 3: at rest most of the time, and no mats are enough
assert fault[:11] == [5] * 9 + [10, 5] and max(fault) == 190
