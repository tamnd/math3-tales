"""The numbers of D1 5.3: in how many ways is not one letter in its own envelope?"""
from fractions import Fraction as F
from itertools import permutations
from math import comb, e, factorial


def right(p): return sum(i == x for i, x in enumerate(p))


D = [sum(right(p) == 0 for p in permutations(range(n))) for n in range(8)]
assert D == [1, 0, 1, 2, 9, 44, 265, 1854]
# The table on the stairs, with one letter to six letters.
assert [(D[n], factorial(n)) for n in range(1, 7)] == [(0, 1), (1, 2), (2, 6), (9, 24), (44, 120), (265, 720)]
assert [float(round(F(D[n], factorial(n)), 3)) for n in range(1, 7)] == [0, .5, .333, .375, .367, .368]
# Four letters: 24 ways, sorted by the number of letters that are right. Exactly three can never be right.
four = [right(p) for p in permutations(range(4))]
assert [four.count(k) for k in range(5)] == [9, 8, 6, 0, 1] and 8+6+1 == 15 == 24-9
# The lists: letter 1 is right, letters 1 and 2 are right, and so on.
def rows(n): return [comb(n, r)*factorial(n-r) for r in range(n+1)]


assert rows(4) == [24, 24, 12, 4, 1] and 24-12+4-1 == 15 and 24-24+12-4+1 == 9
assert rows(5) == [120, 120, 60, 20, 5, 1] and 120-120+60-20+5-1 == 44
for n in range(1, 9):  # the fraction that does not move: each row, divided by all ways, is 1/r!
    assert [F(x, factorial(n)) for x in rows(n)] == [F(1, factorial(r)) for r in range(n+1)]


def none(n): return sum(F((-1)**r, factorial(r)) for r in range(n+1))


assert all(none(n) == F(D[n], factorial(n)) for n in range(8)) and all(D[n] == n*D[n-1]+(-1)**n for n in range(1, 8))
for n in (10, 160, 1000): assert F(367, 1000) < none(n) < F(369, 1000) and abs(none(n)-none(10)) < F(1, 10**7) and none(n) > F(1, 3)
for n in range(1, 30): assert abs(float(none(n))-1/e) <= 1/factorial(n+1)+1e-15
assert round(factorial(10)/e) == 1334961 == factorial(10)*none(10) and len(str(factorial(160))) == 285
# The evening on the stairs: sixty rounds with four hats, 23 of them with no hat right (the chance is 0.375).
assert 37+23 == 60 and .33 < 23/60 < .4

# The puzzles.
five = [right(p) for p in permutations(range(5))]
assert (five.count(0), five.count(1), four.count(0), four.count(1)) == (44, 45, 9, 8)
assert 6*44+1 == 265 and 7*265-1 == 1854 and comb(5, 2)*2 == 20 == five.count(2)
