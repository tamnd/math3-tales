"""Every number of A1 2.2 that a reader can check. The three sorts are sugar, salt and coffee, in kilograms."""
from fractions import Fraction as F
from itertools import permutations

NOTES = ((1, 1, 1, 12), (2, 1, 1, 17), (1, 2, 3, 23))
SACKS = (5, 3, 4)


def less(a, b, k=1, m=1):
    """m times the note a without k times the note b, square by square."""
    return tuple(m * p - k * q for p, q in zip(a, b, strict=True))


def fits(notes, x):
    return all(sum(p * q for p, q in zip(n, x, strict=False)) == n[-1] for n in notes)


def solve(notes):
    """Elimination and the way back, with exact fractions."""
    a, n = [[F(v) for v in r] for r in notes], len(notes)
    for i in range(n):
        p = next(r for r in range(i, n) if a[r][i])
        a[i], a[p] = a[p], a[i]
        for r in range(i + 1, n):
            a[r] = less(a[r], a[i], a[r][i] / a[i][i])
    x = [F(0)] * n
    for i in reversed(range(n)):
        x[i] = (a[i][n] - sum(a[i][j] * x[j] for j in range(i + 1, n))) / a[i][i]
    return tuple(x)


assert fits(NOTES, SACKS) and solve(NOTES) == SACKS
assert less(NOTES[1], NOTES[0]) == (1, 0, 0, 5)               # Oliver covers what stands in both notes
two = [(b, c, s - a * 5) for a, b, c, s in NOTES]             # sugar goes home and takes its five kilograms along
assert two == [(1, 1, 7), (1, 1, 7), (2, 3, 18)]
assert less(two[2], two[0], 2) == (0, 1, 4) and 7 - 4 == 3
assert less(two[2], two[0]) == (1, 2, 11)                     # once is not enough: nobody goes home

second = less(NOTES[0], NOTES[1], 1, 2)                       # the staircase of the secret
third = less(NOTES[2], NOTES[0])
assert second == (0, 1, 1, 7) and third == (0, 1, 2, 11) and less(third, second) == (0, 0, 1, 4)
assert all(solve(p) == SACKS for p in permutations(NOTES))

assert solve(((1, 1, 1, 9), (1, 2, 1, 13), (1, 1, 3, 15))) == (2, 4, 3)     # puzzle 1
assert solve(((1, 2, 12), (2, 3, 21))) == (6, 3)                            # puzzle 2
assert solve(((1, 1, 0, 8), (0, 1, 1, 7), (1, 0, 1, 9))) == SACKS           # puzzle 3
assert solve(((1, 1, 1, 12), (2, 1, 1, 16), (1, 2, 1, 17))) == (4, 5, 3)    # the envelopes

# the three cases of the play: k times the first note away from m times the second
assert solve(((1, 1, 7), (2, 3, 18))) == (3, 4)
assert solve(((1, 2, 13), (3, 4, 31))) == (5, 4)
assert solve(((2, 3, 21), (3, 2, 19))) == (3, 5)
assert less((3, 2, 19), (2, 3, 21), 3, 2) == (0, -5, -25)
assert solve(((3, 2, 1, 39), (2, 3, 1, 34), (1, 2, 3, 26))) == (F(37, 4), F(17, 4), F(11, 4))    # the card
