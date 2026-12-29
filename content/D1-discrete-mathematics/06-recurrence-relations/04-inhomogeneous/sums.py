"""The numbers of D1 6.4, worked out again."""
from itertools import combinations


def path(n):
    """The path after n days: yesterday, one new stone, yesterday again."""
    return [] if n == 0 else [*path(n-1), n, *path(n-1)]


def tower(n, a=0, b=1, c=2):
    """The discs that move, in turn, for a tower of n discs from a to c."""
    return [] if n == 0 else [*tower(n-1, a, c, b), n, *tower(n-1, b, a, c)]


def shortest(n, slow=False):
    """The fewest moves for n discs, found by a search and not by a formula. Slow: only to the peg next to it."""
    start, goal, seen, layer, k = (0,)*n, (2,)*n, {(0,)*n}, [(0,)*n], 0
    assert start in seen
    while goal not in seen:
        new = []
        for s in layer:
            for d in range(n):
                if s[d] in s[:d]: continue  # a smaller disc lies on it
                for t in range(3):
                    if t == s[d] or t in s[:d] or slow and abs(t-s[d]) != 1: continue
                    q = (*s[:d], t, *s[d+1:])
                    if q not in seen: seen.add(q); new.append(q)
        layer, k = new, k+1
    return k


days = [len(path(n)) for n in range(1, 7)]
assert days == [1, 3, 7, 15, 31, 63] and all(x == 2**n-1 for n, x in enumerate(days, 1))
assert all(path(n) == path(n)[::-1] == tower(n) for n in range(1, 9))
assert path(3) == [1, 2, 1, 3, 1, 2, 1] and [x+1 for x in days] == [2, 4, 8, 16, 32, 64]
assert [path(5).count(c) for c in range(1, 6)] == [16, 8, 4, 2, 1] and days[4]-days[3] == 16 > days[3]
assert days[4]+1 == 32 and all(x % 2 for x in days) and 2*-1+1 == -1
# Oliver's row: he fits the doubling line first and takes the one away afterwards
row = [2**k for k in range(5)]
assert row == [1, 2, 4, 8, 16] and [x-1 for x in row] == [0, *days[:4]] and [x+1 for x in row] == [2, 3, 5, 9, 17]
# No power keeps the rule two times running: r³ - 2r² = 1 = r² - 2r would mean r = 1, and 1 - 2 is not 1
assert all(abs(r*r-2*r-1) < 1e-9 and abs(r**3-2*r*r-1) > .4 for r in (1+2**.5, 1-2**.5))

# The tower
assert [shortest(n) for n in range(1, 6)] == days[:5]
assert 2**64-1 == 18446744073709551615 and (2**64-1)/(365.25*24*3600) > 5.8e11

# The sequences of the secret and the puzzles
a = [0]
for n in range(1, 9): a.append(3*a[-1]+2**n)
assert a[1:4] == [2, 10, 38] and all(v == 2*3**n-2**(n+1) for n, v in enumerate(a))
b = [3]
while len(b) < 9: b.append(3*b[-1]-4)
assert 3*2-4 == 2 and b[:5] == [3, 5, 11, 29, 83] and all(v == 3**n+2 for n, v in enumerate(b))
lines = [(m, m*m) for m in range(5)]  # y = mx + m², two of them meet at x = -(m+k), all points are different
points = {(-(m+k), m*-(m+k)+c) for (m, c), (k, _) in combinations(lines, 2)}
assert len(points) == 10 and 1+5+10 == 16
yard = [1]
for n in range(1, 6): yard.append(yard[-1]+n)
assert yard == [1, 2, 4, 7, 11, 16] and all(v == 1+n*(n+1)//2 for n, v in enumerate(yard))
assert [shortest(n, True) for n in range(1, 5)] == [2, 8, 26, 80] == [3**n-1 for n in range(1, 5)]
assert 2**12-1 == 4095
print('ok')
