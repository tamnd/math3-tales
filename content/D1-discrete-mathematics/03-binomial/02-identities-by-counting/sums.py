"""The numbers of D1 3.2: the teams, the pile and the stick on the stair."""
from collections import Counter
from itertools import combinations
from math import comb

TEAMS = list(combinations(range(1, 8), 3))
LAYERS = [m*(m+1)//2 for m in range(1, 6)]
assert LAYERS == [1, 3, 6, 10, 15] and sum(LAYERS) == 35 == len(TEAMS) == 7*6*5//6 and 7*6*5 == 210
assert [Counter(max(t) for t in TEAMS)[c] for c in range(3, 8)] == LAYERS
assert all(sum(c in t for t in TEAMS) == 15 for c in range(1, 8))

# The stick: the handle lies on the stones (k, k) to (n, k), and the blade on (n+1, k+1).
assert all(sum(comb(j, k) for j in range(k, n+1)) == comb(n+1, k+1) for n in range(101) for k in range(n+1))
assert [comb(j, 3) for j in range(3, 7)] == [1, 4, 10, 20] and comb(7, 4) == 35 and [comb(j, 1) for j in range(1, 6)] == [1, 2, 3, 4, 5] and comb(6, 2) == 15
assert comb(3, 2)+comb(4, 2)+comb(5, 2) == 19 and comb(6, 3) == 20
assert all(comb(n, k) == comb(n, n-k) for n in range(101) for k in range(n+1)) and comb(7, 3) == comb(7, 4) == 35

# The eighth child, and the oranges in the net below step ten. The professor has eaten one.
assert comb(7, 2) == 21 == 1+2+3+4+5+6 and comb(8, 3) == 56 == 35+21
NET = [0, 1, 3, 6, 12, 13, 10, 7, 2, 1, 0]
assert sum(NET) == 55 and len(NET) == 11

# Puzzles, the hockey field and the postcard.
assert sum(range(1, 11)) == 55 and sum(m*(m+1)//2 for m in range(1, 11)) == 220 == comb(12, 3) == 12*11*10//6
UP = [sum(sum(c <= 4 for c in t) == j for t in TEAMS) for j in range(4)]
assert UP == [comb(4, j)*comb(3, 3-j) for j in range(4)] == [1, 12, 18, 4] and sum(UP) == 35
assert sum(range(1, 101)) == comb(101, 2) == 5050 and comb(22, 11) == 705432 and comb(102, 3) == 171700
assert sum(m*(m+1)//2 for m in range(1, 5)) == 20 == comb(6, 3)
