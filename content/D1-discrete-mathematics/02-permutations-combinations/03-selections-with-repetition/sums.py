"""The numbers of D1 2.3: seven alike sweets for three children."""
from collections import Counter
from itertools import combinations, product
from math import comb, factorial

# Oliver asks each sweet to whom it goes, and then he divides by the orders of seven sweets.
ROADS = list(product('TMS', repeat=7))
assert len(ROADS) == 3*3*3*3*3*3*3 == 2187 and factorial(7) == 5040 and 2*2187 < 5040

# The children only see how many. These classes are not equally large.
SHARE = Counter(tuple(r.count(c) for c in 'TMS') for r in ROADS)
assert SHARE[7, 0, 0] == 1 and SHARE[6, 0, 1] == 7 and SHARE[1, 2, 4] == 7*15 and SHARE[2, 3, 2] == 210


# Alice: nine places, and two of them are matchsticks.
def share(sticks):
    a, b = sticks
    return a, b-a-1, 8-b


ROWS = {share(s) for s in combinations(range(9), 2)}
assert ROWS == set(SHARE) and len(ROWS) == 9*8//2 == 36 == comb(9, 2)
assert share((1, 4)) == (1, 2, 4) and share((4, 5)) == (4, 0, 3) and share((0, 8)) == (0, 7, 0)
assert 120+36 > 120 and 36*11 == 396 and 396//12 == 33

# Nobody gets nothing: two of the six gaps.
FAIR = [s for s in ROWS if min(s) > 0]
assert len(FAIR) == 6*5//2 == 15 == comb(6, 2) and len(ROWS)-len(FAIR) == 21
assert [sum(s[i] for s in FAIR) for i in range(3)] == [35, 35, 35] and 15*7 == 105
assert not any(a == b == c for a, b, c in ROWS)

# The puzzles: four children, at least two for each child, and seven different toys.
assert comb(10, 3) == 120 == sum(sum(p) == 7 for p in product(range(8), repeat=4))
assert sorted(s for s in ROWS if min(s) > 1) == [(2, 2, 3), (2, 3, 2), (3, 2, 2)]

# The wishes of the play: the first four can be done, each in one way, and the fifth cannot.
WISH = [lambda a, b, c: (a, b, c) == (2, 3, 2), lambda a, b, c: b == 7, lambda a, b, c: b == 0 and a == c+1,
        lambda a, b, c: a == b and c == 1, lambda a, b, c: a == b == c]
assert [sum(w(*s) for s in ROWS) for w in WISH] == [1, 1, 1, 1, 0]

# Three dice of one colour, and the classes there.
dice = Counter(tuple(sorted(d)) for d in product(range(6), repeat=3))
assert len(dice) == 56 == comb(8, 3) and set(dice.values()) == {1, 3, 6} and 216//6 == 36

# The experiment: ten walnuts, three bowls. The card: four resonators and seven grains. The postcard: seven brackets of three kinds.
assert comb(6, 2) == 15 and comb(10, 3) == 120 and 4+2+0+1 == 7 and comb(9, 2) == 36
