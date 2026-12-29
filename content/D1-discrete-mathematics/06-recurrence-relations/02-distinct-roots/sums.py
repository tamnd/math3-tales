"""The numbers of D1 6.2, worked out again."""
from itertools import product


def rule(p, q, n):
    a = [1, p]
    while len(a) <= n: a.append(p*a[-1]+q*a[-2])
    return a[:n+1]


# Paths of n steps: 1 is short, 2 is long and grey, 3 is long and red
def paths(n, short=1, long=2):
    out = []
    for k in range(n+1):
        for w in product(range(short+long), repeat=k):
            if sum(1 if x < short else 2 for x in w) == n: out.append(w)
    return out


a = rule(1, 2, 32)
assert a[:12] == [1, 1, 3, 5, 11, 21, 43, 85, 171, 341, 683, 1365]
assert [len(paths(n)) for n in range(8)] == a[:8]
four = paths(4)
assert [sum(w[-1] == k for w in four) for k in range(3)] == [5, 3, 3]

# The formula, the check of the clerk and the two powers
assert all(3*x == 2**(n+1)+(-1)**n for n, x in enumerate(a))
assert a[32] == 2863311531 and 2**33 == 1024**3*8 == 8589934592 and 8589934593 == 3*2863311531
assert [r for r in range(-20, 21) if r*r == r+2] == [-1, 2]
assert [2*2**n for n in range(7)] == [2, 4, 8, 16, 32, 64, 128]
assert [2*2**n+(-1)**n for n in range(7)] == [3, 3, 9, 15, 33, 63, 129]

# The mistake of the column clerk: two digits change places after sixteen steps
b = a[:16]+[43961]
assert a[16] == 43691
while len(b) < 33: b.append(b[-1]+2*b[-2])
assert b[32] == 2875108101 and b[24] != a[24] and b[12] == a[12]
assert all(x % 2 for x in a) and all(x % 2 for x in b)
low, high, tries = 12, 24, 0
while high-low > 1:
    mid = (low+high)//2
    tries += 1
    low, high = (mid, high) if b[mid] == a[mid] else (low, mid)
assert high == 16 and tries == 3
assert 7e6 < a[32]/365.25 < 8e6

# Puzzles and the play
c = rule(2, 3, 6)
assert c[6] == 547 == len(paths(6, 2, 3)) and all(4*x == 3**(n+1)+(-1)**n for n, x in enumerate(c))
d = [0, 1]
while len(d) < 14: d.append(d[-1]-d[-2])
assert d[:8] == [0, 1, 1, 0, -1, -1, 0, 1] and d[6:] == d[:8]
for p, q, r, s, x, y in ((1, 2, 2, -1, 2, 1), (2, 3, 3, -1, 3, 1), (1, 6, 3, -2, 3, 2), (3, 4, 4, -1, 4, 1)):
    e = rule(p, q, 9)
    assert all((x+y)*v == x*r**n+y*s**n for n, v in enumerate(e)) and (x, y) == (r, -s)
assert rule(1, 6, 4)[4] == 55
print('ok')
