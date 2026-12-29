"""Every number of N1 2.1 that a reader can check. A row of lamps is a function: rope n to mark a(n), in metres."""
from fractions import Fraction as F


def west(n):
    """The west arm: 10 at the odd ropes, 30 at the even ones."""
    return 20 + 10 * (-1) ** n


def east(n):
    """The east arm: the first lamp at 10, all the others at 30."""
    return 10 if n == 1 else 30


def river(n):
    """The main river: 20 plus or minus 20/n."""
    return 20 - F(20, n) * (-1) ** n


assert [west(n) for n in range(1, 7)] == [10, 30, 10, 30, 10, 30]
assert [east(n) for n in range(1, 7)] == [10, 30, 30, 30, 30, 30]
assert {west(n) for n in range(1, 50)} == {east(n) for n in range(1, 50)} == {10, 30}   # the same places
assert [round(float(river(n)), 1) for n in range(1, 9)] == [40.0, 10.0, 26.7, 15.0, 24.0, 16.7, 22.9, 17.5]
assert all(river(n) != 20 for n in range(1, 4000))
assert all(abs(river(n + 1) - 20) < abs(river(n) - 20) for n in range(1, 4000))
assert abs(river(100) - 20) == F(1, 5)                                                  # twenty centimetres at rope 100

row = [100]                                                                             # half of the lamp before, and 8 more
while len(row) < 6:
    row.append(F(row[-1], 2) + 8)
assert row == [100, 58, 37, F(53, 2), F(85, 4), F(149, 8)]

assert [n * n for n in range(1, 6)] == [1, 4, 9, 16, 25] and all(26 != n * n for n in range(20))   # puzzle 1
tail = [F(1, n + 6) for n in range(1, 4)]                                               # puzzle 2: the row 1/n without its first six
assert tail == [F(1, 7), F(1, 8), F(1, 9)]


def trap(n):
    """Puzzle 3: 2, 4, 6, 8 and then not 10."""
    return 2 * n + (n - 1) * (n - 2) * (n - 3) * (n - 4)


assert [trap(n) for n in range(1, 6)] == [2, 4, 6, 8, 34]
