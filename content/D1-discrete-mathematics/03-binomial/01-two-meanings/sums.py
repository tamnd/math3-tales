"""The numbers of D1 3.1: the stair, the ways down and the crews."""
from itertools import combinations, product
from math import comb, factorial

# The stair by the rule: each edge is 1, and each other stone is the sum of the two above it.
STAIR = [[1]]
for n in range(1, 101):
    up = STAIR[-1]
    STAIR.append([1] + [up[k-1]+up[k] for k in range(1, n)] + [1])
assert STAIR[4] == [1, 4, 6, 4, 1] and STAIR[5] == [1, 5, 10, 10, 5, 1] and STAIR[6] == [1, 6, 15, 20, 15, 6, 1]
assert STAIR[10] == [1, 10, 45, 120, 210, 252, 210, 120, 45, 10, 1] and len(STAIR[10]) == 11 and STAIR[11][:4] == [1, 11, 55, 165]
assert all(STAIR[n][k] == comb(n, k) == factorial(n)//(factorial(k)*factorial(n-k)) for n in range(101) for k in range(n+1))

# The ways: a hop is 0 (left) or 1 (right), and stone k has k hops to the right.
for n in range(11):
    assert all(sum(sum(p) == k for p in product((0, 1), repeat=n)) == STAIR[n][k] for k in range(n+1))
assert 2**10 > 7*60  # more ways down to step ten than minutes from nine to four o'clock

# The crews: four of ten. Oliver is the last one on the list.
CREWS = list(combinations(range(1, 11), 4))
assert len(CREWS) == 210 == STAIR[10][4] and sum(10 in c for c in CREWS) == 84 == STAIR[9][3] and sum(10 not in c for c in CREWS) == 126 == STAIR[9][4]
assert (2, 4, 7, 10) in CREWS and (1, 3, 5, 9) in CREWS
assert STAIR[10][6] == 210 and [STAIR[2*n][n] for n in range(6)] == [1, 2, 6, 20, 70, 252]

# Puzzles, the large stones and the postcard.
assert STAIR[7][2] == 21 == STAIR[6][1]+STAIR[6][2] and STAIR[6][1:3] == [6, 15]
assert [comb(n, 2)+comb(n+1, 2) for n in range(2, 6)] == [4, 9, 16, 25] and all(comb(n, 2)+comb(n+1, 2) == n*n for n in range(1, 60))
assert STAIR[30][15] == 155117520 and len(str(STAIR[100][50])) == 30
assert sum(n-1 for n in range(2, 61)) == 1770
