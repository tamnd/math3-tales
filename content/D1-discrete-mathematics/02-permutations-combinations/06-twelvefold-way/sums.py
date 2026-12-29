"""The numbers of D1 2.6: twelve kinds of handing out, each one counted by trying everything."""
from itertools import product
from math import comb, factorial, perm


def ways(k, n, thing_alike, place_alike, rule):
    """Hand out k things to n places; rule 0 is anything, 1 is at most one for each, 2 is at least one for each."""
    seen = set()
    for f in product(range(n), repeat=k):
        got = [tuple(i for i in range(k) if f[i] == p) for p in range(n)]
        if (rule == 1 and any(len(g) > 1 for g in got)) or (rule == 2 and not all(got)):
            continue
        got = [len(g) if thing_alike else g for g in got]
        seen.add(tuple(sorted(got) if place_alike else got))
    return len(seen)


# The three questions make twelve drawers. Seven have a rule, and five have none yet.
assert 2*2*3 == 12 and 12-7 == 5
for k, n in product(range(1, 6), range(1, 5)):
    one = int(k <= n)
    assert [ways(k, n, 0, 0, r) for r in (0, 1)] == [n**k, perm(n, k)]
    assert [ways(k, n, 1, 0, r) for r in (0, 1, 2)] == [comb(n+k-1, k), comb(n, k), comb(k-1, n-1)]
    assert ways(k, n, 0, 1, 1) == ways(k, n, 1, 1, 1) == one

# The slips of the queue: umbrellas and buns, ladders, the rope, the sweets of the small child, the bags.
assert ways(7, 3, 1, 0, 0) == 36 and ways(7, 3, 1, 0, 2) == 15 and ways(4, 10, 1, 0, 1) == 210
assert ways(3, 6, 0, 0, 1) == 120 and ways(3, 6, 0, 0, 0) == 216 == 6*6*6
assert ways(6, 6, 0, 1, 1) == 1 and ways(6, 5, 0, 1, 1) == 0
assert 3**7 == 2187 and ways(7, 3, 0, 0, 2) < 2187

# The crews, the stairs and the letters.
assert 4+4 == 8 and 10-8 == 2 and 140-1 == 139 and 119+1 == 120

# The experiment and the puzzles.
assert [ways(3, 2, a, b, 0) for a, b in ((0, 0), (1, 0), (0, 1), (1, 1))] == [8, 4, 4, 2]
assert ways(8, 3, 1, 0, 0) == 45 == comb(10, 2)
assert ways(3, 2, 0, 0, 2) == 6 and ways(3, 2, 0, 1, 2) == 3 and 6 == 2*3
assert ways(6, 2, 1, 0, 2) == 5 and ways(6, 2, 1, 1, 2) == 3 and 5 % 2 == 1
# The table of the handbook for three balls and two boxes.
assert ways(3, 2, 1, 0, 2) == 2 and ways(3, 2, 1, 1, 2) == 1

# The play: things, places, things alike, places alike, rule, number.
SLIPS = [(5, 2, 1, 0, 0, 6), (2, 4, 1, 0, 1, 6), (5, 2, 1, 0, 2, 4), (4, 3, 0, 0, 0, 81), (3, 5, 0, 0, 1, 60), (4, 4, 0, 1, 1, 1),
         (3, 4, 1, 1, 1, 1), (4, 2, 0, 0, 2, 14), (4, 2, 0, 1, 2, 7), (5, 2, 0, 1, 0, 16), (6, 3, 1, 1, 0, 7), (6, 2, 1, 1, 2, 3)]
assert all(ways(k, n, a, b, r) == m for k, n, a, b, r, m in SLIPS) and len({s[2:5] for s in SLIPS}) == 12

# The card: seven cookies for four kids, and the table with six rows and five columns.
assert ways(7, 4, 1, 0, 0) == 120 and factorial(5) == 120 and 6*5 == 30 and 4*3 == 12
