"""Every number of N1 2.2 that a reader can check. The lamp at rope n hangs at 20 plus or minus 20/n metres."""
from fractions import Fraction as F


def river(n):
    """The main river."""
    return 20 - F(20, n) * (-1) ** n


def first(rule, place, near, last=5000):
    """The first rope from which on all lamps up to the last rope are nearer to the place than near, or None."""
    n = last
    while n and abs(rule(n) - place) < near:
        n -= 1
    return n + 1 if n < last else None


assert abs(river(8) - 20) == F(5, 2) and abs(river(20) - 20) == 1             # rope 8 is on the sand, rope 20 scratches the paint
assert first(river, 20, 1) == 21 and first(river, 20, F(1, 2)) == 41
assert first(river, 20, F(1, 10)) == 201 and first(river, 20, F(1, 100)) == 2001
hair = F(1, 10000)
assert first(river, 20, hair, 300_000) == 200_001
assert 20 * 1024 + 1 == 20_481 and abs(river(20_481) - 20) < F(1, 1024) <= abs(river(20_480) - 20)   # the poppy seed
assert 32_760 // 10 == 3276 and abs(river(3276) - 20) > F(1, 1024)            # the river ends before the poppy seed

assert first(river, 19, 2) == 20 and abs(river(19) - 19) > 2                  # nineteen is good enough for two metres
assert first(river, 19, F(1, 2)) is None                                     # and not for half a metre
assert all(abs(river(n) - 19) > F(1, 2) for n in range(41, 5000))
assert all(river(n) != 20 for n in range(1, 5000))                           # so no rope is good for every nearness
assert all(abs(river(n) - 20) >= abs(river(n) - 20) / 2 > 0 for n in range(1, 500))

shelf = [F(1, 2 ** k) for k in range(2, 11)]                                 # nine things, each half of the one before
assert len(shelf) == 9 and shelf[0] == F(1, 4) and shelf[-1] == F(1, 1024)


def puzzle(n):
    """Puzzle 1."""
    return F(3 * n + 1, n + 2)


assert all(3 - puzzle(n) == F(5, n + 2) for n in range(1, 200))
assert first(puzzle, 3, F(1, 100)) == 499
assert puzzle(1) == F(4, 3) and puzzle(8) == F(5, 2)


def west(n):
    """Puzzle 2: the west arm, and the claim that it goes to twenty."""
    return 20 + 10 * (-1) ** n


assert {abs(west(n) - 20) for n in range(1, 100)} == {10}
assert all(max(abs(10 - F(p, 4)), abs(30 - F(p, 4))) >= 10 for p in range(-200, 400))      # no place at all is nearer than ten to both
row = [21 + F(1, n) for n in range(1, 100)]                                  # puzzle 3: nearer to 20 with each lamp, and never nearer than one
assert all(abs(b - 20) < abs(a - 20) for a, b in zip(row, row[1:], strict=False)) and min(abs(a - 20) for a in row) > 1
