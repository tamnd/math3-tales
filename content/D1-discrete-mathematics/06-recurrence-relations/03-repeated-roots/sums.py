"""The numbers of D1 6.3, worked out again."""
from fractions import Fraction as F


def paths(n):
    """All paths of n steps with stones of any whole length."""
    return [()] if n == 0 else [(k, *p) for k in range(1, n+1) for p in paths(n-k)]


boards = [paths(n) for n in range(7)]
stones = [sum(map(len, b)) for b in boards]
assert [len(b) for b in boards[1:]] == [1, 2, 4, 8, 16, 32]
assert stones[1:] == [1, 3, 8, 20, 48, 112]

# Two children for each path, and each path is the child of one mother
for n in range(1, 6):
    kids = [(*p, 1) for p in boards[n]]+[(*p[:-1], p[-1]+1) for p in boards[n]]
    assert sorted(kids) == sorted(boards[n+1]) and len(set(kids)) == len(kids)
    assert stones[n+1] == 2*stones[n]+len(boards[n])

# The rule, the one guess and the twin that counts
s = stones[:]
assert all(s[n]-2*s[n-1] == 2*(s[n-1]-2*s[n-2]) and s[n] == 4*s[n-1]-4*s[n-2] for n in range(3, 7))
assert [r for r in range(-30, 31) if r*r == 4*r-4] == [2] and [4*r-4 for r in (1, 3, 4, -1)] == [0, 8, 12, -8]
assert all(4*r-4 < r*r for r in range(-30, 31) if r != 2)
twin = [n*2**n for n in range(9)]
assert twin[1:5] == [2, 8, 24, 64] and all(twin[n] == 4*twin[n-1]-4*twin[n-2] for n in range(2, 9))
assert [F(s[n], 2**n) for n in range(1, 7)] == [F(k, 4) for k in range(2, 8)]
assert all(F(s[n]) == F(n+1, 4)*2**n for n in range(1, 7)) and F(1, 4)*2**0 == F(1, 4)
assert 7*16 == 112 == 7*F(64, 4)

# Puzzles
a = [2, 3]
while len(a) < 9: a.append(6*a[-1]-9*a[-2])
assert a[2:5] == [0, -27, -162] and all(v == (2-n)*3**n for n, v in enumerate(a))
assert sum(len(p)-1 for p in boards[6]) == 80 == 5*16 and 80+32 == 112
b = [5, 8]
while len(b) < 9: b.append(2*b[-1]-b[-2])
assert b[2:5] == [11, 14, 17] and all(v == 5+3*n for n, v in enumerate(b))

# The play: two neighbours
for h in (F(1), F(1, 2), F(1, 4), F(1, 10), F(1, 100)):
    row = [((2+h)**n-2**n)/h for n in range(7)]
    assert all(row[n] == (4+h)*row[n-1]-2*(2+h)*row[n-2] for n in range(2, 7))
assert [3**n-2**n for n in (1, 2, 3)] == [1, 5, 19]
assert [round(float(x), 2) for x in row[1:]] == [1, 4.01, 12.06, 32.24, 80.8, 194.42]
assert [n*2**(n-1) for n in range(1, 7)] == [1, 4, 12, 32, 80, 192]
print('ok')
