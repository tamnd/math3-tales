"""The numbers of D1 5.4: seven letters for three brothers, and nobody goes home without one."""
from itertools import product
from math import comb, factorial


def ways(n, k): return list(product(range(k), repeat=n))


def formula(n, k): return sum((-1)**j*comb(k, j)*(k-j)**n for j in range(k+1))


def full(n, k): return sum(len(set(w)) == k for w in ways(n, k))


# The sheet: 27 rows and 81 columns, and a ticket for each way.
sheet = ways(7, 3)
assert len(sheet) == 3**7 == 27*81 == 2187
# On each list there are 128 tickets, but in the box one finds 128, then 127, then 126.
box, found = list(sheet), []
for brother in range(3):
    assert sum(brother not in w for w in sheet) == 2**7 == 128
    found.append(sum(brother not in w for w in box)); box = [w for w in box if brother in w]
assert found == [128, 127, 126] and sum(found) == 381 and 3*128 == 384
assert len(box) == 2187-381 == 1806 == 2187-384+3 and 2187-384 == 1803
# The three that were called twice: all seven letters for one brother.
twice = [w for w in sheet if sum(b not in w for b in range(3)) == 2]
assert twice == [(b,)*7 for b in range(3)]
# Three letters for two brothers, on the back of a bun bag.
assert (len(ways(3, 2)), full(3, 2)) == (8, 6) and 8-1-1 == 6
# The ticket that was drawn: the middle one gets letter 5, the eldest 3 and 6, the youngest the rest.
drawn = (2, 2, 0, 2, 1, 0, 2)
assert drawn in box and [drawn.count(b) for b in range(3)] == [2, 1, 4]
# The formula, its two ends, and the paper bags.
assert all(full(n, k) == formula(n, k) for n in range(7) for k in range(5))
assert all(formula(n, k) == 0 for k in range(1, 8) for n in range(k)) and all(formula(k, k) == factorial(k) for k in range(8))
assert 9-3*4+3 == 0 == formula(2, 3) and 27-3*8+3 == 6 == formula(3, 3)
assert 81-48+3 == 36 == formula(4, 3) and [formula(n, 3) for n in range(3, 8)] == [6, 36, 150, 540, 1806]
bags = {frozenset(frozenset(i for i in range(7) if w[i] == b) for b in range(3)) for w in box}
assert len(bags) == 301 and 301*6 == 1806
# The puzzles.
assert 2**7-2 == 126 == full(7, 2) and 243-3*32+3 == 150 == full(5, 3)
assert 4**5-4*3**5+6*2**5-4 == 240 == full(5, 4) == comb(5, 2)*24
# The play: with four, three and two letters the box is left with 36, 6 and 0 tickets.
for n, finds, left in ((4, [16, 15, 14], 36), (3, [8, 7, 6], 6), (2, [4, 3, 2], 0)):
    box, got = ways(n, 3), []
    for b in range(3): got.append(sum(b not in w for w in box)); box = [w for w in box if b in w]
    assert (got, len(box)) == (finds, left)
