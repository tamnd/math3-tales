"""The numbers of P1 1.5: watching for n nights with one fifth in each."""
from fractions import Fraction as F
from itertools import product

seen = [1 - F(4, 5)**n for n in range(60)]
assert [float(p) for p in seen[1:5]] == [.2, .36, .488, .5904] and round(float(seen[5]), 3) == .672
assert all(seen[n + 1] - seen[n] == F(1, 5) * (1 - seen[n]) for n in range(59))          # each night a fifth of what is left

# two nights, counted on the 25 squares
two = [w for w in product(range(5), repeat=2) if 0 in w]
assert len(two) == 9 and F(9, 25) == seen[2] and F(1, 5) + F(1, 5) - F(1, 25) == F(9, 25)
assert len([w for w in product(range(5), repeat=5) if 0 in w]) == 5**5 * seen[5]


def nights(goal, p=F(1, 5)):
    """The smallest number of nights with a chance of more than the goal."""
    n = 0
    while 1 - (1 - p)**n <= goal: n += 1
    return n


assert [nights(F(1, 2)), nights(F(9, 10)), nights(F(99, 100)), nights(F(999, 1000))] == [4, 11, 21, 31]
assert [round(float(seen[n]), 3) for n in (10, 11, 20, 21, 31)] == [.893, .914, .988, .991, .999]
assert round(float(sum(seen[k] - seen[k - 1] for k in range(1, 22))), 3) == .991          # the rings together

# the play
assert nights(F(99, 100), F(1, 2)) == 7 and nights(F(9, 10), F(2, 5)) == 5

# puzzles
assert 1 - F(3, 5)**3 == F(98, 125) and float(F(98, 125)) == .784
assert (F(5, 6)**10 > F(1, 10)) and round(float(1 - F(5, 6)**10), 2) == .84 and round(float(1 - F(5, 6)**13), 2) == .91
assert F(1, 2)**10 == F(1, 1024)
print('P1 1.5: all numbers agree')
