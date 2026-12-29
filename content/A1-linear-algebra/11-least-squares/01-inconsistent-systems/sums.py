"""The numbers of A1 11.1: five witnesses, three pairs of them, one rod with three lengths and the shout of Edmund."""
from fractions import Fraction as F
from statistics import mean, median

LIGHT = [F(3, 2), F(9, 2), F(5), F(11, 2), F(17, 2)]


def pair(i, j, t=12):
    """The place on night t if only the witnesses i and j are asked."""
    step = (LIGHT[j] - LIGHT[i]) / (j - i)
    return LIGHT[i] + step * (t - i)


assert len(set(LIGHT)) == 5                                   # none of them says what another one says
assert (pair(0, 1), pair(1, 2), pair(3, 4)) == (F(75, 2), 10, F(65, 2))


def tiles(x, rod=(10, 12, 11)):
    return sum((b - x) ** 2 for b in rod)


assert [tiles(x) for x in (10, 11, 12)] == [5, 2, 5]
assert tiles(F(21, 2)) == F(11, 4)
assert all(tiles(F(k, 100)) >= 2 for k in range(800, 1401))
assert all(tiles(F(k, 7)) == 3 * (F(k, 7) - 11) ** 2 + 2 for k in range(100))
assert sum(b - 11 for b in (10, 12, 11)) == 0 == sum(b - 11 for b in (1, 11, 21))      # a sum of zero praises both
assert tiles(11, (1, 11, 21)) == 200
r = [b - 11 for b in (10, 12, 11)]
assert sum(r) == 0 and r == [-1, 1, 0]                        # the error is square to (1, 1, 1)

LOUD = (10, 12, 11, 100)
assert mean(map(F, LOUD)) == F(133, 4) and median(LOUD) == F(23, 2)
assert mean(map(F, (10, 12, 11, 10))) == F(43, 4)             # a hundred small marks are ten centimetres

# puzzles
assert mean((4, 5, 9)) == 6 and tiles(6, (4, 5, 9)) == 14
assert mean(map(F, (10, 12, 12, 11))) == F(45, 4)
assert (mean((1, 2, 9)), median((1, 2, 9)), F(1 + 9, 2)) == (4, 2, 5)
