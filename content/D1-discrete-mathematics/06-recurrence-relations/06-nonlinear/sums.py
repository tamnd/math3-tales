"""The numbers of D1 6.6, worked out again."""
from decimal import Decimal, getcontext
from fractions import Fraction as Q
from itertools import combinations
from math import comb


def saw(n):
    """All patterns for a beam of n steps: whole, or cut in the middle and each half by the same rule."""
    return [(n,)] + ([] if n == 1 else [a+b for a in saw(n//2) for b in saw(n//2)])


b = [1]
while len(b) < 10: b.append(b[-1]**2+1)
assert b[:7] == [1, 2, 5, 26, 677, 458330, 210066388901]
for k in range(5):
    p = saw(2**k)
    assert len(p) == len(set(p)) == b[k] and all(sum(x) == 2**k for x in p)
assert 26*26 == 676 and 677*677 == 458329
assert sorted(saw(4)) == [(1, 1, 1, 1), (1, 1, 2), (2, 1, 1), (2, 2), (4,)] and 5*5+1 == 26

# Oliver tries the tricks of the week
assert [round(b[k+1]/b[k], 2) for k in range(5)] == [2, 2.5, 5.2, 26.04, 677.0]
square = [2]
while len(square) < 6: square.append(square[-1]**2)
assert square[:5] == [2, 4, 16, 256, 65536] and all(v == 2**2**k for k, v in enumerate(square))
twice = [2*v for v in b]  # the sum of two rows is not a row
assert twice[:4] == [2, 4, 10, 52] and twice[0]**2+1 == 5 != twice[1]
assert all(2**2**(k-1) <= b[k] < 2**2**k for k in range(1, 10))

# The path of Lommisk, and how long the patterns last
tune = (8, 4, 2, 1, 1, 16)
assert sum(tune) == 32 and tune[:5] in saw(16) and (16,) in saw(16)
assert 1250 < 458330/365.25 < 1255

# The formula that needs the answer (Aho and Sloane 1973)
getcontext().prec = 80
c = (Decimal(b[9]).ln()/2**9).exp()
assert str(c)[:7] == '1.50283' and [round(c**2**k) for k in range(1, 9)] == b[1:9]
assert [str(round(c**2**k, 5)) for k in (2, 3, 4, 5)] == ['5.10091', '26.01924', '677.00074', '458330.00000']

# Sorting by halves, the puzzles and the pitch
sort = [0]
for j in range(1, 11): sort.append(2*sort[-1]+2**j)
assert all(v == j*2**j for j, v in enumerate(sort)) and sort[5] == 160 and sort[10] == 10240
x, y = Q(1), Q(1)
for n in range(12):
    assert x == Q(1, 2*n+1) and y == Q(1, n+1)
    x, y = x/(1+2*x), y/(1+y)
for n in range(1, 9):  # pieces of a disc: one piece, one more for each chord and one more for each crossing
    chords = list(combinations(range(n), 2))
    crossings = sum(p < r < q < s for p, q in chords for r, s in chords)
    assert 1+len(chords)+crossings == 1+comb(n, 2)+comb(n, 4)
assert [1+comb(n, 2)+comb(n, 4) for n in range(1, 8)] == [1, 2, 4, 8, 16, 31, 57]
for k in range(1, 5): assert sum(p == p[::-1] for p in saw(2**k)) == 1+b[k-1]
assert 1+b[4] == 678 and 2*4 == 8
print('ok')
