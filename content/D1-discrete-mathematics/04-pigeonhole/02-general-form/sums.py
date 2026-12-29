"""The numbers of D1 4.2: a hundred pigeons, nine holes, one plank, and the round table."""
from itertools import permutations, product
from math import ceil

COUNT = (9, 14, 11, 12, 8, 15, 10, 11, 10)
assert sum(COUNT) == 100 and len(COUNT) == 9 and max(COUNT) == 15 == COUNT[5] and sum(c > 11 for c in COUNT) == 3
assert ceil(100/9) == 12 and ceil(99/9) == 11 and ceil(10/9) == 2 and 9*11 == 99 and 100 == 9*11+1

# Seven pigeons move, and then the one plank is enough.
MOVED = (11, 11, 11, 11, 11, 12, 11, 11, 11)
step = [b-a for a, b in zip(COUNT, MOVED, strict=True)]
assert step == [2, -3, 0, -1, 3, -3, 1, 0, 1] and sum(d for d in step if d > 0) == 7 and sum(MOVED) == 100 == 8*11+12

# The general form, tried in full for small numbers.
for n in range(1, 5):
    for N in range(1, 7):
        fullest = [max(w.count(b) for b in range(n)) for w in product(range(n), repeat=N)]
        assert min(fullest) == ceil(N/n) == -(-N//n)

# Twenty peas in six hollows: at least four somewhere, at most three somewhere. The poorest fullest hollow has 4, and then two or more have it.
assert ceil(20/6) == 4 and 20//6 == 3 and [k for k in range(7) if 4*k+3*(6-k) == 20] == [2]

# Puzzles.
assert ceil(100/12) == 9 and 12*9+1 == 109 and sum(c*c for c in COUNT) == 1152

# The round table: ten sums, together three times 55. Nobody gets under 18, because without the 1 there are three groups of three.
assert 3*sum(range(1, 11)) == 165 and ceil(16.5) == 17 and (55-1)/3 == 18


def sums(q):
    return [q[i]+q[(i+1) % 10]+q[(i+2) % 10] for i in range(10)]


assert max(sums((10, 1, 4, 9, 5, 3, 7, 8, 2, 6))) == 18 and max(sums(tuple(range(1, 11)))) == 27
if __name__ == '__main__':
    print(min(max(sums((1, *p))) for p in permutations(range(2, 11))))  # 18
