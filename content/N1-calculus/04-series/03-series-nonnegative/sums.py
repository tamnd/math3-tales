"""Every number of N1 4.3 that a reader can check. The bill of the neighbour, the prices of the mason, and what lies under what."""
from fractions import Fraction as F
from itertools import accumulate
from math import isqrt

price = [F(100, n*(n+1)) for n in range(1, 1001)]                             # the neighbour
total = [F(0), *accumulate(price)]
assert [round(float(p), 2) for p in price[:6]] == [50, 16.67, 8.33, 5, 3.33, 2.38]
assert all(total[n] == 100-F(100, n+1) < 100 for n in range(1001))
assert [round(float(100-total[n]), 2) for n in range(1, 6)] == [50, 33.33, 25, 20, 16.67]
assert round(float(total[90]), 2) == 98.90 and round(float(price[89]), 3) == .012

mason = [F(62), F(14), F(8), F(2), F(33, 10)]
assert mason[0] > price[0] and all(a < b for a, b in zip(mason[1:], price[1:], strict=False))
assert all(a < F(100, n) for n, a in enumerate(mason, 1)) and mason[4] > mason[3]
assert [round(100/n, 2) for n in range(2, 6)] == [50, 33.33, 25, 20]
assert 62+(100-price[0]) == 112 and 115-112 == 3                              # the ceiling, and what is left in the chest

H = [F(0), *accumulate(F(1, n) for n in range(1, 91))]
assert round(1000/90) == 11 and round(float(H[90]-H[60]), 2) == .40 and 30*5 == 150   # thirty stones, from the bottom

# the secret
sq = list(accumulate(F(1, n*n) for n in range(1, 400)))
assert all(s < 2-F(1, n) or n == 1 for n, s in enumerate(sq, 1))
for p, q in ((1, F(1, 2)), (2, F(1, 4))):                                     # how a bundle changes: twice as many terms, each 1/2^p as large
    assert 2*q == F(2, 2**p)
assert abs((2*10**6+1)/(10**18+10**6)*10**12-2) < 1e-5                        # (2n+1)/(n^3+n) is like 2/n^2

# the puzzles
assert all(F(1, 2**n+n) < F(1, 2**n) and F(n, n*n+1) >= F(1, 2*n) and n >= isqrt(n) for n in range(1, 200))
assert all(F(1, n*n) < F(1, (n-1)*n) for n in range(2, 200))
assert 100+5*3 == 115

# the cards and the postcard
def nines(d):
    return 8*9**(d-1)                                                         # the numbers with d digits and no nine


assert all(nines(d) == sum('9' not in str(k) for k in range(10**(d-1), 10**d)) for d in range(1, 5))
assert sum(F(nines(d), 10**(d-1)) for d in range(1, 60)) < 80 < 90            # each fraction with d digits is at most 1/10^(d-1)
assert sum(1/k for k in range(1, 10**5) if '9' not in str(k)) < 22.92
assert all('9' in str(k) for k in range(90, 100)) and '9' in str(19)

N = 5_200_000
sieve = bytearray([1])*(N+1); sieve[:2] = b'\0\0'
for k in range(2, isqrt(N)+1):
    if sieve[k]: sieve[k*k::k] = bytes(len(range(k*k, N+1, k)))
s = count = 0
for k in range(N+1):
    if sieve[k]:
        s += 1/k; count += 1
        if s > 3: break
assert (k, count) == (5195977, 361139)

# the play: under yesterday's row one passes 100 crowns in line 2, 500 in line 83, and a crumb of a hundredth stays below 100 for a long time
row = [F(0), *accumulate(F(100, n) for n in range(1, 101))]
assert row[1] == 100 and row[2] > 100 and row[82] < 500 < row[83]
print('4.3: all sums are right')
