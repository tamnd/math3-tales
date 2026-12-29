"""The numbers of D1 5.6: 161 pieces, seven walnuts, and three digits that are right."""
from fractions import Fraction as F
from itertools import permutations
from math import comb, factorial

# the running sum for a hundred and sixty letters
pieces = [F((-1)**k, factorial(k)) for k in range(161)]
runs, s = [], F(0)
for p in pieces:
    s += p
    runs.append(s)
true = runs[-1]
assert len(pieces) == 161 and len(str(factorial(160))) == 285
assert [f'{float(r):.4f}'.rstrip('0').rstrip('.') for r in runs[:8]] == ['1', '0', '0.5', '0.3333', '0.375', '0.3667', '0.3681', '0.3679']
assert runs[6] == F(265, 720) and runs[7] == F(1854, 5040)
assert all((r > true) == (k % 2 == 0) for k, r in enumerate(runs[:-1]))
assert round(float(runs[5]), 3) == 0.367 and {round(float(r), 3) for r in runs[6:]} == {0.368}
assert all(runs[7] <= r <= runs[6] for r in runs[6:]) and len(runs[8:]) == 153
assert runs[6]-runs[7] == F(1, 5040)
# the bound is the same for a full count of small numbers of letters
for n in range(1, 8):
    none = sum(all(p[i] != i for i in range(n)) for p in permutations(range(n)))
    r = [sum(F((-1)**j, factorial(j)) for j in range(t+1))*factorial(n) for t in range(n+1)]
    assert r[-1] == none and all((v >= none) if t % 2 == 0 else (v <= none) for t, v in enumerate(r))

# what one way with m right letters adds to the running sum
def plate(m): return [sum((-1)**j*comb(m, j) for j in range(t+1)) for t in range(m+1)]
assert plate(5) == [1, -4, 6, -4, 1, 0] and [comb(5, j) for j in range(6)] == [1, 5, 10, 10, 5, 1]
assert plate(3) == [1, -2, 1, 0] and plate(1) == [1, 0] and plate(6) == [1, -5, 10, -10, 5, -1, 0]
assert all(plate(m)[t] == (-1)**t*comb(m-1, t) for m in range(1, 12) for t in range(m+1))
assert max(map(abs, plate(5))) == 6

# Monday and the square at night
assert [276, 276-184, 276-184+60, 276-184+60-8] == [276, 92, 152, 144]
assert [360, 360-372, 360-372+120, 360-372+120-12] == [360, -12, 108, 96] and 372 > 360

# the water: thirty buckets, two on each walk
assert 30/2 == 15

# puzzles
def S(j):
    from itertools import combinations
    from math import prod
    return sum(1000//prod(c) for c in combinations((2, 3, 5, 7), j))
assert [S(j) for j in range(5)] == [1000, 1175, 478, 79, 4]
r = [sum((-1)**j*S(j) for j in range(t+1)) for t in range(5)]
assert r == [1000, -175, 303, 224, 228] and sum(all(m % p for p in (2, 3, 5, 7)) for m in range(1, 1001)) == 228
assert [f'{float(v):.4f}' for v in runs[6:9]] == ['0.3681', '0.3679', '0.3679'] and all(f'{float(v):.4f}' == '0.3679' for v in runs[7:])
# the two bridges that do not touch the Market
assert 7-5 == 2
# the steps of the endless staircase: 1/2 + 1/4 + ... after ten
assert 1-sum(F(1, 2**k) for k in range(1, 11)) == F(1, 1024)
print('ok')
