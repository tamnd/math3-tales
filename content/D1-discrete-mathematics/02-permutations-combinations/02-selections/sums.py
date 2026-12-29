"""The numbers of D1 2.2: crews of four from ten people."""
from collections import Counter
from itertools import combinations, permutations
from math import comb, factorial, perm

TEN = range(10)

# The plan of Fendrisk: every order of four people, ten minutes each.
SEATS = list(permutations(TEN, 4))
assert len(SEATS) == 10*9*8*7 == 5040 == factorial(7)
assert 5040*10 == 50400 and 50400 == 840*60 and 840 == 35*24

# Alice: the same four names come 24 times, and that is so for each crew.
often = Counter(frozenset(s) for s in SEATS)
assert set(often.values()) == {4*3*2*1} == {24}
assert len(often) == 5040//24 == 210 == comb(10, 4) and 210*10 == 35*60 and 35 == 5+3*10

# The letters of regret: the six who stay.
assert 10*9*8*7*6*5 == perm(10, 6) == 151200 and factorial(6) == 720 and 151200//720 == 210 == comb(10, 6)
assert {frozenset(TEN)-c for c in often} == {frozenset(c) for c in combinations(TEN, 6)}

# The old book of 2.1, and Oliver at the oar.
assert comb(6, 3) == 120//6 == 20
assert sum(9 in c for c in often) == comb(9, 3) == 84 == 210*4//10 and 84*10 == 14*60
assert sum({4, 5} <= c for c in often) == comb(8, 2) == 28 and 210-28 == 182

# The small case, the fruit salad and the play.
assert perm(5, 2) == 20 and comb(5, 2) == comb(5, 3) == 10 and perm(5, 3) == 60 and factorial(3) == 6

# The card: ten divisors without a gap, and 59 of them without the number itself.
parts = [d for d in range(1, 5040) if 5040 % d == 0]
assert len(parts) == 59 and parts[:10] == list(range(1, 11)) and 5040 % 11 != 0

# The postcard: two dice, 36 results with the order and 21 without it, and these are not equally likely.
assert len({frozenset((a, b)) for a in range(6) for b in range(6)}) == 21
